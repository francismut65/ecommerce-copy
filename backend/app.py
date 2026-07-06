from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import sqlite3
import jwt
import datetime
import hashlib
import secrets
from functools import wraps
from urllib.parse import urlparse
from dotenv import load_dotenv

try:
    import mysql.connector
except ImportError:
    mysql = None

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(os.path.dirname(BASE_DIR), 'frontend')

app = Flask(__name__, static_folder=FRONTEND_DIR, template_folder=FRONTEND_DIR)
CORS(app)

# Secret key for JWT
SECRET_KEY = os.getenv('SECRET_KEY') or secrets.token_hex(32)
app.config['SECRET_KEY'] = SECRET_KEY

DB_TYPE = os.getenv('DB_TYPE', 'sqlite').lower()
DATABASE_URL = os.getenv('DATABASE_URL')
SQLITE_DB = os.getenv('SQLITE_DB', os.path.join(BASE_DIR, '..', 'database', 'store.db'))
MYSQL_HOST = os.getenv('DB_HOST', '127.0.0.1')
MYSQL_PORT = int(os.getenv('DB_PORT', 3306))
MYSQL_USER = os.getenv('DB_USER', 'root')
MYSQL_PASSWORD = os.getenv('DB_PASSWORD', '')
MYSQL_DATABASE = os.getenv('DB_NAME', 'luxestore')

if DATABASE_URL:
    parsed = urlparse(DATABASE_URL)
    if parsed.scheme.startswith('sqlite'):
        SQLITE_DB = os.path.join(BASE_DIR, os.path.normpath(parsed.path.lstrip('/')))
    elif parsed.scheme.startswith('mysql'):
        DB_TYPE = 'mysql'
        MYSQL_USER = parsed.username or MYSQL_USER
        MYSQL_PASSWORD = parsed.password or MYSQL_PASSWORD
        MYSQL_HOST = parsed.hostname or MYSQL_HOST
        MYSQL_PORT = parsed.port or MYSQL_PORT
        MYSQL_DATABASE = parsed.path.lstrip('/') or MYSQL_DATABASE

# JWT Authentication decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'message': 'Token is missing'}), 401
        
        try:
            if token.startswith('Bearer '):
                token = token.split(' ')[1]
            data = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
            current_user_id = data['user_id']
        except:
            return jsonify({'message': 'Token is invalid'}), 401
        
        return f(current_user_id, *args, **kwargs)
    
    return decorated

def get_db():
    if DB_TYPE == 'mysql':
        if mysql is None:
            raise RuntimeError('mysql-connector-python is not installed')

        conn = mysql.connector.connect(
            host=MYSQL_HOST,
            port=MYSQL_PORT,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            database=MYSQL_DATABASE,
            charset='utf8mb4',
        )
        return conn

    conn = sqlite3.connect(SQLITE_DB)
    conn.row_factory = sqlite3.Row
    return conn


def get_db_cursor(conn):
    if DB_TYPE == 'mysql':
        return conn.cursor(dictionary=True)
    return conn.cursor()


def execute_query(cursor, query, params=None):
    sql = query
    if DB_TYPE == 'mysql':
        sql = query.replace('?', '%s')
    return cursor.execute(sql, params or ())


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# ==================== AUTH ENDPOINTS ====================

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    name = data.get('name')
    
    if not all([email, password, name]):
        return jsonify({'message': 'Missing required fields'}), 400
    
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    # Check if user exists
    execute_query(cursor, 'SELECT id FROM users WHERE email = ?', (email,))
    if cursor.fetchone():
        conn.close()
        return jsonify({'message': 'User already exists'}), 400
    
    # Create user
    hashed_password = hash_password(password)
    execute_query(cursor,
        'INSERT INTO users (email, password, name) VALUES (?, ?, ?)',
        (email, hashed_password, name)
    )
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()
    
    # Generate token
    token = jwt.encode({
        'user_id': user_id,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=30)
    }, SECRET_KEY, algorithm='HS256')
    
    return jsonify({
        'token': token,
        'user': {'id': user_id, 'email': email, 'name': name}
    }), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    if not all([email, password]):
        return jsonify({'message': 'Missing credentials'}), 400
    
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    hashed_password = hash_password(password)
    execute_query(cursor,
        'SELECT id, email, name FROM users WHERE email = ? AND password = ?',
        (email, hashed_password)
    )
    user = cursor.fetchone()
    conn.close()
    
    if not user:
        return jsonify({'message': 'Invalid credentials'}), 401
    
    token = jwt.encode({
        'user_id': user['id'],
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=30)
    }, SECRET_KEY, algorithm='HS256')
    
    return jsonify({
        'token': token,
        'user': {'id': user['id'], 'email': user['email'], 'name': user['name']}
    })

# ==================== PRODUCT ENDPOINTS ====================

@app.route('/api/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    search = request.args.get('search')
    
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    query = 'SELECT * FROM products WHERE 1=1'
    params = []
    
    if category:
        query += ' AND category = ?'
        params.append(category)
    
    if search:
        query += ' AND (name LIKE ? OR description LIKE ?)'
        search_term = f'%{search}%'
        params.extend([search_term, search_term])
    
    execute_query(cursor, query, params)
    products = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(products)

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    conn = get_db()
    cursor = get_db_cursor(conn)
    execute_query(cursor, 'SELECT * FROM products WHERE id = ?', (product_id,))
    product = cursor.fetchone()
    conn.close()
    
    if not product:
        return jsonify({'message': 'Product not found'}), 404
    
    return jsonify(dict(product))

@app.route('/api/categories', methods=['GET'])
def get_categories():
    conn = get_db()
    cursor = get_db_cursor(conn)
    execute_query(cursor, 'SELECT DISTINCT category FROM products')
    categories = [row['category'] for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(categories)

# ==================== CART ENDPOINTS ====================

@app.route('/api/cart', methods=['GET'])
@token_required
def get_cart(current_user_id):
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    execute_query(cursor, '''
        SELECT c.id, c.product_id, c.quantity, p.name, p.price, p.image
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    ''', (current_user_id,))
    
    cart_items = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    total = sum(item['price'] * item['quantity'] for item in cart_items)
    
    return jsonify({
        'items': cart_items,
        'total': total
    })

@app.route('/api/cart', methods=['POST'])
@token_required
def add_to_cart(current_user_id):
    data = request.json
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    # Check if item already in cart
    execute_query(
        cursor,
        'SELECT id, quantity FROM cart WHERE user_id = ? AND product_id = ?',
        (current_user_id, product_id)
    )
    existing = cursor.fetchone()
    
    if existing:
        # Update quantity
        new_quantity = existing['quantity'] + quantity
        execute_query(
            cursor,
            'UPDATE cart SET quantity = ? WHERE id = ?',
            (new_quantity, existing['id'])
        )
    else:
        # Add new item
        execute_query(
            cursor,
            'INSERT INTO cart (user_id, product_id, quantity) VALUES (?, ?, ?)',
            (current_user_id, product_id, quantity)
        )
    
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Item added to cart'}), 201

@app.route('/api/cart/<int:item_id>', methods=['PUT'])
@token_required
def update_cart_item(current_user_id, item_id):
    data = request.json
    quantity = data.get('quantity')
    
    if quantity <= 0:
        return delete_cart_item(current_user_id, item_id)
    
    conn = get_db()
    cursor = get_db_cursor(conn)
    execute_query(
        cursor,
        'UPDATE cart SET quantity = ? WHERE id = ? AND user_id = ?',
        (quantity, item_id, current_user_id)
    )
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Cart updated'})

@app.route('/api/cart/<int:item_id>', methods=['DELETE'])
@token_required
def delete_cart_item(current_user_id, item_id):
    conn = get_db()
    cursor = get_db_cursor(conn)
    execute_query(cursor, 'DELETE FROM cart WHERE id = ? AND user_id = ?', (item_id, current_user_id))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Item removed from cart'})

# ==================== ORDER ENDPOINTS ====================

@app.route('/api/orders', methods=['POST'])
@token_required
def create_order(current_user_id):
    data = request.json
    billing_info = data.get('billing_info')
    payment_method = data.get('payment_method')
    
    if not billing_info or not payment_method:
        return jsonify({'message': 'Missing billing information'}), 400
    
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    # Get cart items
    execute_query(cursor, '''
        SELECT c.product_id, c.quantity, p.price
        FROM cart c
        JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
    ''', (current_user_id,))
    
    cart_items = [dict(row) for row in cursor.fetchall()]
    
    if not cart_items:
        conn.close()
        return jsonify({'message': 'Cart is empty'}), 400
    
    # Calculate total
    total = sum(item['price'] * item['quantity'] for item in cart_items)
    
    # Simulate payment processing
    payment_status = 'completed'  # In real app, integrate with Stripe/PayPal
    transaction_id = f"TXN-{secrets.token_hex(8).upper()}"
    
    # Create order
    execute_query(cursor, '''
        INSERT INTO orders (user_id, total, status, billing_info, payment_method, transaction_id)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (current_user_id, total, payment_status, str(billing_info), payment_method, transaction_id))
    
    order_id = cursor.lastrowid
    
    # Create order items
    for item in cart_items:
        execute_query(cursor, '''
            INSERT INTO order_items (order_id, product_id, quantity, price)
            VALUES (?, ?, ?, ?)
        ''', (order_id, item['product_id'], item['quantity'], item['price']))
    
    # Clear cart
    execute_query(cursor, 'DELETE FROM cart WHERE user_id = ?', (current_user_id,))
    
    conn.commit()
    conn.close()
    
    return jsonify({
        'order_id': order_id,
        'transaction_id': transaction_id,
        'total': total,
        'status': payment_status
    }), 201

@app.route('/api/orders', methods=['GET'])
@token_required
def get_orders(current_user_id):
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    execute_query(cursor, '''
        SELECT o.id, o.total, o.status, o.created_at, o.transaction_id,
               (SELECT COUNT(*) FROM order_items oi WHERE oi.order_id = o.id) as item_count
        FROM orders o
        WHERE o.user_id = ?
        ORDER BY o.created_at DESC
    ''', (current_user_id,))
    
    orders = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(orders)

@app.route('/api/orders/<int:order_id>', methods=['GET'])
@token_required
def get_order(current_user_id, order_id):
    conn = get_db()
    cursor = get_db_cursor(conn)
    
    execute_query(cursor,
        'SELECT * FROM orders WHERE id = ? AND user_id = ?',
        (order_id, current_user_id)
    )
    order = cursor.fetchone()
    if not order:
        conn.close()
        return jsonify({'message': 'Order not found'}), 404
    
    execute_query(cursor, '''
        SELECT oi.product_id, p.name, oi.quantity, oi.price, p.image
        FROM order_items oi
        LEFT JOIN products p ON oi.product_id = p.id
        WHERE oi.order_id = ?
    ''', (order_id,))
    items = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    order_dict = dict(order)
    order_dict['items'] = items
    
    return jsonify(order_dict)

# ==================== PAYMENT SIMULATION ====================

@app.route('/api/payment/process', methods=['POST'])
@token_required
def process_payment(current_user_id):
    data = request.json
    
    # Simulate Stripe payment processing
    card_number = data.get('card_number')
    
    # Basic validation
    if not card_number or len(card_number.replace(' ', '')) != 16:
        return jsonify({'success': False, 'message': 'Invalid card number'}), 400
    
    # Simulate successful payment
    return jsonify({
        'success': True,
        'transaction_id': f"TXN-{secrets.token_hex(8).upper()}",
        'message': 'Payment processed successfully'
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)


# Health check endpoint for deployments
@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'ok',
        'version': '1.0',
        'commit': 'c2712ae'
    }), 200
