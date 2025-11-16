# Fast Emotion Recognition Training - Optimized for CPU
import os
import shutil
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns

print("🚀 Fast Emotion Recognition Training (CPU Optimized)")

# GPU check
gpus = tf.config.list_physical_devices('GPU')
if gpus:
    print(f"✅ GPU detected: {len(gpus)} device(s)")
else:
    print("⚠️ Running on CPU - optimized for speed")

# Dataset paths
source_train = "archive/train"
source_test = "archive/test"
train_dir = "data/train"
test_dir = "data/test"

# Create directories
os.makedirs(train_dir, exist_ok=True)
os.makedirs(test_dir, exist_ok=True)

print("📁 Organizing dataset...")
for split, src, dst in [("train", source_train, train_dir), ("test", source_test, test_dir)]:
    for emotion in os.listdir(src):
        src_path = os.path.join(src, emotion)
        dst_path = os.path.join(dst, emotion)
        
        if os.path.isdir(src_path):
            os.makedirs(dst_path, exist_ok=True)
            images = [f for f in os.listdir(src_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            
            for img in images:
                src_file = os.path.join(src_path, img)
                dst_file = os.path.join(dst_path, img)
                if not os.path.exists(dst_file):
                    shutil.copy2(src_file, dst_file)
            
            print(f"  {emotion} ({split}): {len(images)} images")

print("✅ Dataset ready!")

# OPTIMIZED SETTINGS FOR SPEED
IMG_SIZE = 48  # Much smaller = much faster
BATCH_SIZE = 64  # Larger batches = fewer iterations

# Data generators with minimal augmentation
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=10,
    horizontal_flip=True
)
test_datagen = ImageDataGenerator(rescale=1./255)

train_generator = train_datagen.flow_from_directory(
    train_dir,
    target_size=(IMG_SIZE, IMG_SIZE),
    color_mode='grayscale',
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=True
)

validation_generator = test_datagen.flow_from_directory(
    test_dir,
    target_size=(IMG_SIZE, IMG_SIZE),
    color_mode='grayscale',
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False
)

num_classes = len(train_generator.class_indices)
print(f"✅ Classes: {list(train_generator.class_indices.keys())}")

# LIGHTWEIGHT CNN MODEL (much faster than InceptionV3)
print("🏗️ Building lightweight CNN model...")
model = Sequential([
    # Block 1
    Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_SIZE, IMG_SIZE, 1)),
    BatchNormalization(),
    MaxPooling2D(2, 2),
    Dropout(0.25),
    
    # Block 2
    Conv2D(64, (3, 3), activation='relu'),
    BatchNormalization(),
    MaxPooling2D(2, 2),
    Dropout(0.25),
    
    # Block 3
    Conv2D(128, (3, 3), activation='relu'),
    BatchNormalization(),
    MaxPooling2D(2, 2),
    Dropout(0.25),
    
    # Dense layers
    Flatten(),
    Dense(128, activation='relu'),
    BatchNormalization(),
    Dropout(0.5),
    Dense(num_classes, activation='softmax')
])

model.compile(
    optimizer=Adam(learning_rate=0.001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

model.summary()

# Callbacks
callbacks = [
    EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True, verbose=1),
    ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, min_lr=1e-6, verbose=1),
    ModelCheckpoint("best_model_fast.keras", save_best_only=True, monitor='val_accuracy', mode='max', verbose=1)
]

# Training
print("🎯 Starting training (20 epochs)...")
print(f"   Steps per epoch: {train_generator.n // BATCH_SIZE}")
print(f"   Estimated time per epoch: ~2-3 minutes")
print(f"   Total estimated time: ~40-60 minutes\n")

history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.n // BATCH_SIZE,
    epochs=20,
    validation_data=validation_generator,
    validation_steps=validation_generator.n // BATCH_SIZE,
    callbacks=callbacks,
    verbose=1
)

# Save final model
model.save("emotion_model_fast_final.keras")
loss, acc = model.evaluate(validation_generator)
print(f"\n✅ Final Validation Accuracy: {acc*100:.2f}% | Loss: {loss:.4f}")

# Plot training curves
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label="Training Accuracy")
plt.plot(history.history['val_accuracy'], label="Validation Accuracy")
plt.title("Accuracy")
plt.xlabel("Epochs")
plt.ylabel("Accuracy")
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label="Training Loss")
plt.plot(history.history['val_loss'], label="Validation Loss")
plt.title("Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("training_curves_fast.png", dpi=150)
print("📊 Saved: training_curves_fast.png")

# Confusion matrix
print("\n📊 Generating confusion matrix...")
pred_probs = model.predict(validation_generator)
y_pred = np.argmax(pred_probs, axis=1)
y_true = validation_generator.classes
class_labels = list(validation_generator.class_indices.keys())

cm = confusion_matrix(y_true, y_pred)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=class_labels, yticklabels=class_labels)
plt.xlabel("Predicted")
plt.ylabel("True")
plt.title("Confusion Matrix")
plt.tight_layout()
plt.savefig("confusion_matrix_fast.png", dpi=150)
print("📊 Saved: confusion_matrix_fast.png")

print("\n📊 Classification Report:")
print(classification_report(y_true, y_pred, target_names=class_labels))

print("\n✅ Training complete!")
print(f"   Best model: best_model_fast.keras")
print(f"   Final model: emotion_model_fast_final.keras")
