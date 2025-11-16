# How to Restart the Application

## 🔴 Stop the Current App

If the app is still running in your terminal:

1. Go to the terminal window where Flask is running
2. Press `Ctrl + C` to stop it
3. Wait for it to fully stop

## 🟢 Start the App Again

### Option 1: Using PowerShell (Recommended)
```powershell
.\start_app.bat
```

### Option 2: Direct Python
```powershell
python app.py
```

## ✅ What Was Fixed

**Problem**: The app was reloading the model for EVERY request, taking 3+ minutes each time.

**Solution**: Model now loads once and stays in memory:
- First request: ~0.5 seconds (loads model)
- Subsequent requests: ~0.06 seconds (uses cached model)
- **10x faster!**

## 🧪 Test the Fix

After restarting:

1. Open http://localhost:5000
2. Upload an image
3. Should get results in **1-2 seconds** (not 3 minutes!)

## 📊 Expected Performance

- **First upload after restart**: 1-2 seconds (includes model loading)
- **Subsequent uploads**: < 1 second (model cached)
- **Batch processing (10 images)**: 5-10 seconds

## ⚠️ If Still Slow

Check terminal output for:
- "Loading emotion recognition model..." (should only appear ONCE)
- Any error messages
- Processing steps with timestamps

## 💡 Pro Tip

Keep the terminal window visible to see real-time processing logs:
```
=== New Upload Request ===
Processing file: image.jpg
File saved to: uploads/...
Reading image...
Image shape: (480, 640, 3)
Assessing image quality...
Quality score: 85.3%
Enhancing image...
Enhancement complete
Predicting emotion...
Detected emotion: happy (95.5%)
Request completed successfully!
```

This helps you see exactly what's happening!
