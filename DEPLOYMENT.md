# Deployment Guide

## Production Deployment Checklist

### Pre-Deployment

- [ ] All features tested locally
- [ ] Database backup created
- [ ] Environment variables configured
- [ ] Security review completed
- [ ] Documentation updated
- [ ] Dependencies audited

## Deployment Options

### Option 1: Traditional Server (VPS/Dedicated)

#### Backend Deployment

1. **Server Setup**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.9+
sudo apt install python3.9 python3.9-venv python3-pip -y

# Install MySQL
sudo apt install mysql-server -y
sudo mysql_secure_installation
```

2. **Application Setup**
```bash
# Clone repository
git clone <repository-url>
cd ai-task-knowledge-system

# Setup backend
cd backend
python3.9 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Install production server
pip install gunicorn
```

3. **Configure Environment**
```bash
# Create production .env
nano .env

# Set production values
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/task_knowledge_db
SECRET_KEY=<generate-strong-random-key>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

4. **Setup Systemd Service**
```bash
sudo nano /etc/systemd/system/taskapp.service
```

```ini
[Unit]
Description=Task Knowledge Management API
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/backend
Environment="PATH=/path/to/backend/venv/bin"
ExecStart=/path/to/backend/venv/bin/gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl enable taskapp
sudo systemctl start taskapp
sudo systemctl status taskapp
```

5. **Setup Nginx Reverse Proxy**
```bash
sudo apt install nginx -y
sudo nano /etc/nginx/sites-available/taskapp
```

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location / {
        root /path/to/frontend/build;
        try_files $uri /index.html;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/taskapp /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

6. **Setup SSL with Let's Encrypt**
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

#### Frontend Deployment

1. **Build Production Bundle**
```bash
cd frontend
npm install
npm run build
```

2. **Deploy to Server**
```bash
# Copy build folder to server
scp -r build/* user@server:/path/to/frontend/build/
```

3. **Update API URL**
```javascript
// frontend/src/services/api.js
const API_URL = 'https://your-domain.com/api';
```

### Option 2: Docker Deployment

1. **Create Dockerfile for Backend**
```dockerfile
# backend/Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["gunicorn", "app.main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", "-b", "0.0.0.0:8000"]
```

2. **Create Dockerfile for Frontend**
```dockerfile
# frontend/Dockerfile
FROM node:16-alpine as build

WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

3. **Create docker-compose.yml**
```yaml
version: '3.8'

services:
  mysql:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: rootpassword
      MYSQL_DATABASE: task_knowledge_db
      MYSQL_USER: taskuser
      MYSQL_PASSWORD: taskpass
    volumes:
      - mysql_data:/var/lib/mysql
    ports:
      - "3306:3306"

  backend:
    build: ./backend
    environment:
      DATABASE_URL: mysql+pymysql://taskuser:taskpass@mysql:3306/task_knowledge_db
      SECRET_KEY: your-secret-key
    depends_on:
      - mysql
    ports:
      - "8000:8000"
    volumes:
      - ./backend/uploads:/app/uploads

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend

volumes:
  mysql_data:
```

4. **Deploy with Docker**
```bash
docker-compose up -d
```

### Option 3: Cloud Platforms

#### AWS Deployment

**Backend (Elastic Beanstalk)**
```bash
# Install EB CLI
pip install awsebcli

# Initialize
cd backend
eb init -p python-3.9 task-knowledge-api

# Create environment
eb create production-env

# Deploy
eb deploy
```

**Frontend (S3 + CloudFront)**
```bash
# Build
cd frontend
npm run build

# Upload to S3
aws s3 sync build/ s3://your-bucket-name

# Create CloudFront distribution
aws cloudfront create-distribution --origin-domain-name your-bucket-name.s3.amazonaws.com
```

**Database (RDS)**
- Create MySQL RDS instance
- Update DATABASE_URL in backend

#### Heroku Deployment

**Backend**
```bash
# Create Procfile
echo "web: gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker" > Procfile

# Deploy
heroku create task-knowledge-api
heroku addons:create cleardb:ignite
heroku config:set SECRET_KEY=your-secret-key
git push heroku main
```

**Frontend**
```bash
# Deploy to Netlify or Vercel
npm run build
netlify deploy --prod --dir=build
```

#### DigitalOcean App Platform

1. Connect GitHub repository
2. Configure build settings:
   - Backend: Python, `gunicorn app.main:app`
   - Frontend: Node.js, `npm run build`
3. Add MySQL database
4. Set environment variables
5. Deploy

## Security Hardening

### 1. Environment Variables
```bash
# Generate strong SECRET_KEY
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Never commit .env files
# Use environment-specific configs
```

### 2. Database Security
```sql
-- Create dedicated user
CREATE USER 'taskapp'@'localhost' IDENTIFIED BY 'strong-password';
GRANT SELECT, INSERT, UPDATE, DELETE ON task_knowledge_db.* TO 'taskapp'@'localhost';
FLUSH PRIVILEGES;

-- Enable SSL connections
-- Regular backups
-- Limit network access
```

### 3. API Security
```python
# Add rate limiting
from slowapi import Limiter
limiter = Limiter(key_func=get_remote_address)

@app.post("/auth/login")
@limiter.limit("5/minute")
def login():
    pass

# Add CORS restrictions
allow_origins=["https://your-domain.com"]

# Add security headers
from fastapi.middleware.trustedhost import TrustedHostMiddleware
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["your-domain.com"])
```

### 4. Frontend Security
```javascript
// Use HTTPS only
// Implement CSP headers
// Sanitize user inputs
// Use secure cookies
```

## Monitoring & Logging

### 1. Application Logging
```python
# backend/app/main.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
```

### 2. Error Tracking
```bash
# Install Sentry
pip install sentry-sdk

# Configure
import sentry_sdk
sentry_sdk.init(dsn="your-sentry-dsn")
```

### 3. Performance Monitoring
```bash
# Use tools like:
- New Relic
- DataDog
- Prometheus + Grafana
```

### 4. Uptime Monitoring
```bash
# Use services like:
- UptimeRobot
- Pingdom
- StatusCake
```

## Backup Strategy

### Database Backups
```bash
# Daily automated backup
0 2 * * * mysqldump -u root -p task_knowledge_db > /backups/db_$(date +\%Y\%m\%d).sql

# Backup to S3
aws s3 cp /backups/db_$(date +\%Y\%m\%d).sql s3://your-backup-bucket/
```

### File Backups
```bash
# Backup uploads directory
tar -czf uploads_$(date +\%Y\%m\%d).tar.gz uploads/
aws s3 cp uploads_$(date +\%Y\%m\%d).tar.gz s3://your-backup-bucket/
```

### Restore Procedure
```bash
# Restore database
mysql -u root -p task_knowledge_db < backup.sql

# Restore files
tar -xzf uploads_backup.tar.gz
```

## Performance Optimization

### 1. Database Optimization
```sql
-- Add indexes
CREATE INDEX idx_task_status ON tasks(status);
CREATE INDEX idx_task_assigned ON tasks(assigned_to);
CREATE INDEX idx_activity_created ON activity_logs(created_at);

-- Optimize queries
ANALYZE TABLE tasks;
OPTIMIZE TABLE documents;
```

### 2. Caching
```python
# Install Redis
pip install redis

# Add caching
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

@app.on_event("startup")
async def startup():
    redis = aioredis.from_url("redis://localhost")
    FastAPICache.init(RedisBackend(redis), prefix="fastapi-cache")
```

### 3. CDN for Static Files
- Use CloudFlare, AWS CloudFront, or similar
- Cache static assets
- Enable compression

### 4. Load Balancing
```nginx
upstream backend {
    server backend1:8000;
    server backend2:8000;
    server backend3:8000;
}

server {
    location /api {
        proxy_pass http://backend;
    }
}
```

## Scaling Strategy

### Vertical Scaling
- Increase server resources (CPU, RAM)
- Optimize database queries
- Add caching layer

### Horizontal Scaling
- Multiple backend instances
- Load balancer
- Shared database
- Distributed file storage (S3)
- Redis for sessions

### Database Scaling
- Read replicas
- Connection pooling
- Query optimization
- Partitioning

## Maintenance

### Regular Tasks
```bash
# Update dependencies
pip list --outdated
npm outdated

# Security updates
pip install --upgrade package-name
npm update

# Database maintenance
OPTIMIZE TABLE tasks;
ANALYZE TABLE documents;

# Log rotation
logrotate /etc/logrotate.d/taskapp
```

### Health Checks
```python
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "database": check_db_connection(),
        "ai_model": check_ai_model()
    }
```

## Rollback Procedure

1. **Keep previous version**
```bash
# Tag releases
git tag -a v1.0.0 -m "Release 1.0.0"
git push origin v1.0.0
```

2. **Quick rollback**
```bash
# Revert to previous version
git checkout v1.0.0
docker-compose down
docker-compose up -d
```

3. **Database rollback**
```bash
# Restore from backup
mysql -u root -p task_knowledge_db < backup_before_update.sql
```

## Post-Deployment

### 1. Smoke Tests
- [ ] Login works
- [ ] Task creation works
- [ ] Document upload works
- [ ] Search returns results
- [ ] Analytics loads

### 2. Monitor Logs
```bash
# Check application logs
tail -f /var/log/taskapp/app.log

# Check Nginx logs
tail -f /var/log/nginx/access.log
tail -f /var/log/nginx/error.log

# Check system resources
htop
df -h
```

### 3. Performance Testing
```bash
# Load testing with Apache Bench
ab -n 1000 -c 10 https://your-domain.com/api/tasks

# Or use k6, Locust, JMeter
```

## Troubleshooting Production Issues

### High CPU Usage
- Check slow queries
- Review application logs
- Optimize AI model usage
- Add caching

### High Memory Usage
- Check for memory leaks
- Optimize FAISS index
- Add swap space
- Scale vertically

### Slow Response Times
- Enable query logging
- Add database indexes
- Implement caching
- Use CDN

### Database Connection Issues
- Check connection pool settings
- Verify database is running
- Check network connectivity
- Review firewall rules

## Cost Optimization

### AWS Cost Reduction
- Use Reserved Instances
- Enable auto-scaling
- Use S3 lifecycle policies
- Optimize RDS instance size

### General Tips
- Monitor resource usage
- Right-size instances
- Use spot instances for non-critical workloads
- Implement caching to reduce database load
- Compress static assets

## Compliance & Legal

- [ ] GDPR compliance (if applicable)
- [ ] Data encryption at rest and in transit
- [ ] Privacy policy
- [ ] Terms of service
- [ ] Cookie consent
- [ ] Data retention policy
- [ ] Backup and disaster recovery plan

## Support & Maintenance Plan

### Tier 1: Critical (Response: 1 hour)
- System down
- Data loss
- Security breach

### Tier 2: High (Response: 4 hours)
- Major feature broken
- Performance degradation
- Authentication issues

### Tier 3: Medium (Response: 24 hours)
- Minor bugs
- UI issues
- Feature requests

### Tier 4: Low (Response: 1 week)
- Cosmetic issues
- Documentation updates
- Enhancement requests
