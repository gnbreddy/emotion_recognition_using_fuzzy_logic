# Emotion Recognition Flask App - Quick Start Guide

## 🎯 What This App Does

1. **Upload an image** with a facial expression
2. **Automatic quality check** - calculates clarity score
3. **Smart enhancement** - if clarity < 90%, applies fuzzy logic enhancement
4. **Emotion detection** - recognizes 7 emotions (happy, sad, angry, etc.)
5. **Beautiful results** - shows before/after comparison + detailed metrics

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install Flask opencv-python
```

### 2. Start the Flask Server
```bash
python app.py
```

### 3. Open in Browser
```
http://localhost:5000
```

---

## 📁 Project Structure

```
DIP_project/
├── app.py                          # Flask application
├── fuzzy_enhancer.py               # Fuzzy logic enhancement (Python)
├── image_quality.py                # Quality detection
├── emotion_predictor.py            # Emotion recognition
├── best_model_fast.keras           # Trained emotion model
├── templates/
│   └── index.html                  # Web interface
├── uploads/                        # Temporary upload folder
└── requirements.txt                # Dependencies
```

---

## 🎨 Features

### Automatic Quality Detection
- **Clarity Score:** Overall image quality (0-100%)
- **Sharpness:** Blur detection using Laplacian variance
- **Contrast:** Standard deviation analysis
- **Brightness:** Optimal lighting check
- **Noise Level:** Local variance analysis

### Fuzzy Logic Enhancement (Applied if clarity < 90%)
- ✨ **Contrast Enhancement** - Fuzzy sets for dark/medium/bright pixels
- 🔇 **Noise Reduction** - Adaptive smoothing based on local variance
- 🔲 **Edge Correction** - Sobel operators with fuzzy classification

### Emotion Recognition
- 😊 **7 Emotions:** Happy, Sad, Angry, Surprise, Fear, Disgust, Neutral
- 📊 **Confidence Scores:** Shows probability for each emotion
- 🎯 **Trained Model:** 57.3% accuracy on FER2013 dataset

### User Interface
- 📸 **Drag & Drop** upload
- 🖼️ **Before/After** comparison (if enhanced)
- 📊 **Expandable metrics** (Read More button)
- 🎨 **Modern design** with gradients and animations
- 📱 **Responsive** - works on mobile and desktop

---

## 🔧 How It Works

### Processing Pipeline

```
User uploads image
    ↓
Quality Assessment
├─ Blur detection
├─ Contrast analysis
├─ Brightness check
└─ Noise detection
    ↓
Clarity Score Calculation
    ↓
Decision Point: Clarity < 90%?
    ↓
    ├─ YES → Fuzzy Enhancement
    │         ├─ Noise reduction
    │         ├─ Contrast enhancement
    │         └─ Edge correction
    ↓
    └─ NO → Skip enhancement
    ↓
Emotion Recognition
├─ Preprocess (resize to 48x48, grayscale)
├─ CNN prediction
└─ Get probabilities for all 7 emotions
    ↓
Display Results
├─ Original vs Enhanced (if applicable)
├─ Detected emotion + confidence
├─ All emotion probabilities
└─ Quality metrics (expandable)
```

---

## 📊 Quality Metrics Explained

### Clarity Score (0-100%)
- **90-100%:** Excellent - No enhancement needed
- **75-89%:** Good - Enhancement applied
- **60-74%:** Fair - Enhancement applied
- **40-59%:** Poor - Enhancement applied
- **0-39%:** Very Poor - Enhancement applied

### Individual Metrics

**Sharpness (Blur Score)**
- Measures image sharpness using Laplacian variance
- Higher = sharper image
- Low scores trigger blur removal

**Contrast**
- Measures pixel intensity variation
- Higher = better contrast
- Low scores trigger contrast enhancement

**Brightness**
- Optimal range: 30-70%
- Too dark or too bright triggers adjustment

**Noise Level**
- Measures local pixel variance
- Lower variance = less noise
- High noise triggers noise reduction

---

## 🎯 Usage Examples

### Example 1: Clear Image
```
Upload: High-quality photo
↓
Clarity: 95% (Excellent)
↓
Enhancement: SKIPPED
↓
Emotion: Happy (85% confidence)
```

### Example 2: Unclear Image
```
Upload: Blurry, low-contrast photo
↓
Clarity: 65% (Fair)
↓
Enhancement: APPLIED
  ✓ Noise Reduction
  ✓ Contrast Enhancement
  ✓ Edge Correction
↓
Emotion: Surprise (72% confidence)
```

---

## 🛠️ Customization

### Adjust Clarity Threshold
In `app.py`, line 67:
```python
quality_metrics = assess_image_quality(image, threshold=90.0)
```
Change `90.0` to your preferred threshold (0-100)

### Adjust Enhancement Strength
In `fuzzy_enhancer.py`, modify parameters:
- Noise reduction: `threshold=50.0, smoothing_factor=0.6`
- Edge correction: `sensitivity=50.0`

### Change Port
In `app.py`, last line:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```
Change `port=5000` to your preferred port

---

## 🐛 Troubleshooting

### "Model not found" error
Make sure `best_model_fast.keras` is in the same directory as `app.py`

### "Module not found" error
Install missing dependencies:
```bash
pip install Flask opencv-python tensorflow numpy
```

### Port already in use
Change the port in `app.py` or kill the process using port 5000

### Images not displaying
Check browser console for errors. Make sure images are valid formats.

---

## 📈 Performance

- **Quality Check:** < 0.1 seconds
- **Enhancement:** 0.5-2 seconds (depends on image size)
- **Emotion Recognition:** 0.1-0.3 seconds
- **Total Processing:** 1-3 seconds per image

---

## 🎓 Technical Details

### Fuzzy Logic Implementation
- **Membership Functions:** Triangular, Trapezoidal
- **Defuzzification:** Weighted average method
- **Processing:** Pixel-by-pixel analysis

### Emotion Recognition
- **Model:** Lightweight CNN (357K parameters)
- **Input:** 48x48 grayscale images
- **Output:** 7 emotion probabilities

### Quality Detection
- **Blur:** Laplacian variance
- **Contrast:** Standard deviation
- **Brightness:** Mean intensity
- **Noise:** Local variance analysis

---

## 🔮 Future Enhancements

- [ ] Real-time webcam emotion detection
- [ ] Batch processing multiple images
- [ ] Export results as PDF report
- [ ] Face detection and cropping
- [ ] Emotion timeline for videos
- [ ] API endpoints for integration

---

## ✅ Testing Checklist

- [ ] Upload clear image → Should skip enhancement
- [ ] Upload blurry image → Should apply enhancement
- [ ] Check before/after comparison
- [ ] Verify emotion detection works
- [ ] Test "Read More" expandable section
- [ ] Try "Analyze Another Image" button
- [ ] Test drag & drop upload
- [ ] Check on mobile device

---

**Created:** November 10, 2025  
**Framework:** Flask + TensorFlow + OpenCV  
**Status:** Ready to run!
