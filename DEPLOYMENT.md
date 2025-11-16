# Deployment Guide

## Local Development

### Quick Start
```bash
# Windows
start_app.bat

# Linux/Mac
chmod +x start_app.sh
./start_app.sh
```

### Manual Start
```bash
# Activate virtual environment
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Run application
python app.py
```

## Docker Deployment

### Build and Run with Docker
```bash
# Build the image
docker build -t emotion-recognition .

# Run the container
docker run -p 5000:5000 emotion-recognition
```

### Using Docker Compose
```bash
# Start the service
docker-compose up -d

# View logs
docker-compose logs -f

# Stop the service
docker-compose down
```

## Production Deployment

### Prerequisites
- Python 3.8+
- 2GB RAM minimum
- 1GB disk space

### Environment Variables
```bash
export FLASK_ENV=production
export SECRET_KEY=your-secure-secret-key
export PORT=5000
```

### Using Gunicorn (Recommended)

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Create `wsgi.py`:
```python
from app import app

if __name__ == "__main__":
    app.run()
```

3. Run with Gunicorn:
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 --timeout 120 wsgi:app
```

### Nginx Configuration

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        
        # Increase timeout for image processing
        proxy_read_timeout 120s;
        proxy_connect_timeout 120s;
        
        # Increase max body size for image uploads
        client_max_body_size 16M;
    }
}
```

### Systemd Service (Linux)

Create `/etc/systemd/system/emotion-recognition.service`:

```ini
[Unit]
Description=Emotion Recognition Web Application
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/app
Environment="PATH=/path/to/app/.venv/bin"
ExecStart=/path/to/app/.venv/bin/gunicorn --bind 0.0.0.0:5000 --workers 4 wsgi:app

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable emotion-recognition
sudo systemctl start emotion-recognition
sudo systemctl status emotion-recognition
```

## Cloud Deployment

### Heroku

1. Create `Procfile`:
```
web: gunicorn wsgi:app
```

2. Deploy:
```bash
heroku create your-app-name
git push heroku main
```

### AWS EC2

1. Launch EC2 instance (t2.medium recommended)
2. Install dependencies:
```bash
sudo apt update
sudo apt install python3-pip python3-venv nginx
```

3. Clone repository and setup:
```bash
git clone your-repo
cd your-repo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

4. Configure Nginx and systemd as shown above

### Google Cloud Run

1. Build container:
```bash
gcloud builds submit --tag gcr.io/PROJECT-ID/emotion-recognition
```

2. Deploy:
```bash
gcloud run deploy emotion-recognition \
  --image gcr.io/PROJECT-ID/emotion-recognition \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --memory 2Gi \
  --timeout 120
```

## Performance Optimization

### 1. Use Production WSGI Server
- Gunicorn (recommended)
- uWSGI
- Waitress

### 2. Enable Caching
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})
```

### 3. Load Balancing
Use multiple workers:
```bash
gunicorn --workers 4 --threads 2 wsgi:app
```

### 4. CDN for Static Files
Serve static files through CDN (CloudFlare, AWS CloudFront)

### 5. Database for Results
Store results in Redis or PostgreSQL for persistence

## Monitoring

### Health Check
```bash
curl http://localhost:5000/health
```

### Logs
```bash
# Docker
docker-compose logs -f

# Systemd
sudo journalctl -u emotion-recognition -f

# Application logs
tail -f app.log
```

### Metrics to Monitor
- Response time
- Memory usage
- CPU usage
- Request rate
- Error rate

## Security Checklist

- [ ] Change SECRET_KEY in production
- [ ] Enable HTTPS
- [ ] Set up firewall rules
- [ ] Implement rate limiting
- [ ] Add authentication if needed
- [ ] Regular security updates
- [ ] Input validation
- [ ] File upload restrictions

## Backup

### Model Files
```bash
# Backup model
cp best_model_fast.keras backups/model_$(date +%Y%m%d).keras
```

### Database (if using)
```bash
# PostgreSQL
pg_dump dbname > backup.sql

# Redis
redis-cli BGSAVE
```

## Troubleshooting

### Port Already in Use
```bash
# Find process
lsof -i :5000  # Linux/Mac
netstat -ano | findstr :5000  # Windows

# Kill process
kill -9 PID
```

### Out of Memory
- Reduce number of workers
- Increase server RAM
- Implement request queuing

### Slow Response
- Check image size
- Monitor CPU usage
- Consider GPU acceleration
- Implement caching

## Scaling

### Horizontal Scaling
- Use load balancer (Nginx, HAProxy)
- Deploy multiple instances
- Share session storage (Redis)

### Vertical Scaling
- Increase server resources
- Use GPU for inference
- Optimize model size

## Support

For deployment issues:
1. Check logs
2. Verify all dependencies installed
3. Ensure model file exists
4. Test with health endpoint
5. Review error messages

---

**Last Updated**: November 2025
