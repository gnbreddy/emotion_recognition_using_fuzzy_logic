"""
Emotion Recognition Module
Wrapper for the trained emotion recognition model
"""
import numpy as np
import cv2
from tensorflow.keras.models import load_model
from typing import Dict, Tuple

class EmotionPredictor:
    """Predict emotions from facial images"""
    
    def __init__(self, model_path: str = "best_model_fast.keras"):
        """
        Args:
            model_path: Path to the trained Keras model
        """
        self.model = load_model(model_path)
        self.emotions = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
        self.img_size = 48
    
    def preprocess_image(self, image: np.ndarray) -> np.ndarray:
        """
        Preprocess image for emotion recognition
        
        Args:
            image: Input image (BGR format)
        
        Returns:
            Preprocessed image ready for model
        """
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Resize to model input size
        resized = cv2.resize(gray, (self.img_size, self.img_size))
        
        # Normalize
        normalized = resized.astype(np.float32) / 255.0
        
        # Add batch and channel dimensions
        preprocessed = np.expand_dims(normalized, axis=0)
        preprocessed = np.expand_dims(preprocessed, axis=-1)
        
        return preprocessed
    
    def predict(self, image: np.ndarray) -> Dict:
        """
        Predict emotion from image
        
        Args:
            image: Input image (BGR format)
        
        Returns:
            Dictionary with prediction results
        """
        # Preprocess
        preprocessed = self.preprocess_image(image)
        
        # Predict
        predictions = self.model.predict(preprocessed, verbose=0)[0]
        
        # Get top prediction
        predicted_idx = int(np.argmax(predictions))
        predicted_emotion = self.emotions[predicted_idx]
        confidence = float(predictions[predicted_idx]) * 100
        
        # Get all probabilities
        all_probabilities = {
            emotion: float(float(prob) * 100)
            for emotion, prob in zip(self.emotions, predictions)
        }
        
        # Sort by probability
        sorted_emotions = sorted(
            all_probabilities.items(), 
            key=lambda x: x[1], 
            reverse=True
        )
        
        return {
            'emotion': predicted_emotion,
            'confidence': float(round(confidence, 2)),
            'all_probabilities': all_probabilities,
            'top_3_emotions': [
                {'emotion': emotion, 'probability': float(round(prob, 2))}
                for emotion, prob in sorted_emotions[:3]
            ]
        }


# Global predictor instance (loaded once)
_predictor = None

def predict_emotion(image: np.ndarray, model_path: str = "best_model_fast.keras") -> Dict:
    """
    Main function to predict emotion from image
    
    Args:
        image: Input image (BGR format from OpenCV)
        model_path: Path to trained model
    
    Returns:
        Dictionary with emotion prediction results
    """
    global _predictor
    
    # Load model only once
    if _predictor is None:
        print("Loading emotion recognition model...")
        _predictor = EmotionPredictor(model_path)
        print("Model loaded successfully!")
    
    return _predictor.predict(image)
