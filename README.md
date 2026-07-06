# LUXE - Premium E-Commerce Platform

A full-stack online store with a sophisticated dark theme, complete payment processing, and scalable architecture.

## 🌟 Features

### Frontend
- **Premium Dark Theme UI** - Elegant design with gold accents and smooth animations
- **Responsive Design** - Optimized for desktop, tablet, and mobile devices
- **Interactive Product Browsing** - Category filters, search functionality, and product details
- **Real-time Cart Management** - Add, update, remove items with instant updates
- **Secure Checkout Flow** - Multi-step checkout with billing and payment forms
- **User Authentication** - Login and registration with JWT tokens
- **Order Confirmation** - Success notifications with transaction details

### Backend
- **RESTful API** - Built with Flask, organized endpoints for all operations
- **JWT Authentication** - Secure token-based authentication
- **SQLite Database** - Lightweight, scalable database with proper schema
- **CRUD Operations** - Full product, cart, and order management
- **Payment Simulation** - Card validation and transaction processing
- **CORS Enabled** - Cross-origin resource sharing for API access

### Database Schema
- **Users** - Authentication and profile management
- **Products** - 27 premium products across 5 categories
- **Cart** - User-specific shopping carts
- **Orders** - Order history and tracking
- **Order Items** - Individual items per order

## 📁 Project Structure

```
ecommerce-store/
├── backend/
│   ├── app.py              # Flask API server
│   ├── requirements.txt    # Python dependencies
│   └── start.sh           # Backend startup script
├── database/
│   ├── init_db.py         # Database initialization
│   └── store.db           # SQLite database (generated)
└── frontend/
    ├── index.html         # Main HTML file
    ├── css/
    │   └── styles.css     # Complete styling
    └── js/
        └── app.js         # Application logic
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)
- pip (Python package installer)

### Installation

1. **Install Python Dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Initialize Database** (Already done)
   ```bash
   cd ../database
   python3 init_db.py
   ```

3. **Start Backend Server**
   ```bash
   cd ../backend
   python3 app.py
   ```
   Server will run at `http://localhost:5000`

4. **Launch Frontend**
   ```bash
   cd ../frontend
   # Open index.html in your browser, or use a local server:
   python3 -m http.server 8000
   ```
   Frontend will be at `http://localhost:8000`

## 🎯 Usage Guide

### For Customers

1. **Browse Products**
   - View 27 curated premium products
   - Filter by category: Electronics, Fashion, Home & Living, Sports & Outdoors, Books & Media
   - Search for specific products

2. **User Account**
   - Click "Sign In" to create an account or login
   - Secure JWT-based authentication
   - Persistent sessions

3. **Shopping Cart**
   - Click "Quick Add" on products or view details first
   - Adjust quantities in cart
   - Remove unwanted items

4. **Checkout**
   - Fill in billing information
   - Enter payment details (test card: 4242 4242 4242 4242)
   - Receive order confirmation with transaction ID

### Test Credentials
Create a new account or use test data:
- Email: test@example.com
- Password: password123

### Sample Products
- Premium Wireless Headphones - $299.99
- 4K Smart TV 55" - $799.99
- Gaming Laptop - $1,499.99
- Designer Leather Jacket - $399.99
- Minimalist Coffee Table - $449.99
- And 22 more premium items!

## 🔧 API Endpoints

### Authentication
- `POST /api/register` - Create new user account
- `POST /api/login` - User login (returns JWT token)

### Products
- `GET /api/products` - Get all products (with optional filters)
- `GET /api/products/:id` - Get single product details
- `GET /api/categories` - Get all categories

### Cart (Requires Authentication)
- `GET /api/cart` - Get user's cart
- `POST /api/cart` - Add item to cart
- `PUT /api/cart/:id` - Update cart item quantity
- `DELETE /api/cart/:id` - Remove item from cart

### Orders (Requires Authentication)
- `POST /api/orders` - Create new order
- `GET /api/orders` - Get user's order history
- `GET /api/orders/:id` - Get single order details

### Payment
- `POST /api/payment/process` - Process payment (simulation)

## 🎨 Design Philosophy

### Color Palette
- Primary Dark: `#0a0a0a`
- Secondary Dark: `#1a1a1a`
- Accent Gold: `#d4af37`
- Text Primary: `#ffffff`
- Text Secondary: `#b8b8b8`

### Typography
- Display: Playfair Display (serif) - Elegant headings
- Body: Source Sans 3 (sans-serif) - Clean readability

### Animations
- Smooth page transitions
- Hover effects on products
- Modal animations
- Loading states
- Toast notifications

## 💳 Payment Testing

The platform includes a simulated payment system. Use these test cards:

- **Valid Card**: 4242 4242 4242 4242
- **Expiry**: Any future date (MM/YY)
- **CVV**: Any 3 digits

## 🔐 Security Features

- Password hashing with SHA-256
- JWT token authentication
- Secure session management
- CORS configuration
- Input validation
- SQL injection prevention (parameterized queries)

## 📊 Database Details

### Tables Schema

**users**
- id, email, password, name, created_at

**products**
- id, name, description, price, category, image, stock, created_at

**cart**
- id, user_id, product_id, quantity, created_at

**orders**
- id, user_id, total, status, billing_info, payment_method, transaction_id, created_at

**order_items**
- id, order_id, product_id, quantity, price

## 🚀 Scalability Features

1. **Database**: SQLite for development, easily migrates to PostgreSQL/MySQL
2. **API Design**: RESTful architecture ready for microservices
3. **Frontend**: Modular JavaScript, ready for React/Vue migration
4. **State Management**: Centralized state object
5. **Authentication**: JWT tokens scale horizontally
6. **Caching Ready**: API responses can be cached
7. **CDN Ready**: Static assets ready for CDN deployment

## 🛠️ Technology Stack

### Backend
- **Flask** - Lightweight Python web framework
- **SQLite** - Embedded database
- **PyJWT** - JSON Web Token implementation
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **Vanilla JavaScript** - No framework dependencies
- **HTML5** - Modern semantic markup
- **CSS3** - Advanced animations and grid layouts
- **Google Fonts** - Premium typography

## 📝 Development Notes

### Backend Configuration
- Server runs on port 5000
- Debug mode enabled for development
- CORS allows all origins (restrict in production)
- JWT tokens expire after 30 days

### Frontend Configuration
- API URL: `http://localhost:5000/api`
- Token stored in localStorage
- Debounced search (300ms delay)
- Responsive breakpoint: 768px

## 🐛 Troubleshooting

### Backend Issues
- **Port already in use**: Change port in `app.py` line: `app.run(debug=True, port=5000)`
- **Module not found**: Run `pip install -r requirements.txt`
- **Database locked**: Close any other connections to store.db

### Frontend Issues
- **CORS errors**: Ensure backend is running and CORS is enabled
- **API not found**: Check API_URL in `js/app.js` matches backend URL
- **Images not loading**: Verify internet connection (using Unsplash CDN)

## 🎯 Future Enhancements

- [ ] Product reviews and ratings
- [ ] Wishlist functionality
- [ ] Order tracking system
- [ ] Admin dashboard
- [ ] Email notifications
- [ ] Social media login
- [ ] Multiple payment gateways (Stripe, PayPal)
- [ ] Inventory management
- [ ] Advanced search with filters
- [ ] Product recommendations
- [ ] Multi-language support
- [ ] Mobile app (React Native)

## 📄 License

This project is for educational and portfolio purposes.

## 👨‍💻 Author

Created as a demonstration of full-stack development skills.

---

**Enjoy building with LUXE! 🎉**
