# 🚀 LUXE E-Commerce - Quick Start Guide

## Get Started in 3 Minutes!

### Step 1: Install Dependencies (30 seconds)
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Start Backend (10 seconds)
```bash
# Linux/Mac
./start.sh

# Windows
start.bat

# Or manually
python3 app.py
```
✅ Backend running at http://localhost:5000

### Step 3: Open Frontend (5 seconds)
```bash
cd ../frontend

# Option 1: Simple HTTP server
python3 -m http.server 8000

# Option 2: Just open index.html in your browser
```
✅ Frontend at http://localhost:8000

---

## 🎯 First Steps

1. **Create Account**
   - Click "Sign In" → "Register"
   - Email: your@email.com
   - Password: anything you want
   - Name: Your Name

2. **Browse Products**
   - 27 premium products ready
   - Filter by category
   - Search functionality

3. **Test Checkout**
   - Add products to cart
   - Use test card: `4242 4242 4242 4242`
   - Any future expiry date
   - Any 3-digit CVV

---

## 📁 Project Structure
```
ecommerce-store/
├── backend/           # Flask API (Port 5000)
│   ├── app.py        # Main server
│   └── requirements.txt
├── database/         # SQLite database
│   └── store.db      # 27 products ready!
└── frontend/         # HTML/CSS/JS
    ├── index.html
    ├── css/styles.css
    └── js/app.js
```

---

## 🎨 Features Included

✅ User authentication (JWT)  
✅ Product browsing & search  
✅ Shopping cart management  
✅ Checkout & billing  
✅ Order history  
✅ Payment simulation  
✅ Responsive design  
✅ Dark theme UI  
✅ Smooth animations  

---

## 💡 Quick Tips

**Backend Issues?**
- Port 5000 busy? Change in `app.py` line 180
- Check Flask console for errors

**Frontend Issues?**
- Backend must be running first
- Check browser console (F12)
- Verify API_URL in `js/app.js`

**Database Issues?**
- Already initialized with 27 products!
- Need fresh start? Delete `store.db` and run `python3 database/init_db.py`

---

## 📚 Documentation

- **README.md** - Complete setup guide
- **API_DOCUMENTATION.md** - All API endpoints
- Both included in the project!

---

## 🎉 You're Ready!

Your premium e-commerce platform is set up and ready to use.

**Test Credentials:**
- Create any account you want
- No email verification needed
- Use test card: 4242 4242 4242 4242

**Need Help?**
- Check README.md for detailed info
- Review API_DOCUMENTATION.md for endpoints
- All errors appear in console (F12)

---

Enjoy your new store! 🛍️
