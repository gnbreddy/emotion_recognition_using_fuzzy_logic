# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Activate Environment
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### Step 2: Start Application
```bash
# Easy way (Windows)
start_app.bat

# Easy way (Linux/Mac)
./start_app.sh

# Manual way
python app.py
```

### Step 3: Open Browser
```
http://localhost:5000
```

## 📸 Using the Application

### Single Image Analysis
1. Go to `http://localhost:5000`
2. Drag & drop an image or click to upload
3. Click "Analyze Emotion"
4. View results with confidence scores
5. Download report if needed

### Batch Processing
1. Go to `http://localhost:5000/batch-ui`
2. Select multiple images (max 10)
3. Click "Process All Images"
4. View results table
5. Download CSV report

### API Usage
```bash
# Single image
curl -X POST http://localhost:5000/upload \
  -F "image=@your_image.jpg"

# Batch processing
curl -X POST http://localhost:5000/batch \
  -F "images=@image1.jpg" \
  -F "images=@image2.jpg"

# Health check
curl http://localhost:5000/health
```

## 🔧 Common Commands

### Check if running
```bash
curl http://localhost:5000/health
```

### Stop application
```
Press Ctrl+C in terminal
```

### View logs
```bash
# Check terminal output
# Errors will be displayed in red
```

### Test API
```bash
python test_api.py
```

### Run tests
```bash
python run_tests.py
```

## 📁 Important Files

- `app.py` - Main application
- `best_model_fast.keras` - Trained model (required!)
- `templates/` - Web pages
- `static/` - CSS and JavaScript

## ❓ Troubleshooting

### Model not found
```
Error: Unable to load model
Solution: Ensure best_model_fast.keras is in project root
```

### Port already in use
```
Error: Address already in use
Solution: Kill process on port 5000 or change port in app.py
```

### Module not found
```
Error: No module named 'flask'
Solution: Activate virtual environment and install requirements
```

## 📚 More Information

- Full documentation: `APP_README.md`
- Deployment guide: `DEPLOYMENT.md`
- Project details: `PROJECT_SUMMARY.md`
- API docs: `http://localhost:5000/api/docs`

## 🎯 Features

✅ 7 emotion classes
✅ Automatic image enhancement
✅ Quality assessment
✅ Batch processing
✅ Download reports
✅ RESTful API

---

**Need help?** Check the documentation or review error messages in the terminal.
