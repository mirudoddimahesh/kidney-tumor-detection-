import os
import cv2
import numpy as np
from tensorflow.keras.applications import DenseNet121, ResNet101

densenet = DenseNet121(weights='imagenet', include_top=False, pooling='avg')
resnet = ResNet101(weights='imagenet', include_top=False, pooling='avg')

X = []
y = []

base_path = "dataset/train"

for label, folder in enumerate(['normal', 'tumor']):
    folder_path = os.path.join(base_path, folder)
    for img_name in os.listdir(folder_path):
        img_path = os.path.join(folder_path, img_name)
        img = cv2.imread(img_path)
        img = cv2.resize(img, (224,224))
        img = img / 255.0
        img = np.expand_dims(img, axis=0)

        f1 = densenet.predict(img)
        f2 = resnet.predict(img)

        fused = np.concatenate((f1[0], f2[0]))
        X.append(fused)
        y.append(label)

X = np.array(X)
y = np.array(y)

np.save("X.npy", X)
np.save("y.npy", y)
