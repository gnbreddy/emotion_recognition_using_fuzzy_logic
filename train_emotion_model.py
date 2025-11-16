# Emotion Recognition using InceptionV3 - Local Version with GPU Support
import os
import random
import shutil
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import InceptionV3
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Dense, Dropout, GlobalAveragePooling2D, BatchNormalization
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
from tensorflow.keras import regularizers
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix

print("🚀 Starting Emotion Recognition Training...")

# GPU Configuration
print("\n🔍 Checking GPU availability...")
gpus = tf.config.list_physical_devices('GPU')
if gpus:
    try:
        # Enable memory growth to avoid OOM errors
        for gpu in gpus:
            tf.config.experimental.set_memory_growth(gpu, True)
        print(f"✅ GPU detected: {len(gpus)} device(s)")
        print(f"   GPU Name: {gpus[0].name}")
        print("   Memory growth enabled (prevents OOM errors)")
    except RuntimeError as e:
        print(f"⚠️ GPU configuration error: {e}")
else:
    print("⚠️ No GPU detected. Training will use CPU (slower)")
    print("   To enable GPU, install: pip install tensorflow[and-cuda]")

print(f"\n📊 TensorFlow version: {tf.__version__}")
print(f"🔧 Built with CUDA: {tf.test.is_built_with_cuda()}")

# Dataset paths
source_train = "archive/train"
source_test = "archive/test"
train_dir = "data/train"
test_dir = "data/test"

# Create data directories
os.makedirs(train_dir, exist_ok=True)
os.makedirs(test_dir, exist_ok=True)

print("📁 Organizing dataset...")

# Copy dataset structure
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

# Data augmentation
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=25,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.15,
    zoom_range=0.2,
    brightness_range=[0.8, 1.2],
    horizontal_flip=True,
    fill_mode='nearest'
)
test_datagen = ImageDataGenerator(rescale=1./255)

train_generator = train_datagen.flow_from_directory(
    train_dir, target_size=(299, 299), batch_size=32, class_mode='categorical'
)
validation_generator = test_datagen.flow_from_directory(
    test_dir, target_size=(299, 299), batch_size=32, class_mode='categorical', shuffle=False
)

print(f"✅ Classes: {list(train_generator.class_indices.keys())}")

# Build InceptionV3 model
print("🏗️ Building InceptionV3 model...")
base_model = InceptionV3(weights='imagenet', include_top=False, input_shape=(299, 299, 3))
for layer in base_model.layers:
    layer.trainable = False

x = GlobalAveragePooling2D()(base_model.output)
x = BatchNormalization()(x)
x = Dense(512, activation='relu', kernel_regularizer=regularizers.l2(0.001))(x)
x = Dropout(0.6)(x)
x = Dense(256, activation='relu', kernel_regularizer=regularizers.l2(0.001))(x)
x = BatchNormalization()(x)
x = Dropout(0.5)(x)
output = Dense(train_generator.num_classes, activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=output)

# Compile
optimizer = Adam(learning_rate=1e-4)
model.compile(
    optimizer=optimizer,
    loss=tf.keras.losses.CategoricalCrossentropy(label_smoothing=0.05),
    metrics=['accuracy']
)

callbacks = [
    EarlyStopping(monitor='val_loss', patience=12, restore_best_weights=True),
    ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=5, min_lr=1e-6),
    ModelCheckpoint("best_model.keras", save_best_only=True, monitor='val_accuracy', mode='max')
]

# Training phase 1 (frozen base) - LIMITED TO 20 EPOCHS
print("🎯 Training (20 epochs only)...")
history = model.fit(
    train_generator,
    epochs=20,
    validation_data=validation_generator,
    callbacks=callbacks
)

# Skip fine-tuning for this quick run
fine_tune_history = None

# Save final model
model.save("emotion_model_final.keras")
loss, acc = model.evaluate(validation_generator)
print(f"\n✅ Final Validation Accuracy: {acc*100:.2f}% | Loss: {loss:.4f}")

# Plot training curves
if fine_tune_history:
    epochs_total = range(len(history.history['accuracy']) + len(fine_tune_history.history['accuracy']))
    acc_total = history.history['accuracy'] + fine_tune_history.history['accuracy']
    val_acc_total = history.history['val_accuracy'] + fine_tune_history.history['val_accuracy']
    loss_total = history.history['loss'] + fine_tune_history.history['loss']
    val_loss_total = history.history['val_loss'] + fine_tune_history.history['val_loss']
else:
    epochs_total = range(len(history.history['accuracy']))
    acc_total = history.history['accuracy']
    val_acc_total = history.history['val_accuracy']
    loss_total = history.history['loss']
    val_loss_total = history.history['val_loss']

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(epochs_total, acc_total, label="Training Accuracy")
plt.plot(epochs_total, val_acc_total, label="Validation Accuracy")
plt.title("Accuracy")
plt.xlabel("Epochs")
plt.ylabel("Accuracy")
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(epochs_total, loss_total, label="Training Loss")
plt.plot(epochs_total, val_loss_total, label="Validation Loss")
plt.title("Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("training_curves.png", dpi=300)
plt.show()

# Confusion matrix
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
plt.savefig("confusion_matrix.png", dpi=300)
plt.show()

print("\n📊 Classification Report:")
print(classification_report(y_true, y_pred, target_names=class_labels))

print("\n✅ Training complete! Models and visualizations saved.")
