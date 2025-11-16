"""
Test script for the Emotion Recognition API
"""
import requests
import os
import json

BASE_URL = "http://localhost:5000"

def test_health():
    """Test health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_single_upload(image_path):
    """Test single image upload"""
    print(f"Testing /upload endpoint with {image_path}...")
    
    if not os.path.exists(image_path):
        print(f"Error: Image file not found: {image_path}\n")
        return
    
    with open(image_path, 'rb') as f:
        files = {'image': f}
        response = requests.post(f"{BASE_URL}/upload", files=files)
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        if data.get('success'):
            print(f"✓ Success!")
            print(f"  Emotion: {data['emotion_result']['emotion']}")
            print(f"  Confidence: {data['emotion_result']['confidence']}%")
            print(f"  Enhanced: {data['was_enhanced']}")
            print(f"  Quality Score: {data['quality_metrics']['clarity_score']}%\n")
        else:
            print(f"✗ Error: {data.get('error')}\n")
    else:
        print(f"✗ HTTP Error: {response.text}\n")

def test_batch_upload(image_paths):
    """Test batch image upload"""
    print(f"Testing /batch endpoint with {len(image_paths)} images...")
    
    files = []
    for path in image_paths:
        if os.path.exists(path):
            files.append(('images', open(path, 'rb')))
        else:
            print(f"Warning: Skipping {path} (not found)")
    
    if not files:
        print("Error: No valid images found\n")
        return
    
    try:
        response = requests.post(f"{BASE_URL}/batch", files=files)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get('success'):
                print(f"✓ Success! Processed {data['total_processed']} images")
                for result in data['results']:
                    if result.get('success'):
                        print(f"  ✓ {result['filename']}: {result['emotion']} ({result['confidence']}%)")
                    else:
                        print(f"  ✗ {result['filename']}: {result.get('error')}")
                print()
            else:
                print(f"✗ Error: {data.get('error')}\n")
        else:
            print(f"✗ HTTP Error: {response.text}\n")
    finally:
        for _, f in files:
            f.close()

if __name__ == "__main__":
    print("=" * 60)
    print("Emotion Recognition API Test Suite")
    print("=" * 60 + "\n")
    
    # Test health
    test_health()
    
    # Test single upload (you'll need to provide a valid image path)
    test_image = "test_image.jpg"
    if os.path.exists(test_image):
        test_single_upload(test_image)
    else:
        print(f"Skipping single upload test (no {test_image} found)\n")
    
    # Test batch upload
    batch_images = ["test1.jpg", "test2.jpg", "test3.jpg"]
    existing_images = [img for img in batch_images if os.path.exists(img)]
    if existing_images:
        test_batch_upload(existing_images)
    else:
        print("Skipping batch upload test (no test images found)\n")
    
    print("=" * 60)
    print("Tests completed!")
    print("=" * 60)
