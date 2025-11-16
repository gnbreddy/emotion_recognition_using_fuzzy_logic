# CUDA Installation Guide for Your System

## Your System Specifications
- **OS**: Windows 11 (64-bit)
- **GPU**: NVIDIA GeForce RTX 2050
- **Driver Version**: 32.0.15.8157
- **Python**: 3.13.6
- **Architecture**: x64

## Recommended CUDA Version

For **NVIDIA RTX 2050** with **TensorFlow 2.20**, you need:

### ✅ CUDA Toolkit 12.3 (Recommended)
- **Download**: https://developer.nvidia.com/cuda-12-3-0-download-archive
- **Select**:
  - Operating System: Windows
  - Architecture: x86_64
  - Version: 11
  - Installer Type: exe (local)

### ✅ cuDNN 8.9 for CUDA 12.x
- **Download**: https://developer.nvidia.com/cudnn
- You'll need to create a free NVIDIA Developer account
- Select: cuDNN v8.9.x for CUDA 12.x

## Installation Steps

### Step 1: Install CUDA Toolkit 12.3

1. Download CUDA 12.3 from the link above
2. Run the installer (cuda_12.3.0_windows.exe)
3. Choose "Express Installation"
4. Wait for installation to complete (~10-15 minutes)
5. Restart your computer

### Step 2: Install cuDNN 8.9

1. Download cuDNN 8.9 ZIP file
2. Extract the ZIP file
3. Copy files to CUDA installation directory:
   ```
   From cuDNN ZIP:                    To CUDA directory:
   bin\cudnn*.dll          →          C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.3\bin\
   include\cudnn*.h        →          C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.3\include\
   lib\x64\cudnn*.lib      →          C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.3\lib\x64\
   ```

### Step 3: Set Environment Variables

The installer should set these automatically, but verify:

1. Press `Win + X` → System → Advanced system settings → Environment Variables
2. Check **System variables** for:
   - `CUDA_PATH` = `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.3`
   - `Path` should include:
     - `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.3\bin`
     - `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v12.3\libnvvp`

### Step 4: Verify CUDA Installation

Open a **NEW** terminal and run:
```bash
nvcc --version
```

Should show: `Cuda compilation tools, release 12.3`

### Step 5: Install TensorFlow with GPU Support

**IMPORTANT**: TensorFlow 2.20 with Python 3.13 has limited GPU support on Windows.

**Option A: Use Python 3.11 (Recommended for GPU)**
```bash
# Install Python 3.11 from python.org
# Create new environment
py -3.11 -m venv .venv311
.venv311\Scripts\activate
pip install tensorflow[and-cuda]
```

**Option B: Try with Python 3.13 (May not work)**
```bash
pip install tensorflow-gpu==2.15.0  # If available
```

### Step 6: Verify GPU Detection

```bash
python check_gpu.py
```

Should show: `✅ GPU DETECTED: 1 device(s)`

## Alternative: Use Google Colab (Easiest!)

If CUDA installation is too complex, use Google Colab with free GPU:

1. Upload your script to Google Colab
2. Runtime → Change runtime type → GPU (T4)
3. Run your training (faster than RTX 2050!)

## Troubleshooting

### "No GPU detected" after installation:
1. Restart computer
2. Check CUDA version matches TensorFlow requirements
3. Verify environment variables
4. Try: `pip uninstall tensorflow && pip install tensorflow[and-cuda]`

### "Out of Memory" errors:
Your RTX 2050 has 4GB VRAM. Reduce batch size:
```python
batch_size=16  # or even 8
```

### Driver issues:
Update NVIDIA drivers:
- Go to: https://www.nvidia.com/Download/index.aspx
- Select: GeForce RTX 2050
- Install latest Game Ready Driver

## Quick Decision Guide

**Choose CPU (Current Setup)** if:
- ✅ You only need to train once (20 epochs = ~5-7 minutes)
- ✅ You want to start immediately
- ✅ You don't want to spend time on CUDA setup

**Choose GPU Setup** if:
- ✅ You'll train multiple times
- ✅ You want 4-6x faster training
- ✅ You're comfortable with system configuration

**Choose Google Colab** if:
- ✅ You want GPU speed without local setup
- ✅ You have good internet connection
- ✅ You're okay with cloud-based training

## My Recommendation

For your current project (20 epochs, one-time training):
**Just use CPU** - it'll take 5-7 minutes total, which is perfectly fine!

Save GPU setup for when you need to train larger models or experiment more.
