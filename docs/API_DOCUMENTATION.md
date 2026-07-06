# LUXE API Documentation

Base URL: `http://localhost:5000/api`

## Authentication

All protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## Authentication Endpoints

### Register User
**POST** `/api/register`

Create a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "John Doe"
}
```

**Response (201):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

**Error (400):**
```json
{
  "message": "User already exists"
}
```

---

### Login
**POST** `/api/login`

Authenticate user and receive JWT token.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securepassword"
}
```

**Response (200):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "name": "John Doe"
  }
}
```

**Error (401):**
```json
{
  "message": "Invalid credentials"
}
```

---

## Product Endpoints

### Get All Products
**GET** `/api/products`

Retrieve all products with optional filtering.

**Query Parameters:**
- `category` (optional): Filter by category name
- `search` (optional): Search in product name and description

**Examples:**
- `/api/products` - All products
- `/api/products?category=Electronics` - Electronics only
- `/api/products?search=laptop` - Search for laptops

**Response (200):**
```json
[
  {
    "id": 1,
    "name": "Premium Wireless Headphones",
    "description": "High-fidelity audio with active noise cancellation...",
    "price": 299.99,
    "category": "Electronics",
    "image": "https://images.unsplash.com/...",
    "stock": 100,
    "created_at": "2024-01-01 00:00:00"
  }
]
```

---

### Get Single Product
**GET** `/api/products/:id`

Retrieve details of a specific product.

**Response (200):**
```json
{
  "id": 1,
  "name": "Premium Wireless Headphones",
  "description": "High-fidelity audio with active noise cancellation...",
  "price": 299.99,
  "category": "Electronics",
  "image": "https://images.unsplash.com/...",
  "stock": 100,
  "created_at": "2024-01-01 00:00:00"
}
```

**Error (404):**
```json
{
  "message": "Product not found"
}
```

---

### Get Categories
**GET** `/api/categories`

Retrieve all available product categories.

**Response (200):**
```json
[
  "Electronics",
  "Fashion",
  "Home & Living",
  "Sports & Outdoors",
  "Books & Media"
]
```

---

## Cart Endpoints (Protected)

### Get Cart
**GET** `/api/cart`

Retrieve current user's cart with all items.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200):**
```json
{
  "items": [
    {
      "id": 1,
      "product_id": 3,
      "quantity": 2,
      "name": "Gaming Laptop",
      "price": 1499.99,
      "image": "https://images.unsplash.com/..."
    }
  ],
  "total": 2999.98
}
```

---

### Add to Cart
**POST** `/api/cart`

Add a product to the cart.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "product_id": 3,
  "quantity": 1
}
```

**Response (201):**
```json
{
  "message": "Item added to cart"
}
```

**Notes:**
- If item already exists in cart, quantity will be incremented
- Quantity defaults to 1 if not specified

---

### Update Cart Item
**PUT** `/api/cart/:item_id`

Update quantity of a cart item.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "quantity": 3
}
```

**Response (200):**
```json
{
  "message": "Cart updated"
}
```

**Notes:**
- If quantity is 0 or less, item will be removed from cart

---

### Remove from Cart
**DELETE** `/api/cart/:item_id`

Remove an item from the cart.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200):**
```json
{
  "message": "Item removed from cart"
}
```

---

## Order Endpoints (Protected)

### Create Order
**POST** `/api/orders`

Create a new order from current cart items.

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "billing_info": {
    "name": "John Doe",
    "email": "john@example.com",
    "address": "123 Main St",
    "city": "New York",
    "postal": "10001"
  },
  "payment_method": {
    "card_number": "4242 4242 4242 4242",
    "expiry": "12/25",
    "cvv": "123"
  }
}
```

**Response (201):**
```json
{
  "order_id": 1,
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "total": 2999.98,
  "status": "completed"
}
```

**Error (400):**
```json
{
  "message": "Cart is empty"
}
```

**Notes:**
- Cart is automatically cleared after successful order
- Payment is simulated (not real processing)
- Order items are saved for history

---

### Get Order History
**GET** `/api/orders`

Retrieve all orders for current user.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200):**
```json
[
  {
    "id": 1,
    "total": 2999.98,
    "status": "completed",
    "created_at": "2024-01-15 10:30:00",
    "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
    "item_count": 2
  }
]
```

---

### Get Order Details
**GET** `/api/orders/:order_id`

Retrieve detailed information about a specific order.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200):**
```json
{
  "id": 1,
  "user_id": 1,
  "total": 2999.98,
  "status": "completed",
  "billing_info": "{...}",
  "payment_method": "{...}",
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "created_at": "2024-01-15 10:30:00",
  "items": [
    {
      "product_id": 3,
      "name": "Gaming Laptop",
      "quantity": 2,
      "price": 1499.99,
      "image": "https://images.unsplash.com/..."
    }
  ]
}
```

**Error (404):**
```json
{
  "message": "Order not found"
}
```

---

## Payment Endpoints (Protected)

### Process Payment
**POST** `/api/payment/process`

Simulate payment processing (for testing).

**Headers:**
```
Authorization: Bearer <token>
```

**Request Body:**
```json
{
  "card_number": "4242 4242 4242 4242",
  "expiry": "12/25",
  "cvv": "123"
}
```

**Response (200):**
```json
{
  "success": true,
  "transaction_id": "TXN-A1B2C3D4E5F6G7H8",
  "message": "Payment processed successfully"
}
```

**Error (400):**
```json
{
  "success": false,
  "message": "Invalid card number"
}
```

**Notes:**
- This is a simulation for testing
- Valid card format: 16 digits
- Test card: 4242 4242 4242 4242

---

## Error Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized (Invalid/Missing Token) |
| 404 | Not Found |
| 500 | Internal Server Error |

---

## Authentication Flow

1. **Register** or **Login** to receive JWT token
2. Store token in localStorage/sessionStorage
3. Include token in Authorization header for protected endpoints
4. Token expires after 30 days

**Example:**
```javascript
// Login
const response = await fetch('http://localhost:5000/api/login', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email: 'user@example.com', password: 'password' })
});
const { token } = await response.json();

// Use token in protected requests
const cart = await fetch('http://localhost:5000/api/cart', {
  headers: { 'Authorization': `Bearer ${token}` }
});
```

---

## Rate Limiting

Currently no rate limiting is implemented. In production, consider:
- 100 requests per minute per IP
- 1000 requests per hour per user
- Exponential backoff for failed requests

---

## CORS

CORS is enabled for all origins in development. In production:
- Restrict to specific domains
- Configure allowed methods and headers
- Set credentials flag appropriately

---

## Testing Tips

### Using cURL

**Register:**
```bash
curl -X POST http://localhost:5000/api/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123","name":"Test User"}'
```

**Get Products:**
```bash
curl http://localhost:5000/api/products
```

**Add to Cart:**
```bash
curl -X POST http://localhost:5000/api/cart \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"product_id":1,"quantity":2}'
```

### Using Postman

1. Import the API endpoints
2. Set environment variable for base URL
3. Use {{token}} variable for authentication
4. Create a collection for easy testing

---

## Database Schema Reference

### users
- id (INTEGER PRIMARY KEY)
- email (TEXT UNIQUE)
- password (TEXT, SHA-256 hashed)
- name (TEXT)
- created_at (TIMESTAMP)

### products
- id (INTEGER PRIMARY KEY)
- name (TEXT)
- description (TEXT)
- price (REAL)
- category (TEXT)
- image (TEXT, URL)
- stock (INTEGER)
- created_at (TIMESTAMP)

### cart
- id (INTEGER PRIMARY KEY)
- user_id (INTEGER, FK to users)
- product_id (INTEGER, FK to products)
- quantity (INTEGER)
- created_at (TIMESTAMP)

### orders
- id (INTEGER PRIMARY KEY)
- user_id (INTEGER, FK to users)
- total (REAL)
- status (TEXT)
- billing_info (TEXT, JSON string)
- payment_method (TEXT, JSON string)
- transaction_id (TEXT)
- created_at (TIMESTAMP)

### order_items
- id (INTEGER PRIMARY KEY)
- order_id (INTEGER, FK to orders)
- product_id (INTEGER, FK to products)
- quantity (INTEGER)
- price (REAL, snapshot at order time)

---

## Support

For issues or questions:
- Check the README.md file
- Review this API documentation
- Inspect browser console for frontend errors
- Check Flask console for backend errors
