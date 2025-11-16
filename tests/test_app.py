"""
Unit tests for the Flask application
"""
import unittest
import os
import sys
import io
from PIL import Image

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

class EmotionRecognitionTestCase(unittest.TestCase):
    """Test cases for emotion recognition application"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def tearDown(self):
        """Clean up after tests"""
        pass
    
    def create_test_image(self, size=(100, 100), color='RGB'):
        """Create a test image"""
        img = Image.new(color, size, color=(128, 128, 128))
        img_io = io.BytesIO()
        img.save(img_io, 'PNG')
        img_io.seek(0)
        return img_io
    
    def test_home_page(self):
        """Test home page loads"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Emotion Recognition', response.data)
    
    def test_batch_ui_page(self):
        """Test batch UI page loads"""
        response = self.client.get('/batch-ui')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Batch Processing', response.data)
    
    def test_api_docs_page(self):
        """Test API docs page loads"""
        response = self.client.get('/api/docs')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'API Documentation', response.data)
    
    def test_health_endpoint(self):
        """Test health check endpoint"""
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['status'], 'healthy')
    
    def test_upload_no_file(self):
        """Test upload without file"""
        response = self.client.post('/upload')
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn('error', data)
    
    def test_upload_invalid_file_type(self):
        """Test upload with invalid file type"""
        data = {
            'image': (io.BytesIO(b'test data'), 'test.txt')
        }
        response = self.client.post('/upload', data=data, content_type='multipart/form-data')
        self.assertEqual(response.status_code, 400)
    
    def test_batch_no_files(self):
        """Test batch upload without files"""
        response = self.client.post('/batch')
        self.assertEqual(response.status_code, 400)
        data = response.get_json()
        self.assertIn('error', data)
    
    def test_batch_too_many_files(self):
        """Test batch upload with too many files"""
        files = []
        for i in range(15):  # More than max allowed
            img_io = self.create_test_image()
            files.append(('images', (img_io, f'test{i}.png')))
        
        response = self.client.post('/batch', data=dict(files), content_type='multipart/form-data')
        self.assertEqual(response.status_code, 400)

class ImageQualityTestCase(unittest.TestCase):
    """Test cases for image quality assessment"""
    
    def setUp(self):
        """Set up test environment"""
        sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
        from image_quality import assess_image_quality
        self.assess_image_quality = assess_image_quality
    
    def create_test_array(self, size=(100, 100)):
        """Create a test numpy array"""
        import numpy as np
        return np.random.randint(0, 255, (*size, 3), dtype=np.uint8)
    
    def test_quality_assessment(self):
        """Test quality assessment function"""
        import numpy as np
        test_image = self.create_test_array()
        result = self.assess_image_quality(test_image)
        
        self.assertIn('clarity_score', result)
        self.assertIn('quality_level', result)
        self.assertIn('needs_enhancement', result)
        self.assertIsInstance(result['clarity_score'], (int, float))

class FuzzyEnhancerTestCase(unittest.TestCase):
    """Test cases for fuzzy logic enhancement"""
    
    def setUp(self):
        """Set up test environment"""
        sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
        from fuzzy_enhancer import enhance_image
        self.enhance_image = enhance_image
    
    def create_test_array(self, size=(100, 100)):
        """Create a test numpy array"""
        import numpy as np
        return np.random.randint(0, 255, (*size, 3), dtype=np.uint8)
    
    def test_enhancement(self):
        """Test image enhancement"""
        import numpy as np
        test_image = self.create_test_array()
        enhanced, details = self.enhance_image(test_image)
        
        self.assertIsNotNone(enhanced)
        self.assertEqual(enhanced.shape, test_image.shape)
        self.assertIn('filters_applied', details)

if __name__ == '__main__':
    unittest.main()
