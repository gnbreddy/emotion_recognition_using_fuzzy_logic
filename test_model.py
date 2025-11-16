# Test Emotion Recognition Model
import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import matplotlib.pyplot as plt
import random

print("🧪 Testing Emotion Recognition Model\n")

# Load the best model
print("📦 Loading trained model...")
model = load_model("best_model_fast.keras")
print("✅ Model loaded successfully!\n")

# Emotion labels
emotion_labels = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']

# Test on random images from test set
test_dir = "archive/test"
print("🎯 Testing on random images from test set...\n")

# Select 5 random test images
all_test_images = []
for emotion in emotion_labels:
    emotion_path = os.path.join(test_dir, emotion)
    if os.path.exists(emotion_path):
        images = [os.path.join(emotion_path, img) for img in os.listdir(emotion_path) 
                  if img.lower().endswith(('.jpg', '.jpeg', '.png'))]
        all_test_images.extend([(img, emotion) for img in images])

# Test 10 random images
test_samples = random.sample(all_test_images, min(10, len(all_test_images)))

correct = 0
total = 0

print("=" * 70)
for img_path, true_emotion in test_samples:
    # Load and preprocess image
    img = image.load_img(img_path, target_size=(48, 48), color_mode='grayscale')
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # Predict
    predictions = model.predict(img_array, verbose=0)
    predicted_idx = np.argmax(predictions[0])
    predicted_emotion = emotion_labels[predicted_idx]
    confidence = predictions[0][predicted_idx] * 100
    
    # Check if correct
    is_correct = predicted_emotion == true_emotion
    if is_correct:
        correct += 1
    total += 1
    
    # Display result
    status = "✅ CORRECT" if is_correct else "❌ WRONG"
    print(f"{status}")
    print(f"  True emotion:      {true_emotion}")
    print(f"  Predicted emotion: {predicted_emotion}")
    print(f"  Confidence:        {confidence:.1f}%")
    print(f"  Image:             {os.path.basename(img_path)}")
    print("-" * 70)

print(f"\n📊 Test Results: {correct}/{total} correct ({correct/total*100:.1f}% accuracy)")
print("=" * 70)

# Create visualization of predictions
print("\n📊 Creating prediction visualization...")

fig, axes = plt.subplots(2, 5, figsize=(15, 6))
fig.suptitle('Emotion Recognition Test Results', fontsize=16, fontweight='bold')

for idx, (img_path, true_emotion) in enumerate(test_samples[:10]):
    # Load image
    img = image.load_img(img_path, target_size=(48, 48), color_mode='grayscale')
    img_array = image.img_to_array(img)
    img_array_norm = img_array / 255.0
    img_array_norm = np.expand_dims(img_array_norm, axis=0)
    
    # Predict
    predictions = model.predict(img_array_norm, verbose=0)
    predicted_idx = np.argmax(predictions[0])
    predicted_emotion = emotion_labels[predicted_idx]
    confidence = predictions[0][predicted_idx] * 100
    
    # Plot
    row = idx // 5
    col = idx % 5
    ax = axes[row, col]
    ax.imshow(img, cmap='gray')
    ax.axis('off')
    
    # Color code: green if correct, red if wrong
    color = 'green' if predicted_emotion == true_emotion else 'red'
    title = f"True: {true_emotion}\nPred: {predicted_emotion}\n{confidence:.0f}%"
    ax.set_title(title, fontsize=9, color=color, fontweight='bold')

plt.tight_layout()
plt.savefig("test_predictions.png", dpi=150, bbox_inches='tight')
print("✅ Saved: test_predictions.png")

# Show prediction confidence distribution
print("\n📊 Analyzing prediction confidence...")
all_confidences = []
for img_path, _ in test_samples:
    img = image.load_img(img_path, target_size=(48, 48), color_mode='grayscale')
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    predictions = model.predict(img_array, verbose=0)
    confidence = np.max(predictions[0]) * 100
    all_confidences.append(confidence)

avg_confidence = np.mean(all_confidences)
print(f"  Average confidence: {avg_confidence:.1f}%")
print(f"  Min confidence:     {np.min(all_confidences):.1f}%")
print(f"  Max confidence:     {np.max(all_confidences):.1f}%")

print("\n✅ Testing complete!")
print("\nGenerated files:")
print("  - test_predictions.png (visual results)")
print("  - best_model_fast.keras (trained model)")
print("  - training_curves_fast.png (training history)")
print("  - confusion_matrix_fast.png (performance breakdown)")
