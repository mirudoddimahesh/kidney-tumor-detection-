import cv2
import numpy as np
from tensorflow.keras.applications import DenseNet121, ResNet101

densenet = DenseNet121(weights='imagenet', include_top=False, pooling='avg')
resnet = ResNet101(weights='imagenet', include_top=False, pooling='avg')

def extract_features(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (224, 224))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    f1 = densenet.predict(img)
    f2 = resnet.predict(img)

    return f1[0], f2[0]
