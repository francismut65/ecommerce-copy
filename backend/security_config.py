"""
Security and Performance Configuration for LUXE E-Commerce
Best practices for production deployment
"""
from flask import Flask, request, jsonify
from functools import wraps
import time
from collections import defaultdict
import hashlib

# ==================== RATE LIMITING ====================

class RateLimiter:
    """Simple in-memory rate limiter"""
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(list)
    
    def is_allowed(self, identifier):
        """Check if request is allowed"""
        now = time.time()
        window_start = now - self.window_seconds
        
        # Clean old requests
        self.requests[identifier] = [
            req_time for req_time in self.requests[identifier]
            if req_time > window_start
        ]
        
        # Check limit
        if len(self.requests[identifier]) >= self.max_requests:
            return False
        
        # Record request
        self.requests[identifier].append(now)
        return True

# Global rate limiter
rate_limiter = RateLimiter(max_requests=100, window_seconds=60)

def rate_limit(f):
    """Rate limiting decorator"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Use IP address as identifier
        identifier = request.remote_addr
        
        if not rate_limiter.is_allowed(identifier):
            return jsonify({
                'message': 'Rate limit exceeded. Please try again later.'
            }), 429
        
        return f(*args, **kwargs)
    
    return decorated_function

# ==================== SECURITY HEADERS ====================

def add_security_headers(app):
    """Add security headers to all responses"""
    
    @app.after_request
    def set_security_headers(response):
        # Prevent clickjacking
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        
        # Prevent MIME sniffing
        response.headers['X-Content-Type-Options'] = 'nosniff'
        
        # XSS Protection
        response.headers['X-XSS-Protection'] = '1; mode=block'
        
        # HTTPS only (in production)
        # response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        
        # Content Security Policy
        response.headers['Content-Security-Policy'] = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com; "
            "img-src 'self' https: data:; "
        )
        
        # Referrer Policy
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        
        # Permissions Policy
        response.headers['Permissions-Policy'] = (
            'geolocation=(), microphone=(), camera=()'
        )
        
        return response

# ==================== INPUT VALIDATION ====================

def validate_email(email):
    """Validate email format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password):
    """Validate password strength"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters"
    
    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter"
    
    if not any(c.islower() for c in password):
        return False, "Password must contain at least one lowercase letter"
    
    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one number"
    
    return True, "Valid"

def sanitize_input(text, max_length=1000):
    """Sanitize user input"""
    if not text:
        return ""
    
    # Remove potentially dangerous characters
    text = text.strip()
    text = text[:max_length]
    
    # Remove HTML tags (basic sanitization)
    import re
    text = re.sub(r'<[^>]*>', '', text)
    
    return text

# ==================== CSRF PROTECTION ====================

def generate_csrf_token():
    """Generate CSRF token"""
    import secrets
    return secrets.token_hex(32)

def verify_csrf_token(token, expected_token):
    """Verify CSRF token"""
    return token == expected_token

# ==================== PASSWORD HASHING ====================

def hash_password_secure(password, salt=None):
    """Secure password hashing with salt"""
    import hashlib
    import secrets
    
    if salt is None:
        salt = secrets.token_hex(32)
    
    # Use PBKDF2 for password hashing (better than SHA-256)
    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('utf-8'),
        100000  # iterations
    )
    
    return salt, password_hash.hex()

def verify_password_secure(password, salt, stored_hash):
    """Verify password against stored hash"""
    _, computed_hash = hash_password_secure(password, salt)
    return computed_hash == stored_hash

# ==================== API KEY AUTHENTICATION ====================

def generate_api_key():
    """Generate API key for external integrations"""
    import secrets
    return 'luxe_' + secrets.token_urlsafe(32)

def verify_api_key(api_key):
    """Verify API key (implement with database lookup)"""
    # In production, check against database
    # For now, this is a placeholder
    return api_key.startswith('luxe_')

# ==================== LOGGING CONFIGURATION ====================

def setup_logging(app):
    """Configure logging for production"""
    import logging
    from logging.handlers import RotatingFileHandler
    import os
    
    if not os.path.exists('logs'):
        os.mkdir('logs')
    
    file_handler = RotatingFileHandler(
        'logs/luxe.log',
        maxBytes=10240000,  # 10MB
        backupCount=10
    )
    
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('LUXE startup')

# ==================== PERFORMANCE MONITORING ====================

class PerformanceMonitor:
    """Monitor API endpoint performance"""
    def __init__(self):
        self.metrics = defaultdict(list)
    
    def record(self, endpoint, duration):
        """Record endpoint response time"""
        self.metrics[endpoint].append(duration)
        
        # Keep only last 1000 requests per endpoint
        if len(self.metrics[endpoint]) > 1000:
            self.metrics[endpoint].pop(0)
    
    def get_stats(self, endpoint):
        """Get performance statistics"""
        if endpoint not in self.metrics:
            return None
        
        times = self.metrics[endpoint]
        return {
            'count': len(times),
            'avg': sum(times) / len(times),
            'min': min(times),
            'max': max(times)
        }

performance_monitor = PerformanceMonitor()

def monitor_performance(f):
    """Performance monitoring decorator"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        start_time = time.time()
        result = f(*args, **kwargs)
        duration = time.time() - start_time
        
        performance_monitor.record(request.endpoint, duration)
        
        # Log slow requests (> 1 second)
        if duration > 1.0:
            print(f"⚠ Slow request: {request.endpoint} took {duration:.2f}s")
        
        return result
    
    return decorated_function

# ==================== EXAMPLE USAGE ====================

def configure_app(app):
    """Apply all security and performance configurations"""
    
    # Add security headers
    add_security_headers(app)
    
    # Setup logging
    setup_logging(app)
    
    # Configure session
    app.config['SESSION_COOKIE_SECURE'] = True  # HTTPS only
    app.config['SESSION_COOKIE_HTTPONLY'] = True  # No JS access
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'  # CSRF protection
    app.config['PERMANENT_SESSION_LIFETIME'] = 3600  # 1 hour
    
    # Additional Flask configs
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max
    app.config['JSON_SORT_KEYS'] = False  # Preserve dict order
    
    print("✓ Security and performance configurations applied")

# ==================== SECURITY CHECKLIST ====================

SECURITY_CHECKLIST = """
╔════════════════════════════════════════╗
║  Production Security Checklist         ║
╚════════════════════════════════════════╝

Environment:
□ Set DEBUG=False
□ Use secure SECRET_KEY (not hardcoded)
□ Configure DATABASE_URL from environment
□ Enable HTTPS/SSL
□ Set up firewall rules

Authentication:
□ Use strong password hashing (bcrypt/argon2)
□ Implement password strength requirements
□ Add password reset functionality
□ Enable two-factor authentication (optional)
□ Implement account lockout after failed attempts

API Security:
□ Add rate limiting
□ Implement API key authentication
□ Validate all user inputs
□ Sanitize output data
□ Use parameterized SQL queries

Headers:
□ Set security headers (CSP, HSTS, etc.)
□ Configure CORS properly
□ Disable directory listing
□ Remove server version headers

Data Protection:
□ Encrypt sensitive data at rest
□ Use HTTPS for all traffic
□ Implement proper session management
□ Regular database backups
□ Secure file uploads (if any)

Monitoring:
□ Set up error tracking (Sentry)
□ Enable access logs
□ Monitor for suspicious activity
□ Set up alerts for anomalies
□ Regular security audits

Dependencies:
□ Keep all packages updated
□ Remove unused dependencies
□ Scan for vulnerabilities
□ Pin dependency versions

Compliance:
□ GDPR compliance (if applicable)
□ PCI DSS for payment data
□ Privacy policy in place
□ Terms of service documented
"""

if __name__ == '__main__':
    print(SECURITY_CHECKLIST)
