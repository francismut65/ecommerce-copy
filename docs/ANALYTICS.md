"""
Analytics and Monitoring Integration Guide for LUXE E-Commerce
Track user behavior, sales, and system performance
"""

# ==================== GOOGLE ANALYTICS ====================

GOOGLE_ANALYTICS_SNIPPET = """
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
  
  // Track custom events
  function trackEvent(category, action, label, value) {
    gtag('event', action, {
      'event_category': category,
      'event_label': label,
      'value': value
    });
  }
  
  // E-commerce tracking
  function trackPurchase(transaction) {
    gtag('event', 'purchase', {
      transaction_id: transaction.id,
      value: transaction.total,
      currency: 'USD',
      items: transaction.items
    });
  }
</script>

<!-- Add to index.html <head> section -->
"""

# ==================== TRACKING EVENTS ====================

TRACKING_EVENTS_JS = """
// Add to app.js

// Track product views
function trackProductView(product) {
  if (typeof gtag !== 'undefined') {
    gtag('event', 'view_item', {
      items: [{
        id: product.id,
        name: product.name,
        category: product.category,
        price: product.price
      }]
    });
  }
}

// Track add to cart
function trackAddToCart(product, quantity) {
  if (typeof gtag !== 'undefined') {
    gtag('event', 'add_to_cart', {
      items: [{
        id: product.id,
        name: product.name,
        category: product.category,
        price: product.price,
        quantity: quantity
      }]
    });
  }
}

// Track remove from cart
function trackRemoveFromCart(product) {
  if (typeof gtag !== 'undefined') {
    gtag('event', 'remove_from_cart', {
      items: [{
        id: product.id,
        name: product.name
      }]
    });
  }
}

// Track checkout initiation
function trackBeginCheckout(cart) {
  if (typeof gtag !== 'undefined') {
    gtag('event', 'begin_checkout', {
      value: cart.total,
      currency: 'USD',
      items: cart.items.map(item => ({
        id: item.product_id,
        name: item.name,
        price: item.price,
        quantity: item.quantity
      }))
    });
  }
}

// Track purchase completion
function trackPurchase(orderData) {
  if (typeof gtag !== 'undefined') {
    gtag('event', 'purchase', {
      transaction_id: orderData.transaction_id,
      value: orderData.total,
      currency: 'USD',
      items: orderData.items.map(item => ({
        id: item.product_id,
        name: item.name,
        price: item.price,
        quantity: item.quantity
      }))
    });
  }
}

// Track search
function trackSearch(query) {
  if (typeof gtag !== 'undefined') {
    gtag('event', 'search', {
      search_term: query
    });
  }
}

// Integrate into existing functions:
// - Call trackProductView() in openProductDetail()
// - Call trackAddToCart() in addToCart()
// - Call trackBeginCheckout() in openCheckoutModal()
// - Call trackPurchase() in handleCheckout() success
// - Call trackSearch() in handleSearch()
"""

# ==================== FACEBOOK PIXEL ====================

FACEBOOK_PIXEL = """
<!-- Facebook Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', 'YOUR_PIXEL_ID');
fbq('track', 'PageView');

// Track events
function fbTrackAddToCart(product) {
  fbq('track', 'AddToCart', {
    content_name: product.name,
    content_category: product.category,
    content_ids: [product.id],
    value: product.price,
    currency: 'USD'
  });
}

function fbTrackPurchase(orderData) {
  fbq('track', 'Purchase', {
    value: orderData.total,
    currency: 'USD',
    content_ids: orderData.items.map(i => i.product_id),
    content_type: 'product'
  });
}
</script>
"""

# ==================== MIXPANEL ====================

MIXPANEL_INTEGRATION = """
<!-- Mixpanel -->
<script>
(function(c,a){if(!a.__SV){var b=window;try{var d,m,j,k=b.location,f=k.hash;d=function(a,b){return(m=a.match(RegExp(b+"=([^&]*)")))?m[1]:null};f&&d(f,"state")&&(j=JSON.parse(decodeURIComponent(d(f,"state"))),"mpeditor"===j.action&&(b.sessionStorage.setItem("_mpcehash",f),history.replaceState(j.desiredHash||"",c.title,k.pathname+k.search)))}catch(n){}var l,h;window.mixpanel=a;a._i=[];a.init=function(b,d,g){function c(b,i){var a=i.split(".");2==a.length&&(b=b[a[0]],i=a[1]);b[i]=function(){b.push([i].concat(Array.prototype.slice.call(arguments,0)))}}var e=a;"undefined"!==typeof g?e=a[g]=[]:g="mixpanel";e.people=e.people||[];e.toString=function(b){var a="mixpanel";"mixpanel"!==g&&(a+="."+g);b||(a+=" (stub)");return a};e.people.toString=function(){return e.toString(1)+".people (stub)"};l="disable time_event track track_pageview track_links track_forms track_with_groups add_group set_group remove_group register register_once alias unregister identify name_tag set_config reset opt_in_tracking opt_out_tracking has_opted_in_tracking has_opted_out_tracking clear_opt_in_out_tracking people.set people.set_once people.unset people.increment people.append people.union people.track_charge people.clear_charges people.delete_user people.remove".split(" ");
for(h=0;h<l.length;h++)c(e,l[h]);var f="set set_once union unset remove delete".split(" ");e.get_group=function(){function a(c){b[c]=function(){call2_args=arguments;call2=[c].concat(Array.prototype.slice.call(call2_args,0));e.push([d,call2])}}for(var b={},d=["get_group"].concat(Array.prototype.slice.call(arguments,0)),c=0;c<f.length;c++)a(f[c]);return b};a._i.push([b,d,g])};a.__SV=1.2;b=c.createElement("script");b.type="text/javascript";b.async=!0;b.src="undefined"!==typeof MIXPANEL_CUSTOM_LIB_URL?MIXPANEL_CUSTOM_LIB_URL:"file:"===c.location.protocol&&"//cdn.mxpnl.com/libs/mixpanel-2-latest.min.js".match(/^\\/\\//)?"https://cdn.mxpnl.com/libs/mixpanel-2-latest.min.js":"//cdn.mxpnl.com/libs/mixpanel-2-latest.min.js";d=c.getElementsByTagName("script")[0];d.parentNode.insertBefore(b,d)}})(document,window.mixpanel||[]);

mixpanel.init('YOUR_TOKEN');

// Track user actions
mixpanel.track('Page View', {
  'Page': window.location.pathname
});

function mixpanelTrackPurchase(orderData) {
  mixpanel.track('Purchase', {
    'Order ID': orderData.order_id,
    'Total': orderData.total,
    'Items': orderData.items.length
  });
}
</script>
"""

# ==================== BACKEND ANALYTICS ====================

BACKEND_ANALYTICS = """
# Add to app.py

from datetime import datetime
import json

class AnalyticsLogger:
    '''Log analytics events to database or file'''
    
    def __init__(self):
        self.log_file = 'logs/analytics.jsonl'
    
    def log_event(self, event_type, user_id, data):
        '''Log an analytics event'''
        event = {
            'timestamp': datetime.utcnow().isoformat(),
            'type': event_type,
            'user_id': user_id,
            'data': data
        }
        
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(event) + '\\n')

analytics = AnalyticsLogger()

# Add to endpoints:

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    # ... existing code ...
    analytics.log_event('product_view', None, {
        'product_id': product_id,
        'ip': request.remote_addr
    })
    return jsonify(product)

@app.route('/api/orders', methods=['POST'])
@token_required
def create_order(current_user_id):
    # ... existing code ...
    analytics.log_event('purchase', current_user_id, {
        'order_id': order_id,
        'total': total,
        'items_count': len(cart_items)
    })
    return jsonify(order_data)
"""

# ==================== MONITORING WITH SENTRY ====================

SENTRY_INTEGRATION = """
# Install: pip install sentry-sdk[flask]

import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="YOUR_SENTRY_DSN",
    integrations=[FlaskIntegration()],
    traces_sample_rate=1.0,
    profiles_sample_rate=1.0,
)

# Sentry will automatically capture errors and performance metrics
"""

# ==================== PROMETHEUS METRICS ====================

PROMETHEUS_INTEGRATION = """
# Install: pip install prometheus-flask-exporter

from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

# Custom metrics
order_counter = metrics.counter(
    'luxe_orders_total',
    'Total number of orders'
)

revenue_gauge = metrics.gauge(
    'luxe_revenue_total',
    'Total revenue'
)

# Update metrics
@app.route('/api/orders', methods=['POST'])
def create_order():
    # ... existing code ...
    order_counter.inc()
    revenue_gauge.set(total_revenue)
    return jsonify(order_data)

# Metrics endpoint: http://localhost:5000/metrics
"""

# ==================== CUSTOM DASHBOARD ====================

CUSTOM_DASHBOARD_SQL = """
-- Analytics queries for custom dashboard

-- Daily revenue
SELECT 
    DATE(created_at) as date,
    COUNT(*) as orders,
    SUM(total) as revenue
FROM orders
GROUP BY DATE(created_at)
ORDER BY date DESC
LIMIT 30;

-- Top selling products
SELECT 
    p.name,
    p.category,
    COUNT(oi.id) as times_ordered,
    SUM(oi.quantity) as units_sold,
    SUM(oi.price * oi.quantity) as revenue
FROM products p
JOIN order_items oi ON p.id = oi.product_id
GROUP BY p.id
ORDER BY units_sold DESC
LIMIT 10;

-- User acquisition
SELECT 
    DATE(created_at) as date,
    COUNT(*) as new_users
FROM users
GROUP BY DATE(created_at)
ORDER BY date DESC;

-- Average order value
SELECT 
    AVG(total) as avg_order_value,
    MIN(total) as min_order,
    MAX(total) as max_order
FROM orders;

-- Conversion rate (orders / unique visitors)
-- Requires visitor tracking

-- Cart abandonment
SELECT 
    COUNT(DISTINCT user_id) as users_with_carts,
    (SELECT COUNT(DISTINCT user_id) FROM orders) as users_with_orders
FROM cart;
"""

def main():
    print("""
    ╔════════════════════════════════════════╗
    ║  LUXE Analytics Integration Guide      ║
    ╚════════════════════════════════════════╝
    
    Available Integrations:
    
    1. Google Analytics
       - Page views and e-commerce tracking
       - Custom events (add to cart, purchase, etc.)
       - Free tier available
    
    2. Facebook Pixel
       - Ad campaign tracking
       - Conversion optimization
       - Retargeting capabilities
    
    3. Mixpanel
       - User behavior analytics
       - Funnel analysis
       - Cohort tracking
    
    4. Backend Analytics
       - Custom event logging
       - Database analytics
       - Privacy-focused
    
    5. Sentry
       - Error tracking
       - Performance monitoring
       - Real-time alerts
    
    6. Prometheus + Grafana
       - Infrastructure monitoring
       - Custom metrics
       - Real-time dashboards
    
    Implementation Steps:
    
    1. Choose your analytics tools
    2. Sign up and get tracking IDs
    3. Add snippets to index.html
    4. Integrate tracking calls in app.js
    5. Set up backend logging
    6. Create monitoring dashboards
    7. Set up alerts
    
    Privacy Considerations:
    - Comply with GDPR/CCPA
    - Add cookie consent banner
    - Provide opt-out option
    - Anonymize IP addresses
    - Clear data retention policy
    
    See code snippets above for implementation details.
    """)

if __name__ == '__main__':
    main()
