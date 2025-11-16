# GPU Setup Guide for NVIDIA RTX 2050

Your system has: **NVIDIA GeForce RTX 2050 (4GB VRAM)**

## Current Status

You're currently running **CPU-only** TensorFlow. To enable GPU:

## Option 1: Quick Setup (Recommended for Windows)

**Note:** TensorFlow 2.20 with Python 3.13 on Windows doesn't support automatic CUDA installation yet.

**For now, you can:**
1. Run training on CPU (slower but works):
   ```bash
   python train_emotion_model.py
   ```
   - Expected: ~15-20 seconds per epoch
   - Total time for 20 epochs: ~5-7 minutes

2. Or downgrade Python to 3.11 for GPU support (see Option 2)

## Option 2: Full GPU Setup (Requires Python 3.11)

If you want GPU acceleration (4-6x faster):

1. **Install Python 3.11:**
   - Download from: https://www.python.org/downloads/release/python-3119/
   - Install alongside your current Python

2. **Create new virtual environment with Python 3.11:**
   ```bash
   py -3.11 -m venv .venv311
   .venv311\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Install GPU-enabled TensorFlow:**
   ```bash
   pip install tensorflow[and-cuda]
   ```

4. **Verify GPU:**
   ```bash
   python check_gpu.py
   ```

## Expected Performance

- **CPU only (current)**: ~15-20 sec/epoch → 20 epochs in ~5-7 minutes
- **GPU (RTX 2050)**: ~3-5 sec/epoch → 20 epochs in ~1-2 minutes
- **Speed boost**: 4-6x faster! 🚀

## Recommendation

For this project with only 20 epochs, **CPU training is fine** - it'll take about 5-7 minutes total. GPU setup is worth it if you plan to train longer or experiment more.

## Verify Current Setup

```bash
python check_gpu.py
```

## Memory Issues (if they occur)

If you get "Out of Memory" errors, reduce batch size in `train_emotion_model.py`:
```python
batch_size=16  # Change from 32 to 16
```
