import cv2
import os


def enhance_image(image_path):
    # Convert to absolute path
    image_path = os.path.abspath(image_path)

    if not os.path.exists(image_path):
        raise ValueError(f"Image file not found: {image_path}")

    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if img is None:
        raise ValueError(f"OpenCV failed to read image: {image_path}")

    img = cv2.resize(img, (224, 224))
    enhanced = cv2.equalizeHist(img)

    new_path = image_path.replace('.', '_enhanced.')
    cv2.imwrite(new_path, enhanced)

    return new_path
