"""
Image Quality Assessment Module
Detects blur, contrast, brightness and calculates clarity score
"""
import cv2
import numpy as np
from typing import Dict

class ImageQualityDetector:
    """Assess image quality and determine if enhancement is needed"""
    
    def __init__(self, clarity_threshold: float = 90.0):
        """
        Args:
            clarity_threshold: Minimum clarity percentage (0-100) to skip enhancement
        """
        self.clarity_threshold = clarity_threshold
    
    def detect_blur(self, image: np.ndarray) -> float:
        """
        Detect blur using Laplacian variance method
        Higher values = sharper image
        
        Returns:
            Blur score (0-100, higher is better)
        """
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Calculate Laplacian variance
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Normalize to 0-100 scale (typical range: 0-1000)
        blur_score = min(100, (laplacian_var / 10))
        
        return float(blur_score)
    
    def detect_contrast(self, image: np.ndarray) -> float:
        """
        Detect contrast using standard deviation of pixel intensities
        
        Returns:
            Contrast score (0-100, higher is better)
        """
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Calculate standard deviation
        std_dev = np.std(gray)
        
        # Normalize to 0-100 scale (typical range: 0-80)
        contrast_score = min(100, (std_dev / 0.8))
        
        return float(contrast_score)
    
    def detect_brightness(self, image: np.ndarray) -> float:
        """
        Detect brightness level
        
        Returns:
            Brightness score (0-100, 50 is optimal)
        """
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Calculate mean brightness
        mean_brightness = np.mean(gray)
        
        # Normalize to 0-100 scale
        brightness_score = (mean_brightness / 255) * 100
        
        # Penalize if too dark or too bright (optimal is around 50)
        if brightness_score < 30 or brightness_score > 70:
            brightness_quality = 100 - abs(50 - brightness_score) * 2
        else:
            brightness_quality = 100
        
        return float(brightness_quality)
    
    def detect_noise(self, image: np.ndarray) -> float:
        """
        Detect noise level using local variance
        
        Returns:
            Noise score (0-100, higher is better/less noise)
        """
        # Convert to grayscale
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            gray = image
        
        # Calculate local variance
        kernel_size = 5
        mean = cv2.blur(gray.astype(np.float32), (kernel_size, kernel_size))
        sqr_mean = cv2.blur((gray.astype(np.float32))**2, (kernel_size, kernel_size))
        variance = sqr_mean - mean**2
        
        # Average variance
        avg_variance = np.mean(variance)
        
        # Normalize (lower variance = less noise = higher score)
        noise_score = max(0, 100 - (avg_variance / 10))
        
        return float(noise_score)
    
    def calculate_clarity_score(self, image: np.ndarray) -> Dict:
        """
        Calculate overall clarity score and individual metrics
        
        Returns:
            Dictionary with clarity score and individual metrics
        """
        blur_score = self.detect_blur(image)
        contrast_score = self.detect_contrast(image)
        brightness_score = self.detect_brightness(image)
        noise_score = self.detect_noise(image)
        
        # Weighted average for overall clarity
        # Blur and contrast are most important for emotion recognition
        clarity_score = (
            blur_score * 0.35 +
            contrast_score * 0.35 +
            brightness_score * 0.15 +
            noise_score * 0.15
        )
        
        # Determine if enhancement is needed
        needs_enhancement = bool(clarity_score < self.clarity_threshold)
        
        return {
            'clarity_score': float(round(clarity_score, 2)),
            'blur_score': float(round(blur_score, 2)),
            'contrast_score': float(round(contrast_score, 2)),
            'brightness_score': float(round(brightness_score, 2)),
            'noise_score': float(round(noise_score, 2)),
            'needs_enhancement': bool(needs_enhancement),
            'quality_level': self._get_quality_level(clarity_score)
        }
    
    def _get_quality_level(self, clarity_score: float) -> str:
        """Get quality level description"""
        if clarity_score >= 90:
            return "Excellent"
        elif clarity_score >= 75:
            return "Good"
        elif clarity_score >= 60:
            return "Fair"
        elif clarity_score >= 40:
            return "Poor"
        else:
            return "Very Poor"


def assess_image_quality(image: np.ndarray, threshold: float = 90.0) -> Dict:
    """
    Main function to assess image quality
    
    Args:
        image: Input image (BGR format from OpenCV)
        threshold: Clarity threshold (0-100)
    
    Returns:
        Dictionary with quality metrics
    """
    detector = ImageQualityDetector(clarity_threshold=threshold)
    return detector.calculate_clarity_score(image)
