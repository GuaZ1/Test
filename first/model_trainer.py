import os
import json
import shutil
import numpy as np
from sklearn.model_selection import train_test_split
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
from config import DATASET_DIR, MODELS_DIR, MATURITY_CLASSES, GRADE_CLASSES, IMG_SIZE, BATCH_SIZE, EPOCHS


def create_dataset_from_annotations(annotation_file, output_dir):
    with open(annotation_file, 'r', encoding='utf-8') as f:
        annotations = json.load(f)
    
    maturity_dir = os.path.join(output_dir, 'maturity')
    grade_dir = os.path.join(output_dir, 'grade')
    
    for class_name in MATURITY_CLASSES:
        os.makedirs(os.path.join(maturity_dir, class_name), exist_ok=True)
    
    for class_name in GRADE_CLASSES:
        os.makedirs(os.path.join(grade_dir, class_name), exist_ok=True)
    
    for img_path, annotation in annotations.items():
        if not os.path.exists(img_path):
            print(f"图像不存在: {img_path}")
            continue
        
        maturity = annotation.get('maturity')
        grade = annotation.get('grade')
        
        filename = os.path.basename(img_path)
        
        if maturity and maturity in MATURITY_CLASSES:
            dst_path = os.path.join(maturity_dir, maturity, filename)
            if not os.path.exists(dst_path):
                shutil.copy(img_path, dst_path)
        
        if grade and grade in GRADE_CLASSES:
            dst_path = os.path.join(grade_dir, grade, filename)
            if not os.path.exists(dst_path):
                shutil.copy(img_path, dst_path)
    
    print("数据集创建完成")
    return maturity_dir, grade_dir


def create_model(num_classes, input_shape=(*IMG_SIZE, 3)):
    base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=input_shape)
    
    base_model.trainable = False
    
    model = Sequential([
        base_model,
        GlobalAveragePooling2D(),
        Dropout(0.2),
        Dense(128, activation='relu'),
        Dropout(0.2),
        Dense(num_classes, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model


def train_model(model, train_dir, model_save_path, epochs=EPOCHS):
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest',
        validation_split=0.2
    )
    
    train_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training'
    )
    
    val_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation'
    )
    
    checkpoint = ModelCheckpoint(
        model_save_path,
        monitor='val_accuracy',
        save_best_only=True,
        mode='max',
        verbose=1
    )
    
    early_stop = EarlyStopping(
        monitor='val_accuracy',
        patience=5,
        mode='max',
        verbose=1
    )
    
    history = model.fit(
        train_generator,
        epochs=epochs,
        validation_data=val_generator,
        callbacks=[checkpoint, early_stop]
    )
    
    return history


def fine_tune_model(model, train_dir, model_save_path, epochs=10):
    for layer in model.layers[0].layers[-20:]:
        layer.trainable = True
    
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest',
        validation_split=0.2
    )
    
    train_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training'
    )
    
    val_generator = train_datagen.flow_from_directory(
        train_dir,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation'
    )
    
    checkpoint = ModelCheckpoint(
        model_save_path,
        monitor='val_accuracy',
        save_best_only=True,
        mode='max',
        verbose=1
    )
    
    history = model.fit(
        train_generator,
        epochs=epochs,
        validation_data=val_generator,
        callbacks=[checkpoint]
    )
    
    return history


class AppleClassifier:
    def __init__(self, maturity_model_path=None, grade_model_path=None):
        self.maturity_model = None
        self.grade_model = None
        
        if maturity_model_path and os.path.exists(maturity_model_path):
            self.maturity_model = load_model(maturity_model_path)
        
        if grade_model_path and os.path.exists(grade_model_path):
            self.grade_model = load_model(grade_model_path)
    
    def predict_maturity(self, image):
        if self.maturity_model is None:
            return None, 0.0
        
        img = np.expand_dims(image, axis=0)
        predictions = self.maturity_model.predict(img, verbose=0)
        class_idx = np.argmax(predictions[0])
        confidence = predictions[0][class_idx]
        
        return MATURITY_CLASSES[class_idx], confidence
    
    def predict_grade(self, image):
        if self.grade_model is None:
            return None, 0.0
        
        img = np.expand_dims(image, axis=0)
        predictions = self.grade_model.predict(img, verbose=0)
        class_idx = np.argmax(predictions[0])
        confidence = predictions[0][class_idx]
        
        return GRADE_CLASSES[class_idx], confidence


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='苹果成熟度与分级模型训练')
    parser.add_argument('--annotation', type=str, help='标注文件路径')
    parser.add_argument('--mode', type=str, choices=['maturity', 'grade', 'both'], default='both', help='训练模式')
    parser.add_argument('--epochs', type=int, default=EPOCHS, help='训练轮数')
    
    args = parser.parse_args()
    
    if args.annotation:
        output_dir = os.path.join(DATASET_DIR, 'processed')
        maturity_dir, grade_dir = create_dataset_from_annotations(args.annotation, output_dir)
        
        if args.mode in ['maturity', 'both']:
            print("训练成熟度模型...")
            maturity_model = create_model(len(MATURITY_CLASSES))
            maturity_save_path = os.path.join(MODELS_DIR, 'maturity_model.h5')
            train_model(maturity_model, maturity_dir, maturity_save_path, args.epochs)
        
        if args.mode in ['grade', 'both']:
            print("训练分级模型...")
            grade_model = create_model(len(GRADE_CLASSES))
            grade_save_path = os.path.join(MODELS_DIR, 'grade_model.h5')
            train_model(grade_model, grade_dir, grade_save_path, args.epochs)
    else:
        print("请提供标注文件路径: --annotation <path>")


if __name__ == "__main__":
    main()
