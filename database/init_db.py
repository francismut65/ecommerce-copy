import os
import random
from dotenv import load_dotenv

try:
    import mysql.connector
except ImportError:
    mysql = None

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_TYPE = os.getenv('DB_TYPE', 'sqlite').lower()
SQLITE_DB = os.getenv('SQLITE_DB', os.path.join(BASE_DIR, 'store.db'))
MYSQL_HOST = os.getenv('DB_HOST', '127.0.0.1')
MYSQL_PORT = int(os.getenv('DB_PORT', 3306))
MYSQL_USER = os.getenv('DB_USER', 'root')
MYSQL_PASSWORD = os.getenv('DB_PASSWORD', '')
MYSQL_DATABASE = os.getenv('DB_NAME', 'luxestore')


def get_connection():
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

    import sqlite3
    return sqlite3.connect(SQLITE_DB)


def init_db():
    if DB_TYPE == 'mysql':
        if mysql is None:
            raise RuntimeError('mysql-connector-python is not installed')

        server_conn = mysql.connector.connect(
            host=MYSQL_HOST,
            port=MYSQL_PORT,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD,
            charset='utf8mb4',
        )
        server_cursor = server_conn.cursor()
        server_cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS `{MYSQL_DATABASE}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        )
        server_conn.commit()
        server_cursor.close()
        server_conn.close()

    conn = get_connection()
    cursor = conn.cursor()

    pk_type = 'INT PRIMARY KEY AUTO_INCREMENT' if DB_TYPE == 'mysql' else 'INTEGER PRIMARY KEY AUTOINCREMENT'

    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS users (
            id {pk_type},
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS products (
            id {pk_type},
            name TEXT NOT NULL,
            description TEXT,
            price DOUBLE NOT NULL,
            category TEXT NOT NULL,
            image TEXT,
            stock INT DEFAULT 100,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS cart (
            id {pk_type},
            user_id INT NOT NULL,
            product_id INT NOT NULL,
            quantity INT DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')

    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS orders (
            id {pk_type},
            user_id INT NOT NULL,
            total DOUBLE NOT NULL,
            status TEXT DEFAULT 'completed',
            billing_info TEXT,
            payment_method TEXT,
            transaction_id TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

    cursor.execute(f'''
        CREATE TABLE IF NOT EXISTS order_items (
            id {pk_type},
            order_id INT NOT NULL,
            product_id INT NOT NULL,
            quantity INT NOT NULL,
            price DOUBLE NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')

    products = [
        ('Premium Wireless Headphones', 'High-fidelity audio with active noise cancellation. 30-hour battery life.', 299.99, 'Electronics', 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400'),
        ('4K Smart TV 55"', 'Ultra HD display with HDR support. Built-in streaming apps.', 799.99, 'Electronics', 'https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?w=400'),
        ('Gaming Laptop', 'RTX 4060, 16GB RAM, 1TB SSD. Perfect for gaming and content creation.', 1499.99, 'Electronics', 'https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=400'),
        ('Smartphone Pro Max', 'Latest flagship with 5G, triple camera system, 256GB storage.', 1099.99, 'Electronics', 'https://images.unsplash.com/photo-1592286927505-c7c2137b08c0?w=400'),
        ('Wireless Mechanical Keyboard', 'RGB backlit, hot-swappable switches, premium build quality.', 159.99, 'Electronics', 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=400'),
        ('Ergonomic Mouse', 'Wireless precision mouse with customizable buttons and RGB lighting.', 79.99, 'Electronics', 'https://images.unsplash.com/photo-1527814050087-3793815479db?w=400'),
        ('Designer Leather Jacket', 'Premium Italian leather with classic design. Available in black and brown.', 399.99, 'Fashion', 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400'),
        ('Slim Fit Dress Shirt', 'Egyptian cotton, wrinkle-resistant. Perfect for professional settings.', 89.99, 'Fashion', 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=400'),
        ('Running Sneakers', 'Lightweight design with superior cushioning. Ideal for marathon training.', 149.99, 'Fashion', 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400'),
        ('Aviator Sunglasses', 'Polarized lenses with UV400 protection. Classic timeless style.', 199.99, 'Fashion', 'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400'),
        ('Cashmere Scarf', 'Luxuriously soft 100% cashmere. Available in multiple colors.', 129.99, 'Fashion', 'https://images.unsplash.com/photo-1520903920243-00d872a2d1c9?w=400'),
        ('Wool Blend Coat', 'Tailored fit with modern silhouette. Water-resistant finish.', 279.99, 'Fashion', 'https://images.unsplash.com/photo-1539533018447-63fcce2678e3?w=400'),
        ('Minimalist Coffee Table', 'Scandinavian design in solid oak. Perfect centerpiece for modern living rooms.', 449.99, 'Home & Living', 'https://images.unsplash.com/photo-1551298370-9d3d53b9b90f?w=400'),
        ('Memory Foam Mattress', 'Queen size with cooling gel technology. 10-year warranty included.', 899.99, 'Home & Living', 'https://images.unsplash.com/photo-1505693314120-0d443867891c?w=400'),
        ('Smart LED Light Bulbs (4-Pack)', 'WiFi enabled, 16 million colors, voice control compatible.', 59.99, 'Home & Living', 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=400'),
        ('Ceramic Dinnerware Set', '16-piece set for 4. Microwave and dishwasher safe.', 119.99, 'Home & Living', 'https://images.unsplash.com/photo-1584990347449-39b4aa02e63c?w=400'),
        ('Turkish Cotton Towel Set', '6-piece luxury bath towel set. Ultra absorbent and quick drying.', 89.99, 'Home & Living', 'https://images.unsplash.com/photo-1582735689369-4fe89db7114c?w=400'),
        ('Indoor Plant Collection', 'Set of 3 air-purifying plants with decorative pots.', 69.99, 'Home & Living', 'https://images.unsplash.com/photo-1501004318641-b39e6451bec6?w=400'),
        ('Yoga Mat Premium', 'Extra thick 6mm with alignment markers. Non-slip surface.', 49.99, 'Sports & Outdoors', 'https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400'),
        ('Camping Tent 4-Person', 'Waterproof with easy setup. Includes rainfly and storage bag.', 249.99, 'Sports & Outdoors', 'https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?w=400'),
        ('Road Bike Carbon Frame', 'Lightweight 18-speed with disc brakes. Professional grade.', 1299.99, 'Sports & Outdoors', 'https://images.unsplash.com/photo-1485965120184-e220f721d03e?w=400'),
        ('Adjustable Dumbbell Set', '5-52.5 lbs per dumbbell. Space-saving design.', 399.99, 'Sports & Outdoors', 'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=400'),
        ('Hiking Backpack 40L', 'Ergonomic design with hydration system compatibility.', 129.99, 'Sports & Outdoors', 'https://images.unsplash.com/photo-1622260614153-03223fb72052?w=400'),
        ('Classic Literature Collection', 'Hardcover box set of 10 timeless novels. Gilt-edged pages.', 159.99, 'Books & Media', 'https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=400'),
        ('Vinyl Record Player', 'Belt-driven turntable with USB output. Built-in speakers.', 229.99, 'Books & Media', 'https://images.unsplash.com/photo-1603048588665-791ca8aea617?w=400'),
        ('Art Photography Book', 'Large format collection of contemporary photography. Museum quality.', 79.99, 'Books & Media', 'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?w=400'),
        ('Cookbook Collection', 'Set of 3 bestselling cookbooks. International cuisine.', 89.99, 'Books & Media', 'https://images.unsplash.com/photo-1606923829579-0cb981a83e2e?w=400'),
    ]

    cursor.executemany(
        'INSERT INTO products (name, description, price, category, image) VALUES (%s, %s, %s, %s, %s)' if DB_TYPE == 'mysql' else 'INSERT INTO products (name, description, price, category, image) VALUES (?, ?, ?, ?, ?)',
        products
    )

    conn.commit()
    cursor.close()
    conn.close()
    print(f"Database initialized with {len(products)} products!")


if __name__ == '__main__':
    init_db()
