"""
Simple script to predict emotion from a single image
Usage: python predict_emotion.py path/to/image.jpg
"""
import sys
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import matplotlib.pyplot as plt

def predict_emotion(image_path):
    """Predict emotion from an image file"""
    
    # Load model
    print("Loading model...")
    model = load_model("best_model_fast.keras")
    
    # Emotion labels
    emotions = ['angry', 'disgust', 'fear', 'happy', 'neutral', 'sad', 'surprise']
    
    # Load and preprocess image
    print(f"Processing image: {image_path}")
    img = image.load_img(image_path, target_size=(48, 48), color_mode='grayscale')
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    # Predict
    predictions = model.predict(img_array, verbose=0)
    predicted_idx = np.argmax(predictions[0])
    predicted_emotion = emotions[predicted_idx]
    confidence = predictions[0][predicted_idx] * 100
    
    # Display results
    print("\n" + "="*50)
    print(f"🎭 PREDICTED EMOTION: {predicted_emotion.upper()}")
    print(f"📊 Confidence: {confidence:.1f}%")
    print("="*50)
    
    # Show all probabilities
    print("\nAll emotion probabilities:")
    for emotion, prob in zip(emotions, predictions[0]):
        bar = "█" * int(prob * 50)
        print(f"  {emotion:10s} {prob*100:5.1f}% {bar}")
    
    # Visualize
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Show image
    ax1.imshow(img, cmap='gray')
    ax1.axis('off')
    ax1.set_title(f'Input Image\nPredicted: {predicted_emotion} ({confidence:.1f}%)', 
                  fontsize=12, fontweight='bold')
    
    # Show probabilities
    colors = ['red' if i == predicted_idx else 'skyblue' for i in range(len(emotions))]
    ax2.barh(emotions, predictions[0] * 100, color=colors)
    ax2.set_xlabel('Confidence (%)', fontsize=10)
    ax2.set_title('Emotion Probabilities', fontsize=12, fontweight='bold')
    ax2.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    output_file = 'prediction_result.png'
    plt.savefig(output_file, dpi=150, bbox_inches='tight')
    print(f"\n💾 Visualization saved: {output_file}")
    plt.show()
    
    return predicted_emotion, confidence

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python predict_emotion.py <image_path>")
        print("\nExample:")
        print("  python predict_emotion.py archive/test/happy/image.jpg")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    try:
        predict_emotion(image_path)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
