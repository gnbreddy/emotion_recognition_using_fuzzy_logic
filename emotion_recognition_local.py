# Emotion Recognition using InceptionV3
# Optimized for local execution

import os
import zipfile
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
import cv2

# ======================================================
# CONFIGURATION
# ======================================================
TRAIN_DIR = "archive/train"
TEST_DIR = "archive/test"
IMG_SIZE = (299, 299)
BATCH_SIZE = 32
INITIAL_EPOCHS = 40
FINE_TUNE_EPOCHS = 60

print("🚀 Starting Emotion Recognition Training...")
print(f"📦 Using dataset from: archive/")

# ======================================================
# 1️⃣ VERIFY DATASET
# ======================================================
if not os.path.exists(TRAIN_DIR) or not os.path.exists(TEST_DIR):
    print(f"❌ Error: Dataset folders not found!")
    print(f"Expected: {TRAIN_DIR} and {TEST_DIR}")
    exit(1)

# Count images per class
print("\n📊 Dataset Summary:")
train_classes = [d for d in os.listdir(TRAIN_DIR) if os.path.isdir(os.path.join(TRAIN_DIR, d))]
for cls in train_classes:
    train_count = len([f for f in os.listdir(os.path.join(TRAIN_DIR, cls)) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    test_count = len([f for f in os.listdir(os.path.join(TEST_DIR, cls)) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
    print(f"  {cls}: {train_count} train, {test_count} test")

print(f"\n✅ Found {len(train_classes)} emotion classes")

# ======================================================
# 2️⃣ DATA AUGMENTATION
# ======================================================
print("\n🔄 Setting up data generators...")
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
    TRAIN_DIR, target_size=IMG_SIZE, batch_size=BATCH_SIZE, class_mode='categorical'
)
validation_generator = test_datagen.flow_from_directory(
    TEST_DIR, target_size=IMG_SIZE, batch_size=BATCH_SIZE, class_mode='categorical', shuffle=False
)

print(f"✅ Classes: {list(train_generator.class_indices.keys())}")

# ======================================================
# 3️⃣ BUILD INCEPTIONV3 MODEL
# ======================================================
print("\n🏗️ Building InceptionV3 model...")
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

# ======================================================
# 4️⃣ COMPILE MODEL
# ======================================================
optimizer = Adam(learning_rate=1e-4)
model.compile(
    optimizer=optimizer,
    loss=tf.keras.losses.CategoricalCrossentropy(label_smoothing=0.05),
    metrics=['accuracy']
)

callbacks = [
    EarlyStopping(monitor='val_loss', patience=12, restore_best_weights=True),
    ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=5, min_lr=1e-6),
    ModelCheckpoint("best_inceptionv3_model.keras", save_best_only=True, monitor='val_accuracy', mode='max')
]

print(f"✅ Model compiled with {model.count_params():,} parameters")

# ======================================================
# 5️⃣ TRAINING (FROZEN BASE)
# ======================================================
print(f"\n🎯 Phase 1: Training with frozen base ({INITIAL_EPOCHS} epochs)...")
history = model.fit(
    train_generator,
    epochs=INITIAL_EPOCHS,
    validation_data=validation_generator,
    callbacks=callbacks
)

# ======================================================
# 6️⃣ FINE-TUNE TOP LAYERS
# ======================================================
print("\n🔧 Phase 2: Fine-tuning top 100 layers...")
for layer in base_model.layers[-100:]:
    layer.trainable = True

optimizer = Adam(learning_rate=1e-5)
model.compile(
    optimizer=optimizer,
    loss=tf.keras.losses.CategoricalCrossentropy(label_smoothing=0.05),
    metrics=['accuracy']
)

fine_tune_history = model.fit(
    train_generator,
    epochs=FINE_TUNE_EPOCHS,
    validation_data=validation_generator,
    callbacks=callbacks
)

# ======================================================
# 7️⃣ SAVE AND EVALUATE
# ======================================================
model.save("InceptionV3_emotion_final.keras")
loss, acc = model.evaluate(validation_generator)
print(f"\n✅ Final Validation Accuracy: {acc*100:.2f}% | Loss: {loss:.4f}")

# ======================================================
# 8️⃣ VISUALIZATIONS
# ======================================================
print("\n📊 Generating visualizations...")
epochs_range = range(len(history.history['accuracy']) + len(fine_tune_history.history['accuracy']))
acc_total = history.history['accuracy'] + fine_tune_history.history['accuracy']
val_acc_total = history.history['val_accuracy'] + fine_tune_history.history['val_accuracy']
loss_total = history.history['loss'] + fine_tune_history.history['loss']
val_loss_total = history.history['val_loss'] + fine_tune_history.history['val_loss']

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(epochs_range, acc_total, label="Training Accuracy")
plt.plot(epochs_range, val_acc_total, label="Validation Accuracy")
plt.title("Accuracy vs Validation Accuracy")
plt.xlabel("Epochs")
plt.ylabel("Accuracy")
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(epochs_range, loss_total, label="Training Loss")
plt.plot(epochs_range, val_loss_total, label="Validation Loss")
plt.title("Loss vs Validation Loss")
plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig("training_curves.png", dpi=300)
print("✅ Saved: training_curves.png")
plt.show()

# ======================================================
# 9️⃣ CONFUSION MATRIX
# ======================================================
print("\n📈 Generating confusion matrix...")
pred_probs = model.predict(validation_generator)
y_pred = np.argmax(pred_probs, axis=1)
y_true = validation_generator.classes
class_labels = list(validation_generator.class_indices.keys())

cm = confusion_matrix(y_true, y_pred)
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt="d", cmap="YlGnBu", xticklabels=class_labels, yticklabels=class_labels)
plt.xlabel("Predicted")
plt.ylabel("True")
plt.title("Confusion Matrix - Emotion Recognition")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=300)
print("✅ Saved: confusion_matrix.png")
plt.show()

print("\n📋 Classification Report:")
print(classification_report(y_true, y_pred, target_names=class_labels))

print("\n🎉 Training complete! All files saved.")
print("📁 Output files:")
print("  - best_inceptionv3_model.keras")
print("  - InceptionV3_emotion_final.keras")
print("  - training_curves.png")
print("  - confusion_matrix.png")
