"""
Configuration file for Emotion Recognition Application
"""
import os

class Config:
    """Base configuration"""
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    
    # Upload settings
    UPLOAD_FOLDER = 'uploads'
    RESULTS_FOLDER = 'results'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}
    
    # Model settings
    MODEL_PATH = 'best_model_fast.keras'
    IMAGE_SIZE = (48, 48)
    
    # Quality assessment settings
    QUALITY_THRESHOLD = 90.0  # Clarity score threshold for enhancement
    BLUR_THRESHOLD = 100.0    # Laplacian variance threshold
    
    # Batch processing settings
    MAX_BATCH_SIZE = 10
    
    # Emotion classes
    EMOTION_CLASSES = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
    
    # Enhancement settings
    ENHANCEMENT_ENABLED = True
    CONTRAST_ENHANCEMENT = True
    NOISE_REDUCTION = True
    EDGE_CORRECTION = True
    
    @staticmethod
    def init_app(app):
        """Initialize application with config"""
        # Create necessary directories
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
        os.makedirs(Config.RESULTS_FOLDER, exist_ok=True)
        os.makedirs('static/js', exist_ok=True)
        os.makedirs('static/css', exist_ok=True)

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    # In production, use environment variables
    SECRET_KEY = os.environ.get('SECRET_KEY')

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    MAX_BATCH_SIZE = 5

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
