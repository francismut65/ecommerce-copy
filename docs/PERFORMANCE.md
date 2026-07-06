# Performance Optimization Guide - LUXE E-Commerce

Complete guide to optimize every aspect of your e-commerce platform.

---

## 📊 Current Performance Baseline

### Load Times (Target)
- First Contentful Paint (FCP): < 1.8s
- Largest Contentful Paint (LCP): < 2.5s
- Time to Interactive (TTI): < 3.8s
- Total Blocking Time (TBT): < 300ms
- Cumulative Layout Shift (CLS): < 0.1

---

## 🎨 Frontend Optimization

### 1. Image Optimization

#### WebP Format with Fallback
```html
<picture>
  <source srcset="product.webp" type="image/webp">
  <source srcset="product.jpg" type="image/jpeg">
  <img src="product.jpg" alt="Product name" loading="lazy">
</picture>
```

#### Lazy Loading
```javascript
// Already in HTML: loading="lazy"
// Or use Intersection Observer for more control

const images = document.querySelectorAll('img[data-src]');
const imageObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const img = entry.target;
      img.src = img.dataset.src;
      imageObserver.unobserve(img);
    }
  });
});

images.forEach(img => imageObserver.observe(img));
```

#### Responsive Images
```html
<img 
  srcset="small.jpg 480w, medium.jpg 800w, large.jpg 1200w"
  sizes="(max-width: 480px) 480px, (max-width: 800px) 800px, 1200px"
  src="large.jpg"
  alt="Product"
>
```

### 2. CSS Optimization

#### Critical CSS
```html
<!-- Inline critical CSS in <head> -->
<style>
  /* Above-the-fold styles only */
  :root { --primary-dark: #0a0a0a; }
  body { background: var(--primary-dark); }
  .navbar { position: sticky; }
</style>

<!-- Load full CSS async -->
<link rel="preload" href="css/styles.css" as="style">
<link rel="stylesheet" href="css/styles.css" media="print" onload="this.media='all'">
```

#### Minify CSS
```bash
# Install cssnano
npm install -g cssnano-cli

# Minify
cssnano frontend/css/styles.css frontend/css/styles.min.css

# Result: ~1200 lines → ~800KB → ~200KB minified
```

### 3. JavaScript Optimization

#### Code Splitting
```javascript
// Load heavy features on demand
async function loadCheckout() {
  const checkoutModule = await import('./checkout.js');
  checkoutModule.initCheckout();
}

document.getElementById('checkoutBtn').addEventListener('click', loadCheckout);
```

#### Defer Non-Critical JS
```html
<script src="js/app.js" defer></script>
<!-- or -->
<script src="js/analytics.js" async></script>
```

#### Minify JavaScript
```bash
# Install terser
npm install -g terser

# Minify
terser frontend/js/app.js -o frontend/js/app.min.js -c -m

# Result: ~650 lines → ~100KB → ~35KB minified
```

### 4. Font Optimization

#### Preload Critical Fonts
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" 
  href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&display=swap" 
  as="style">
```

#### Font Display Swap
```css
@font-face {
  font-family: 'Playfair Display';
  font-display: swap; /* Show fallback immediately */
  src: url('/fonts/playfair.woff2') format('woff2');
}
```

### 5. Bundle Optimization

#### Single Bundle vs Multiple
```html
<!-- Current: All in one file -->
<script src="js/app.js"></script>

<!-- Optimized: Split by route -->
<script src="js/core.js"></script>
<script src="js/products.js" defer></script>
<script src="js/checkout.js" defer></script>
```

---

## ⚡ Backend Optimization

### 1. Database Optimization

#### Indexing
```python
# Add indexes for frequently queried columns
cursor.execute('''
  CREATE INDEX IF NOT EXISTS idx_products_category 
  ON products(category)
''')

cursor.execute('''
  CREATE INDEX IF NOT EXISTS idx_orders_user_id 
  ON orders(user_id)
''')

cursor.execute('''
  CREATE INDEX IF NOT EXISTS idx_cart_user_id 
  ON cart(user_id)
''')
```

#### Query Optimization
```python
# Before: N+1 queries
for item in cart_items:
    product = get_product(item.product_id)  # Multiple queries

# After: Single JOIN
cursor.execute('''
    SELECT c.*, p.name, p.price, p.image
    FROM cart c
    JOIN products p ON c.product_id = p.id
    WHERE c.user_id = ?
''', (user_id,))
```

#### Connection Pooling
```python
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,
    max_overflow=20
)
```

### 2. Caching Strategy

#### Redis Cache
```python
import redis
import json

cache = redis.Redis(host='localhost', port=6379, db=0)

@app.route('/api/products', methods=['GET'])
def get_products():
    # Check cache
    cached = cache.get('products:all')
    if cached:
        return jsonify(json.loads(cached))
    
    # Query database
    products = query_products()
    
    # Store in cache (5 minutes)
    cache.setex('products:all', 300, json.dumps(products))
    
    return jsonify(products)
```

#### HTTP Caching
```python
from flask import make_response

@app.route('/api/products/<int:id>')
def get_product(id):
    product = query_product(id)
    response = make_response(jsonify(product))
    
    # Cache for 1 hour
    response.headers['Cache-Control'] = 'public, max-age=3600'
    response.headers['ETag'] = f'"{id}-{product["updated_at"]}"'
    
    return response
```

### 3. Response Compression

#### Gzip Compression
```python
from flask_compress import Compress

app = Flask(__name__)
Compress(app)

app.config['COMPRESS_MIMETYPES'] = [
    'text/html',
    'text/css',
    'text/javascript',
    'application/json',
]
app.config['COMPRESS_LEVEL'] = 6
```

### 4. Async Operations

#### Background Tasks
```python
from celery import Celery

celery = Celery('luxe', broker='redis://localhost:6379/0')

@celery.task
def send_order_confirmation_email(order_id):
    # Send email in background
    order = get_order(order_id)
    send_email(order.user.email, order_confirmation_template(order))

# In endpoint
@app.route('/api/orders', methods=['POST'])
def create_order():
    # ... create order ...
    send_order_confirmation_email.delay(order_id)  # Async
    return jsonify(order)
```

---

## 🌐 Network Optimization

### 1. CDN Configuration

#### CloudFlare Setup
```javascript
// Update API_URL for CDN
const API_URL = 'https://api.luxestore.com';  // Separate domain
const CDN_URL = 'https://cdn.luxestore.com';  // Static assets

// Use CDN for images
product.image = `${CDN_URL}/images/${product.id}.jpg`;
```

### 2. HTTP/2 Server Push

#### Nginx Configuration
```nginx
server {
    listen 443 ssl http2;
    
    # Server Push
    location = /index.html {
        http2_push /css/styles.min.css;
        http2_push /js/app.min.js;
    }
}
```

### 3. Resource Hints

```html
<!-- DNS Prefetch -->
<link rel="dns-prefetch" href="//api.luxestore.com">
<link rel="dns-prefetch" href="//cdn.luxestore.com">

<!-- Preconnect -->
<link rel="preconnect" href="https://api.luxestore.com">

<!-- Prefetch -->
<link rel="prefetch" href="/products/1">

<!-- Preload -->
<link rel="preload" href="/css/styles.css" as="style">
<link rel="preload" href="/js/app.js" as="script">
```

---

## 📱 Mobile Optimization

### 1. Touch Optimization
```css
/* Larger tap targets */
.btn {
  min-height: 44px;
  min-width: 44px;
}

/* Remove tap highlight */
* {
  -webkit-tap-highlight-color: transparent;
}

/* Smooth scrolling */
html {
  scroll-behavior: smooth;
  -webkit-overflow-scrolling: touch;
}
```

### 2. Reduce Motion
```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

---

## 🔧 Build Optimization

### Webpack Configuration
```javascript
// webpack.config.js
module.exports = {
  mode: 'production',
  optimization: {
    minimize: true,
    splitChunks: {
      chunks: 'all',
      cacheGroups: {
        vendor: {
          test: /[\\/]node_modules[\\/]/,
          name: 'vendors',
          priority: 10
        }
      }
    }
  },
  performance: {
    maxAssetSize: 244000,  // 244kb
    maxEntrypointSize: 244000,
    hints: 'warning'
  }
};
```

---

## 📊 Monitoring Performance

### Lighthouse CI
```yaml
# .lighthouserc.json
{
  "ci": {
    "collect": {
      "url": ["https://luxestore.com"],
      "numberOfRuns": 3
    },
    "assert": {
      "preset": "lighthouse:recommended",
      "assertions": {
        "categories:performance": ["error", {"minScore": 0.9}],
        "categories:accessibility": ["error", {"minScore": 0.9}],
        "categories:seo": ["error", {"minScore": 0.9}]
      }
    }
  }
}
```

### Real User Monitoring
```javascript
// Web Vitals
import {getCLS, getFID, getFCP, getLCP, getTTFB} from 'web-vitals';

function sendToAnalytics(metric) {
  const body = JSON.stringify(metric);
  fetch('/api/analytics', {method: 'POST', body, keepalive: true});
}

getCLS(sendToAnalytics);
getFID(sendToAnalytics);
getFCP(sendToAnalytics);
getLCP(sendToAnalytics);
getTTFB(sendToAnalytics);
```

---

## ✅ Optimization Checklist

### Frontend
- [ ] Minify CSS (cssnano)
- [ ] Minify JavaScript (terser)
- [ ] Optimize images (WebP, lazy load)
- [ ] Inline critical CSS
- [ ] Defer non-critical JS
- [ ] Use font-display: swap
- [ ] Enable Gzip/Brotli
- [ ] Implement lazy loading
- [ ] Add resource hints
- [ ] Remove unused CSS

### Backend
- [ ] Add database indexes
- [ ] Implement caching (Redis)
- [ ] Enable compression
- [ ] Optimize queries
- [ ] Use connection pooling
- [ ] Add CDN for static files
- [ ] Enable HTTP/2
- [ ] Implement rate limiting
- [ ] Use async tasks
- [ ] Monitor slow queries

### Infrastructure
- [ ] Use CDN (CloudFlare)
- [ ] Enable HTTP/2
- [ ] Configure caching headers
- [ ] Set up load balancing
- [ ] Database read replicas
- [ ] Auto-scaling
- [ ] Health checks
- [ ] Monitoring (Sentry)

---

## 🎯 Performance Targets

| Metric | Target | Current | Status |
|--------|--------|---------|--------|
| Page Load | < 2s | - | - |
| FCP | < 1.8s | - | - |
| LCP | < 2.5s | - | - |
| TTI | < 3.8s | - | - |
| Lighthouse | > 90 | - | - |

---

**Continuous Improvement**: Monitor, measure, optimize. Repeat monthly.
