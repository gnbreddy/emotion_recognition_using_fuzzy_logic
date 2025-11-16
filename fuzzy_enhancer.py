"""
Fuzzy Logic Image Enhancement Module
Converted from JavaScript to Python with OpenCV
"""
import cv2
import numpy as np
from typing import Tuple, Dict

class FuzzyImageEnhancer:
    """Fuzzy logic-based image enhancement using multiple techniques"""
    
    def __init__(self):
        self.enhancement_applied = []
    
    def triangular_membership(self, x: float, a: float, m: float, b: float) -> float:
        """Triangular membership function"""
        if x <= a or x >= b:
            return 0.0
        elif a < x <= m:
            return (x - a) / (m - a)
        else:  # m < x < b
            return (b - x) / (b - m)
    
    def trapezoidal_membership(self, x: float, a: float, m1: float, m2: float, b: float) -> float:
        """Trapezoidal membership function"""
        if x <= a or x >= b:
            return 0.0
        elif a < x < m1:
            return (x - a) / (m1 - a)
        elif m1 <= x <= m2:
            return 1.0
        else:  # m2 < x < b
            return (b - x) / (b - m2)
    
    def fuzzy_contrast_enhancement(self, image: np.ndarray) -> np.ndarray:
        """
        Enhanced contrast with CLAHE for better clarity and shine
        """
        if len(image.shape) == 3:
            # Convert to LAB color space for better enhancement
            lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
            l, a, b = cv2.split(lab)
            
            # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
            clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
            l_enhanced = clahe.apply(l)
            
            # Merge back and convert to BGR
            lab_enhanced = cv2.merge([l_enhanced, a, b])
            result = cv2.cvtColor(lab_enhanced, cv2.COLOR_LAB2BGR)
        else:
            # For grayscale, apply CLAHE directly
            clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8))
            result = clahe.apply(image)
        
        self.enhancement_applied.append("Contrast Enhancement")
        return result
    
    def fuzzy_noise_reduction(self, image: np.ndarray) -> np.ndarray:
        """
        Gentle noise reduction that preserves details
        """
        # Use bilateral filter for edge-preserving smoothing
        result = cv2.bilateralFilter(image, d=5, sigmaColor=50, sigmaSpace=50)
        
        self.enhancement_applied.append("Noise Reduction")
        return result
    
    def fuzzy_edge_correction(self, image: np.ndarray) -> np.ndarray:
        """
        Gentle sharpening for better clarity without artifacts
        """
        # Create unsharp mask for subtle sharpening
        gaussian = cv2.GaussianBlur(image, (0, 0), 2.0)
        result = cv2.addWeighted(image, 1.4, gaussian, -0.4, 0)
        
        self.enhancement_applied.append("Sharpening")
        return result
    
    def add_brightness_shine(self, image: np.ndarray) -> np.ndarray:
        """
        Add subtle brightness and shine to make image more vibrant
        """
        if len(image.shape) == 3:
            # Convert to HSV for better brightness control
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV).astype(np.float32)
            
            # Increase value (brightness) by 10%
            hsv[:, :, 2] = np.clip(hsv[:, :, 2] * 1.1, 0, 255)
            
            # Increase saturation slightly for more vibrant colors
            hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.15, 0, 255)
            
            hsv = hsv.astype(np.uint8)
            result = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        else:
            # For grayscale, just increase brightness
            result = np.clip(image.astype(np.float32) * 1.1, 0, 255).astype(np.uint8)
        
        self.enhancement_applied.append("Brightness & Shine")
        return result
    
    def auto_enhance(self, image: np.ndarray) -> Tuple[np.ndarray, Dict]:
        """
        Automatic enhancement applying optimized filters for better image quality
        Returns enhanced image and enhancement details
        """
        self.enhancement_applied = []
        
        # Step 1: Gentle noise reduction (preserves details)
        denoised = self.fuzzy_noise_reduction(image)
        
        # Step 2: Add brightness and shine
        brightened = self.add_brightness_shine(denoised)
        
        # Step 3: Enhance contrast with CLAHE
        contrasted = self.fuzzy_contrast_enhancement(brightened)
        
        # Step 4: Gentle sharpening
        final = self.fuzzy_edge_correction(contrasted)
        
        details = {
            'filters_applied': self.enhancement_applied.copy(),
            'enhancement_count': int(len(self.enhancement_applied))
        }
        
        return final, details


def enhance_image(image: np.ndarray) -> Tuple[np.ndarray, Dict]:
    """
    Main function to enhance an image using fuzzy logic
    
    Args:
        image: Input image (BGR format from OpenCV)
    
    Returns:
        Tuple of (enhanced_image, enhancement_details)
    """
    enhancer = FuzzyImageEnhancer()
    enhanced, details = enhancer.auto_enhance(image)
    return enhanced, details
