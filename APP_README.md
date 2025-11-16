# Emotion Recognition Web Application

A comprehensive web application for emotion recognition with intelligent fuzzy logic image enhancement.

## 🌟 Features

### Core Functionality
- **Emotion Recognition**: Detects 7 emotions (Happy, Sad, Angry, Surprise, Fear, Disgust, Neutral)
- **Automatic Image Enhancement**: Uses fuzzy logic to enhance unclear images
- **Quality Assessment**: Evaluates image clarity, sharpness, contrast, and brightness
- **Confidence Scoring**: Provides probability distribution for all emotions

### User Interfaces
1. **Single Image Analysis** (`/`)
   - Drag-and-drop or click to upload
   - Real-time preview
   - Detailed results with before/after comparison
   - Downloadable analysis report

2. **Batch Processing** (`/batch-ui`)
   - Process up to 10 images simultaneously
   - Progress tracking
   - CSV export of results
   - Summary statistics

3. **API Documentation** (`/api/docs`)
   - Complete REST API reference
   - Example requests and responses
   - Supported formats and limits

### API Endpoints

#### POST /upload
Upload and analyze a single image
```bash
curl -X POST http://localhost:5000/upload \
  -F "image=@path/to/image.jpg"
```

#### POST /batch
Process multiple images (max 10)
```bash
curl -X POST http://localhost:5000/batch \
  -F "images=@image1.jpg" \
  -F "images=@image2.jpg"
```

#### GET /health
Health check endpoint
```bash
curl http://localhost:5000/health
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Virtual environment (recommended)

### Installation

1. **Clone or navigate to the project directory**
```bash
cd your-project-directory
```

2. **Activate virtual environment**
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

3. **Install dependencies** (if not already installed)
```bash
pip install flask opencv-python numpy tensorflow pillow werkzeug
```

4. **Ensure model file exists**
Make sure `best_model_fast.keras` is in the project root

### Running the Application

```bash
python app.py
```

The application will start at `http://localhost:5000`

## 📁 Project Structure

```
.
├── app.py                      # Main Flask application
├── emotion_predictor.py        # Emotion recognition module
├── fuzzy_enhancer.py          # Fuzzy logic enhancement
├── image_quality.py           # Image quality assessment
├── test_api.py                # API testing script
├── best_model_fast.keras      # Trained emotion model
├── templates/
│   ├── index.html             # Single image UI
│   ├── batch.html             # Batch processing UI
│   └── api_docs.html          # API documentation
├── static/
│   ├── js/
│   │   └── app.js             # Enhanced JavaScript
│   └── css/
│       └── custom.css         # Custom styles
├── uploads/                   # Temporary upload folder
└── results/                   # Processed results
```

## 🎨 Image Enhancement

The application uses fuzzy logic to enhance images with:
- **Contrast Enhancement**: Improves visual distinction
- **Noise Reduction**: Removes image artifacts
- **Edge Correction**: Sharpens important features
- **Brightness Optimization**: Adjusts lighting levels

Enhancement is automatically applied when:
- Clarity score < 90%
- Blur detected
- Low contrast
- Poor brightness

## 📊 Quality Metrics

### Clarity Score (0-100%)
Overall image quality assessment combining:
- Sharpness (blur detection)
- Contrast level
- Brightness optimization
- Noise level

### Quality Levels
- **Excellent**: 95-100%
- **Good**: 85-94%
- **Fair**: 70-84%
- **Poor**: < 70%

## 🧪 Testing

### Test the API
```bash
python test_api.py
```

### Manual Testing
1. Open `http://localhost:5000` in your browser
2. Upload a test image
3. Review the analysis results

### Test with cURL
```bash
# Single image
curl -X POST http://localhost:5000/upload \
  -F "image=@test_image.jpg" \
  -o result.json

# Batch processing
curl -X POST http://localhost:5000/batch \
  -F "images=@image1.jpg" \
  -F "images=@image2.jpg" \
  -o batch_result.json
```

## 🎯 Use Cases

1. **Customer Service**: Analyze customer emotions in video calls
2. **Mental Health**: Monitor emotional states over time
3. **Education**: Assess student engagement
4. **Marketing**: Test emotional responses to content
5. **Security**: Detect suspicious behavior patterns

## 🔧 Configuration

### Modify Enhancement Threshold
Edit `app.py`:
```python
quality_metrics = assess_image_quality(image, threshold=90.0)  # Change threshold
```

### Adjust Batch Limit
Edit `app.py`:
```python
if len(files) > 10:  # Change max batch size
```

### Change Port
Edit `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change port
```

## 📈 Performance

- **Single Image**: ~1-2 seconds
- **Batch (10 images)**: ~10-15 seconds
- **Model Size**: 1.4 MB
- **Memory Usage**: ~500 MB

## 🐛 Troubleshooting

### Model Not Found
```
Error: Model file not found
Solution: Ensure best_model_fast.keras is in the project root
```

### Port Already in Use
```
Error: Address already in use
Solution: Change port in app.py or kill the process using port 5000
```

### Image Upload Fails
```
Error: Failed to read image
Solution: Ensure image is valid and < 16MB
```

## 📝 API Response Format

### Success Response
```json
{
  "success": true,
  "emotion_result": {
    "emotion": "happy",
    "confidence": "95.5",
    "all_probabilities": {
      "happy": 95.5,
      "neutral": 2.3,
      "surprise": 1.2,
      "sad": 0.5,
      "angry": 0.3,
      "fear": 0.1,
      "disgust": 0.1
    }
  },
  "quality_metrics": {
    "clarity_score": 92.5,
    "quality_level": "Good",
    "blur_score": 88.3,
    "contrast_score": 95.2,
    "brightness_score": 90.1,
    "needs_enhancement": false
  },
  "was_enhanced": false,
  "timestamp": "2025-11-10 14:30:45"
}
```

### Error Response
```json
{
  "error": "Error message description"
}
```

## 🔐 Security Considerations

- File size limited to 16MB
- Only image formats allowed
- Temporary files cleaned up after processing
- No persistent storage of uploaded images
- Input validation on all endpoints

## 🚀 Future Enhancements

- [ ] Real-time webcam emotion detection
- [ ] Multi-face detection and analysis
- [ ] Emotion tracking over time
- [ ] Export to PDF reports
- [ ] User authentication
- [ ] Database storage for history
- [ ] Advanced analytics dashboard
- [ ] Mobile app integration

## 📄 License

This project is for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📧 Support

For questions or issues, please open an issue in the repository.

---

**Built with ❤️ using Flask, TensorFlow, and OpenCV**
