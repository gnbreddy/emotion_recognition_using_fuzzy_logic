"""Quick GPU check for TensorFlow"""
import tensorflow as tf

print("=" * 50)
print("GPU AVAILABILITY CHECK")
print("=" * 50)

print(f"\nTensorFlow version: {tf.__version__}")
print(f"Built with CUDA: {tf.test.is_built_with_cuda()}")

# List all physical devices
print("\n📱 Physical Devices:")
for device in tf.config.list_physical_devices():
    print(f"  - {device.device_type}: {device.name}")

# Check GPU specifically
gpus = tf.config.list_physical_devices('GPU')
if gpus:
    print(f"\n✅ GPU DETECTED: {len(gpus)} device(s)")
    for i, gpu in enumerate(gpus):
        print(f"   GPU {i}: {gpu.name}")
    
    # Test GPU computation
    print("\n🧪 Testing GPU computation...")
    with tf.device('/GPU:0'):
        a = tf.constant([[1.0, 2.0], [3.0, 4.0]])
        b = tf.constant([[1.0, 1.0], [0.0, 1.0]])
        c = tf.matmul(a, b)
    print(f"   Result: {c.numpy()}")
    print("   ✅ GPU computation successful!")
else:
    print("\n❌ NO GPU DETECTED")
    print("\n💡 To enable GPU support:")
    print("   1. Install CUDA Toolkit 11.8 from NVIDIA")
    print("   2. Install cuDNN 8.6")
    print("   3. Run: pip install tensorflow[and-cuda]")
    print("   4. Restart your terminal/IDE")

print("\n" + "=" * 50)
