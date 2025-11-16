"""
Kaggle Dataset Downloader for Emotion Recognition
Follow the steps below to download the dataset
"""

import os
import sys

print("=" * 60)
print("KAGGLE DATASET SETUP GUIDE")
print("=" * 60)

# Check if kaggle.json exists
kaggle_dir = os.path.expanduser("~/.kaggle")
kaggle_json = os.path.join(kaggle_dir, "kaggle.json")

if not os.path.exists(kaggle_json):
    print("\n⚠️  Kaggle API credentials not found!")
    print("\n📋 SETUP STEPS:")
    print("\n1. Go to: https://www.kaggle.com/settings/account")
    print("2. Scroll down to 'API' section")
    print("3. Click 'Create New Token'")
    print("4. This downloads 'kaggle.json' file")
    print(f"5. Move kaggle.json to: {kaggle_dir}")
    print("\n💡 Quick command to create the directory:")
    print(f"   mkdir {kaggle_dir}")
    print("\nAfter placing kaggle.json, run this script again!")
    sys.exit(1)

print("✅ Kaggle credentials found!")
print("\n🔽 Downloading FER2013 emotion dataset...")
print("   Dataset: msambare/fer2013")
print("   Size: ~300MB")
print("   Classes: 7 emotions (angry, disgust, fear, happy, neutral, sad, surprise)")

# Download command
os.system("kaggle datasets download -d msambare/fer2013")

print("\n✅ Download complete!")
print("\n📦 Extracting dataset...")

import zipfile
zip_file = "fer2013.zip"
if os.path.exists(zip_file):
    with zipfile.ZipFile(zip_file, 'r') as zip_ref:
        zip_ref.extractall(".")
    print("✅ Extraction complete!")
    
    # Check what was extracted
    if os.path.exists("train") and os.path.exists("test"):
        print("\n📁 Dataset structure:")
        print("   ├── train/")
        for emotion in os.listdir("train"):
            if os.path.isdir(os.path.join("train", emotion)):
                count = len(os.listdir(os.path.join("train", emotion)))
                print(f"   │   ├── {emotion}/ ({count} images)")
        print("   └── test/")
        for emotion in os.listdir("test"):
            if os.path.isdir(os.path.join("test", emotion)):
                count = len(os.listdir(os.path.join("test", emotion)))
                print(f"       ├── {emotion}/ ({count} images)")
        
        print("\n✅ Dataset ready!")
        print("\n🎯 Next step: Update emotion_recognition_local.py")
        print("   Change ZIP_PATH to use the extracted folders directly")
    else:
        print(f"\n⚠️  Unexpected structure. Check the extracted files.")
else:
    print(f"\n❌ Error: {zip_file} not found!")

print("\n" + "=" * 60)
