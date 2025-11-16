# Emotion Recognition Project

A deep learning model for recognizing 7 facial emotions using CNN trained on the FER2013 dataset.

## 🎯 Project Results

- **Accuracy:** 57.3% on test set
- **Best Emotions:** Happy (82%), Surprise (73%)
- **Model Size:** 1.36 MB (lightweight)
- **Training Time:** ~1.5 hours on CPU

## 📁 Project Files

### Models
- `best_model_fast.keras` - Best trained model (57.24% accuracy)
- `emotion_model_fast_final.keras` - Final model after 20 epochs

### Scripts
- `train_emotion_fast.py` - Training script
- `test_model.py` - Test model on random images
- `predict_emotion.py` - Predict emotion from any image

### Results
- `training_curves_fast.png` - Training history visualization
- `confusion_matrix_fast.png` - Performance breakdown by emotion
- `test_predictions.png` - Sample predictions
- `TRAINING_SUMMARY.md` - Detailed training report

## 🚀 Quick Start

### 1. Test the Model
```bash
python test_model.py
```
This will test the model on 10 random images and show results.

### 2. Predict Emotion from Any Image
```bash
python predict_emotion.py path/to/your/image.jpg
```

Example:
```bash
python predict_emotion.py archive/test/happy/PublicTest_78209331.jpg
```

### 3. Retrain the Model
```bash
python train_emotion_fast.py
```

## 📊 Model Performance

| Emotion  | Precision | Recall | F1-Score |
|----------|-----------|--------|----------|
| Happy    | 82%       | 78%    | 80%      |
| Surprise | 73%       | 68%    | 70%      |
| Neutral  | 53%       | 58%    | 55%      |
| Angry    | 47%       | 49%    | 48%      |
| Sad      | 43%       | 50%    | 47%      |
| Fear     | 37%       | 31%    | 34%      |
| Disgust  | 55%       | 19%    | 28%      |

## 🏗️ Model Architecture

- **Input:** 48x48 grayscale images
- **Architecture:** 3 CNN blocks + 2 dense layers
- **Parameters:** 357,255 (1.36 MB)
- **Optimizer:** Adam with learning rate scheduling

## 📦 Requirements

```bash
pip install tensorflow opencv-python pillow numpy matplotlib seaborn scikit-learn
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

## 💡 Usage Examples

### Load and Use Model in Your Code
```python
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np

# Load model
model = load_model("best_model_fast.keras")

# Prepare image
img = image.load_img("test.jpg", target_size=(48, 48), color_mode='grayscale')
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Predict
predictions = model.predict(img_array)
emotions = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
emotion = emotions[np.argmax(predictions)]
confidence = np.max(predictions) * 100

print(f"Emotion: {emotion} ({confidence:.1f}%)")
```

## 📈 Training Details

- **Dataset:** FER2013 (28,709 training + 7,178 test images)
- **Epochs:** 20
- **Batch Size:** 64
- **Training Time:** ~1.5 hours on CPU
- **Hardware:** Intel CPU (NVIDIA RTX 2050 available but not used)

## 🎨 Visualizations

All visualizations are automatically generated:
- Training curves showing accuracy/loss over epochs
- Confusion matrix showing per-class performance
- Test predictions with confidence scores

## 🔧 Troubleshooting

### Model not found error
Make sure `best_model_fast.keras` is in the same directory as your script.

### Image format error
The model expects grayscale images. The scripts automatically convert images.

### Low accuracy on your images
The model was trained on FER2013 dataset. Performance may vary on different image sources.

## 📝 Notes

- Model performs best on frontal face images
- Images are automatically resized to 48x48 pixels
- Grayscale conversion is automatic
- Confidence scores indicate prediction certainty

## 🚀 Future Improvements

- Train with GPU for higher accuracy (65-75%)
- Use larger image size (224x224)
- Implement transfer learning (VGG, ResNet)
- Add data augmentation for minority classes
- Ensemble multiple models

## 📄 License

This project uses the FER2013 dataset. Please refer to the dataset's license for usage terms.

## 🙏 Acknowledgments

- FER2013 dataset creators
- TensorFlow/Keras team
- OpenCV community

---

**Created:** November 10, 2025  
**Framework:** TensorFlow 2.20.0  
**Status:** ✅ Fully functional and tested
