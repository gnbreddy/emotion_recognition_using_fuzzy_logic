"""
Quick test to verify emotion prediction speed
"""
import cv2
import numpy as np
import time
from emotion_predictor import predict_emotion

# Create a test image (random noise)
test_image = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)

print("Testing emotion prediction speed...")
print("=" * 50)

# First prediction (includes model loading)
print("\n1st prediction (includes model loading):")
start = time.time()
result1 = predict_emotion(test_image)
time1 = time.time() - start
print(f"   Time: {time1:.2f} seconds")
print(f"   Result: {result1['emotion']} ({result1['confidence']:.1f}%)")

# Second prediction (model already loaded)
print("\n2nd prediction (model cached):")
start = time.time()
result2 = predict_emotion(test_image)
time2 = time.time() - start
print(f"   Time: {time2:.2f} seconds")
print(f"   Result: {result2['emotion']} ({result2['confidence']:.1f}%)")

# Third prediction
print("\n3rd prediction (model cached):")
start = time.time()
result3 = predict_emotion(test_image)
time3 = time.time() - start
print(f"   Time: {time3:.2f} seconds")
print(f"   Result: {result3['emotion']} ({result3['confidence']:.1f}%)")

print("\n" + "=" * 50)
print(f"✅ Model loading time: {time1:.2f}s")
print(f"✅ Prediction time (cached): {time2:.2f}s")
print(f"✅ Speed improvement: {time1/time2:.1f}x faster")

if time2 < 1.0:
    print("\n✅ SUCCESS: Predictions are fast!")
else:
    print("\n⚠️  WARNING: Predictions are still slow")
