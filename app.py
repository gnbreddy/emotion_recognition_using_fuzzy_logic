"""
Flask Web Application for Emotion Recognition with Fuzzy Logic Enhancement
"""
from flask import Flask, render_template, request, jsonify, send_from_directory
import cv2
import numpy as np
import os
import base64
from werkzeug.utils import secure_filename
import uuid
from datetime import datetime

# Import our modules
from image_quality import assess_image_quality
from fuzzy_enhancer import enhance_image
from emotion_predictor import predict_emotion

app = Flask(__name__, static_folder='static')
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['RESULTS_FOLDER'] = 'results'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

# Create folders if they don't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['RESULTS_FOLDER'], exist_ok=True)
os.makedirs('static/js', exist_ok=True)
os.makedirs('static/css', exist_ok=True)

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def image_to_base64(image):
    """Convert OpenCV image to base64 string"""
    _, buffer = cv2.imencode('.png', image)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    return f"data:image/png;base64,{img_base64}"

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/batch-ui')
def batch_ui():
    """Batch processing UI"""
    return render_template('batch.html')

@app.route('/upload', methods=['POST'])
def upload_image():
    """Handle image upload and processing"""
    try:
        print("\n=== New Upload Request ===")
        
        # Check if file was uploaded
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF, BMP'}), 400
        
        print(f"Processing file: {file.filename}")
        
        # Generate unique filename
        unique_id = str(uuid.uuid4())
        filename = secure_filename(f"{unique_id}_{file.filename}")
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        print(f"File saved to: {filepath}")
        
        # Read image
        print("Reading image...")
        image = cv2.imread(filepath)
        
        if image is None:
            return jsonify({'error': 'Failed to read image'}), 400
        
        print(f"Image shape: {image.shape}")
        
        # Step 1: Assess image quality
        print("Assessing image quality...")
        quality_metrics = assess_image_quality(image, threshold=90.0)
        print(f"Quality score: {quality_metrics['clarity_score']}%")
        
        # Step 2: Enhance if needed
        enhanced_image = None
        enhancement_details = None
        
        if quality_metrics['needs_enhancement']:
            print("Enhancing image...")
            enhanced_image, enhancement_details = enhance_image(image)
            final_image = enhanced_image
            print("Enhancement complete")
        else:
            print("No enhancement needed")
            final_image = image
        
        # Step 3: Predict emotion
        print("Predicting emotion...")
        emotion_result = predict_emotion(final_image)
        print(f"Detected emotion: {emotion_result['emotion']} ({emotion_result['confidence']}%)")
        
        # Convert images to base64 for display
        print("Converting images to base64...")
        original_base64 = image_to_base64(image)
        enhanced_base64 = image_to_base64(enhanced_image) if enhanced_image is not None else None
        
        # Prepare response
        response = {
            'success': True,
            'original_image': original_base64,
            'enhanced_image': enhanced_base64,
            'was_enhanced': quality_metrics['needs_enhancement'],
            'quality_metrics': quality_metrics,
            'enhancement_details': enhancement_details,
            'emotion_result': emotion_result,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Clean up uploaded file
        try:
            os.remove(filepath)
        except:
            pass
        
        print("Request completed successfully!\n")
        return jsonify(response)
    
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'service': 'Emotion Recognition with Fuzzy Enhancement'})

@app.route('/api/docs')
def api_docs():
    """API documentation page"""
    return render_template('api_docs.html')

@app.route('/batch', methods=['POST'])
def batch_process():
    """Handle batch image processing"""
    try:
        files = request.files.getlist('images')
        
        if not files or len(files) == 0:
            return jsonify({'error': 'No images provided'}), 400
        
        if len(files) > 10:
            return jsonify({'error': 'Maximum 10 images allowed per batch'}), 400
        
        results = []
        
        for file in files:
            if not allowed_file(file.filename):
                results.append({
                    'filename': file.filename,
                    'error': 'Invalid file type'
                })
                continue
            
            # Generate unique filename
            unique_id = str(uuid.uuid4())
            filename = secure_filename(f"{unique_id}_{file.filename}")
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            try:
                # Read and process image
                image = cv2.imread(filepath)
                
                if image is None:
                    results.append({
                        'filename': file.filename,
                        'error': 'Failed to read image'
                    })
                    continue
                
                # Assess quality
                quality_metrics = assess_image_quality(image, threshold=90.0)
                
                # Enhance if needed
                if quality_metrics['needs_enhancement']:
                    enhanced_image, enhancement_details = enhance_image(image)
                    final_image = enhanced_image
                else:
                    final_image = image
                    enhancement_details = None
                
                # Predict emotion
                emotion_result = predict_emotion(final_image)
                
                results.append({
                    'filename': file.filename,
                    'success': True,
                    'emotion': emotion_result['emotion'],
                    'confidence': emotion_result['confidence'],
                    'was_enhanced': quality_metrics['needs_enhancement'],
                    'quality_score': quality_metrics['clarity_score']
                })
                
            except Exception as e:
                results.append({
                    'filename': file.filename,
                    'error': str(e)
                })
            finally:
                # Clean up
                try:
                    os.remove(filepath)
                except:
                    pass
        
        return jsonify({
            'success': True,
            'total_processed': len(results),
            'results': results
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<result_id>')
def download_result(result_id):
    """Download processed result"""
    try:
        return send_from_directory(app.config['RESULTS_FOLDER'], result_id, as_attachment=True)
    except Exception as e:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    print("🚀 Starting Emotion Recognition Flask App...")
    print("📊 Features:")
    print("   - Automatic image quality detection")
    print("   - Fuzzy logic enhancement (if needed)")
    print("   - Emotion recognition")
    print("   - Before/after comparison")
    print("\n🌐 Server starting at http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
