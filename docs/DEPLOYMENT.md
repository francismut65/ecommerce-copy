# 🚀 LUXE E-Commerce Deployment Guide

Complete deployment instructions for various platforms.

---

## 📋 Pre-Deployment Checklist

- [ ] Update SECRET_KEY in production
- [ ] Configure environment variables
- [ ] Set up production database (PostgreSQL recommended)
- [ ] Configure CORS origins
- [ ] Enable HTTPS/SSL
- [ ] Set DEBUG=False
- [ ] Configure email service
- [ ] Set up monitoring
- [ ] Configure backup strategy
- [ ] Test payment integration

---

## 🌐 Heroku Deployment

### Quick Deploy
```bash
# 1. Install Heroku CLI
curl https://cli-assets.heroku.com/install.sh | sh

# 2. Login to Heroku
heroku login

# 3. Create app
heroku create luxe-store-app

# 4. Add PostgreSQL
heroku addons:create heroku-postgresql:mini

# 5. Set environment variables
heroku config:set SECRET_KEY=your-secret-key
heroku config:set FLASK_ENV=production

# 6. Deploy
git push heroku main

# 7. Initialize database
heroku run python database/init_db.py

# 8. Open app
heroku open
```

### Environment Variables
```bash
heroku config:set SECRET_KEY=random-secret-key
heroku config:set JWT_SECRET_KEY=jwt-secret
heroku config:set FLASK_ENV=production
```

### Scale Workers
```bash
heroku ps:scale web=1
```

---

## 🐳 Docker Deployment

### Build and Run
```bash
# Build image
docker build -t luxe-store .

# Run container
docker run -p 5000:5000 luxe-store

# Or use docker-compose
docker-compose up -d
```

### Production with Docker
```bash
# Build for production
docker build -t luxe-store:prod --target production .

# Run with environment file
docker run -p 5000:5000 --env-file .env luxe-store:prod

# View logs
docker logs luxe-store

# Stop container
docker stop luxe-store
```

---

## ☁️ AWS Deployment

### Option 1: AWS Elastic Beanstalk
```bash
# 1. Install EB CLI
pip install awsebcli

# 2. Initialize EB
eb init -p python-3.11 luxe-store

# 3. Create environment
eb create luxe-prod-env

# 4. Deploy
eb deploy

# 5. Open application
eb open
```

### Option 2: AWS EC2
```bash
# 1. Launch EC2 instance (Ubuntu 22.04)
# 2. SSH into instance
ssh -i your-key.pem ubuntu@your-ip

# 3. Install dependencies
sudo apt update
sudo apt install python3-pip python3-venv nginx

# 4. Clone repository
git clone your-repo-url
cd ecommerce-store

# 5. Set up virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt

# 6. Configure Nginx
sudo nano /etc/nginx/sites-available/luxe
```

Nginx Configuration:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /home/ubuntu/ecommerce-store/frontend;
    }
}
```

```bash
# 7. Enable site
sudo ln -s /etc/nginx/sites-available/luxe /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# 8. Create systemd service
sudo nano /etc/systemd/system/luxe.service
```

Systemd Service:
```ini
[Unit]
Description=LUXE E-Commerce
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/ecommerce-store/backend
ExecStart=/home/ubuntu/ecommerce-store/venv/bin/gunicorn --workers 3 --bind 127.0.0.1:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# 9. Start service
sudo systemctl start luxe
sudo systemctl enable luxe
```

---

## 🔷 DigitalOcean Deployment

### Using App Platform
```bash
# 1. Connect GitHub repository
# 2. Configure build settings
#    - Build Command: pip install -r backend/requirements.txt
#    - Run Command: gunicorn --chdir backend app:app

# 3. Add environment variables
# 4. Deploy
```

### Using Droplet
Similar to AWS EC2 instructions above.

---

## 🌊 Railway Deployment

### Quick Deploy
```bash
# 1. Install Railway CLI
npm install -g @railway/cli

# 2. Login
railway login

# 3. Initialize project
railway init

# 4. Add PostgreSQL
railway add postgresql

# 5. Deploy
railway up

# 6. Open app
railway open
```

---

## 📱 Vercel/Netlify (Frontend Only)

### Deploy Frontend to Vercel
```bash
# 1. Install Vercel CLI
npm install -g vercel

# 2. Deploy
cd frontend
vercel

# 3. Update API_URL in js/app.js to backend URL
```

### Deploy Frontend to Netlify
```bash
# 1. Install Netlify CLI
npm install -g netlify-cli

# 2. Deploy
cd frontend
netlify deploy --prod
```

---

## 🗄️ Database Migration

### SQLite to PostgreSQL
```python
# migration_script.py
import sqlite3
import psycopg2

# Connect to SQLite
sqlite_conn = sqlite3.connect('database/store.db')
sqlite_cursor = sqlite_conn.cursor()

# Connect to PostgreSQL
pg_conn = psycopg2.connect(
    host="your-host",
    database="luxestore",
    user="your-user",
    password="your-password"
)
pg_cursor = pg_conn.cursor()

# Migrate tables
tables = ['users', 'products', 'cart', 'orders', 'order_items']
for table in tables:
    # Read from SQLite
    sqlite_cursor.execute(f"SELECT * FROM {table}")
    rows = sqlite_cursor.fetchall()
    
    # Insert into PostgreSQL
    # ... migration logic ...

print("Migration complete!")
```

---

## 🔐 SSL/HTTPS Setup

### Let's Encrypt (Free)
```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo certbot renew --dry-run
```

---

## 📊 Monitoring Setup

### Application Monitoring
```bash
# Install Sentry
pip install sentry-sdk[flask]
```

Add to app.py:
```python
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration

sentry_sdk.init(
    dsn="your-sentry-dsn",
    integrations=[FlaskIntegration()]
)
```

### Server Monitoring
```bash
# Install monitoring tools
sudo apt install htop iotop nethogs

# Set up log rotation
sudo nano /etc/logrotate.d/luxe
```

---

## 🔄 CI/CD Pipeline

### GitHub Actions
```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.11
      
      - name: Install dependencies
        run: pip install -r backend/requirements.txt
      
      - name: Run tests
        run: pytest backend/test_api.py
      
      - name: Deploy to Heroku
        uses: akhileshns/heroku-deploy@v3.12.12
        with:
          heroku_api_key: ${{secrets.HEROKU_API_KEY}}
          heroku_app_name: "luxe-store-app"
          heroku_email: "your-email@example.com"
```

---

## 🔧 Production Optimizations

### Backend
```python
# Use production WSGI server
gunicorn --workers 4 --bind 0.0.0.0:5000 app:app

# Enable caching
pip install Flask-Caching

# Connection pooling
pip install psycopg2-pool
```

### Frontend
```bash
# Minify CSS
npm install -g csso-cli
csso frontend/css/styles.css -o frontend/css/styles.min.css

# Optimize images
npm install -g imagemin-cli
imagemin frontend/images/* --out-dir=frontend/images/optimized
```

---

## 📦 Backup Strategy

### Database Backups
```bash
# PostgreSQL backup
pg_dump luxestore > backup_$(date +%Y%m%d).sql

# Automated backups
0 2 * * * pg_dump luxestore > /backups/backup_$(date +\%Y\%m\%d).sql
```

### File Backups
```bash
# Backup uploads folder
tar -czf uploads_backup.tar.gz uploads/

# Sync to S3
aws s3 sync uploads/ s3://your-bucket/backups/
```

---

## 🚨 Rollback Procedure

### Heroku
```bash
# View releases
heroku releases

# Rollback to previous
heroku rollback v42
```

### Docker
```bash
# Keep previous image
docker tag luxe-store:latest luxe-store:previous

# Rollback
docker run luxe-store:previous
```

---

## ✅ Post-Deployment Verification

```bash
# Check health endpoint
curl https://your-domain.com/api/products

# Test authentication
curl -X POST https://your-domain.com/api/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123"}'

# Monitor logs
heroku logs --tail  # Heroku
docker logs -f luxe-store  # Docker
tail -f /var/log/nginx/access.log  # Nginx
```

---

## 🐛 Common Deployment Issues

### Issue: CORS errors
**Solution**: Update CORS_ORIGINS in .env

### Issue: Database connection failed
**Solution**: Check DATABASE_URL and firewall rules

### Issue: Static files not loading
**Solution**: Configure Nginx to serve static files

### Issue: 502 Bad Gateway
**Solution**: Check if backend is running on correct port

---

## 📞 Support Resources

- **Heroku Docs**: https://devcenter.heroku.com/
- **Docker Docs**: https://docs.docker.com/
- **AWS Docs**: https://docs.aws.amazon.com/
- **DigitalOcean Tutorials**: https://www.digitalocean.com/community/tutorials

---

## 🎯 Production Checklist

- [ ] Environment variables configured
- [ ] Database backed up
- [ ] HTTPS enabled
- [ ] Monitoring set up
- [ ] Error tracking configured
- [ ] Logs configured
- [ ] Backups automated
- [ ] Performance tested
- [ ] Security audit completed
- [ ] DNS configured
- [ ] Email service working
- [ ] Payment gateway tested
- [ ] Documentation updated

---

**Ready for production! 🚀**
