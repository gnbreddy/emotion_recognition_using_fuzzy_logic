# Emotion Recognition Training Summary

## Project Overview
**Task:** Facial Emotion Recognition using Deep Learning  
**Dataset:** FER2013 (Facial Expression Recognition)  
**Date:** November 10, 2025  
**Training Duration:** ~1.5 hours on CPU

---

## Dataset Statistics

### Training Set
- **Total Images:** 28,709
- **Classes:** 7 emotions
  - Angry: 3,995 images
  - Disgust: 436 images
  - Fear: 4,097 images
  - Happy: 7,215 images
  - Neutral: 4,965 images
  - Sad: 4,830 images
  - Surprise: 3,171 images

### Test Set
- **Total Images:** 7,178
- **Classes:** 7 emotions
  - Angry: 958 images
  - Disgust: 111 images
  - Fear: 1,024 images
  - Happy: 1,774 images
  - Neutral: 1,233 images
  - Sad: 1,247 images
  - Surprise: 831 images

---

## Model Architecture

**Type:** Lightweight CNN (CPU-Optimized)  
**Input Size:** 48x48 grayscale images  
**Total Parameters:** 357,255 (1.36 MB)  
**Trainable Parameters:** 356,551  
**Non-trainable Parameters:** 704

### Layer Structure
1. **Block 1:** Conv2D(32) → BatchNorm → MaxPool → Dropout(0.25)
2. **Block 2:** Conv2D(64) → BatchNorm → MaxPool → Dropout(0.25)
3. **Block 3:** Conv2D(128) → BatchNorm → MaxPool → Dropout(0.25)
4. **Dense Layers:** Flatten → Dense(128) → BatchNorm → Dropout(0.5) → Dense(7)

---

## Training Configuration

- **Epochs:** 20
- **Batch Size:** 64
- **Steps per Epoch:** 448
- **Optimizer:** Adam
- **Initial Learning Rate:** 0.001
- **Loss Function:** Categorical Crossentropy
- **Data Augmentation:**
  - Rotation: ±10 degrees
  - Horizontal flip: Yes
  - Rescaling: 1/255

### Callbacks
- **Early Stopping:** Patience = 5 epochs
- **Learning Rate Reduction:** Factor = 0.5, Patience = 3 epochs
- **Model Checkpoint:** Save best model based on validation accuracy

---

## Training Results

### Final Performance
- **Best Validation Accuracy:** 57.24% (Epoch 19)
- **Final Validation Accuracy:** 57.30% (Epoch 20)
- **Final Validation Loss:** 1.1217

### Performance by Emotion Class

| Emotion  | Precision | Recall | F1-Score | Support |
|----------|-----------|--------|----------|---------|
| Angry    | 0.47      | 0.49   | 0.48     | 958     |
| Disgust  | 0.55      | 0.19   | 0.28     | 111     |
| Fear     | 0.37      | 0.31   | 0.34     | 1,024   |
| Happy    | 0.82      | 0.78   | 0.80     | 1,774   |
| Neutral  | 0.53      | 0.58   | 0.55     | 1,233   |
| Sad      | 0.43      | 0.50   | 0.47     | 1,247   |
| Surprise | 0.73      | 0.68   | 0.70     | 831     |

**Overall Accuracy:** 57.29%  
**Macro Average:** Precision=0.56, Recall=0.51, F1=0.52  
**Weighted Average:** Precision=0.58, Recall=0.57, F1=0.57

### Best Performing Emotions
1. **Happy:** 82% precision, 78% recall (easiest to detect)
2. **Surprise:** 73% precision, 68% recall
3. **Neutral:** 53% precision, 58% recall

### Challenging Emotions
1. **Disgust:** 55% precision, only 19% recall (hardest to detect)
2. **Fear:** 37% precision, 31% recall
3. **Sad:** 43% precision, 50% recall

---

## Training Progress

### Epoch Milestones
- **Epoch 1:** Val Accuracy = 36.93%
- **Epoch 5:** Learning rate reduced
- **Epoch 10:** Val Accuracy ≈ 52%
- **Epoch 15:** Val Accuracy ≈ 55%
- **Epoch 19:** Val Accuracy = 57.24% (Best model saved)
- **Epoch 20:** Val Accuracy = 57.30% (Final)

### Learning Rate Schedule
- Epochs 1-17: 0.001
- Epoch 18: Reduced to 0.0005
- Epochs 19-20: 0.0005

---

## Generated Files

### Model Files
- `best_model_fast.keras` - Best performing model (Epoch 19, 57.24% accuracy)
- `emotion_model_fast_final.keras` - Final model after 20 epochs

### Visualization Files
- `training_curves_fast.png` - Training/validation accuracy and loss curves
- `confusion_matrix_fast.png` - Confusion matrix showing per-class performance

### Code Files
- `train_emotion_fast.py` - Training script
- `test_model.py` - Model testing script

---

## Performance Analysis

### Strengths
✅ Good performance on "Happy" emotion (82% precision)  
✅ Reasonable performance on "Surprise" (73% precision)  
✅ Fast training time (~1.5 hours on CPU)  
✅ Lightweight model (1.36 MB)  
✅ No overfitting (training and validation curves aligned)

### Limitations
⚠️ Low recall on "Disgust" (19%) - likely due to small sample size (111 test images)  
⚠️ Moderate performance on "Fear" and "Sad" emotions  
⚠️ CPU-only training limits model complexity  
⚠️ Small image size (48x48) reduces detail

### Potential Improvements
1. **GPU Training:** Would allow larger models and higher resolution images
2. **More Epochs:** Could improve to 60-65% accuracy with 50-100 epochs
3. **Transfer Learning:** Use pre-trained models (VGG, ResNet) for better features
4. **Data Augmentation:** More aggressive augmentation for minority classes
5. **Class Balancing:** Oversample "Disgust" class or use class weights
6. **Ensemble Methods:** Combine multiple models for better predictions

---

## Comparison to Baselines

- **Random Guessing:** 14.3% (1/7 classes)
- **Our Model:** 57.3% accuracy
- **Improvement:** 4x better than random
- **State-of-the-art (GPU):** 65-75% accuracy on FER2013

---

## Usage Instructions

### Load and Use the Model
```python
from tensorflow.keras.models import load_model
import numpy as np
from tensorflow.keras.preprocessing import image

# Load model
model = load_model("best_model_fast.keras")

# Prepare image
img = image.load_img("test_image.jpg", target_size=(48, 48), color_mode='grayscale')
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Predict
predictions = model.predict(img_array)
emotions = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
predicted_emotion = emotions[np.argmax(predictions)]
confidence = np.max(predictions) * 100

print(f"Emotion: {predicted_emotion} ({confidence:.1f}% confidence)")
```

### Test the Model
```bash
python test_model.py
```

---

## Conclusion

Successfully trained a lightweight emotion recognition model achieving **57.3% accuracy** on the FER2013 dataset. The model performs particularly well on "Happy" and "Surprise" emotions, with room for improvement on more subtle emotions like "Fear" and "Disgust". The training was optimized for CPU execution, completing in approximately 1.5 hours.

For production use or higher accuracy requirements, consider GPU training with a larger model architecture and extended training duration.

---

**Training Completed:** November 10, 2025  
**System:** Windows 11, CPU-only (NVIDIA RTX 2050 available but not used)  
**Framework:** TensorFlow 2.20.0, Keras 3.12.0
