"""
Image processing and computer vision module
"""

import cv2
import numpy as np
from PIL import Image
import io
from typing import Tuple, List


class ImageProcessor:
    
    @staticmethod
    def load_image(file_path: str) -> np.ndarray:
        """Load image from file"""
        return cv2.imread(file_path)

    @staticmethod
    def save_image(image: np.ndarray, file_path: str) -> bool:
        """Save image to file"""
        try:
            cv2.imwrite(file_path, image)
            return True
        except Exception as e:
            print(f"Error saving image: {e}")
            return False

    @staticmethod
    def detect_faces(image: np.ndarray) -> Tuple[np.ndarray, List[dict]]:
        """Detect faces in image"""
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        result_image = image.copy()
        face_list = []

        for (x, y, w, h) in faces:
            cv2.rectangle(result_image, (x, y), (x+w, y+h), (0, 255, 0), 2)
            face_list.append({
                'x': int(x),
                'y': int(y),
                'width': int(w),
                'height': int(h)
            })

        return result_image, face_list

    @staticmethod
    def detect_edges(image: np.ndarray) -> np.ndarray:
        """Detect edges using Canny edge detection"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        return edges

    @staticmethod
    def apply_filter(image: np.ndarray, filter_type: str) -> np.ndarray:
        """Apply various filters to image"""
        if filter_type == 'blur':
            return cv2.blur(image, (5, 5))
        elif filter_type == 'gaussian':
            return cv2.GaussianBlur(image, (5, 5), 0)
        elif filter_type == 'median':
            return cv2.medianBlur(image, 5)
        elif filter_type == 'grayscale':
            return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        else:
            return image

    @staticmethod
    def resize_image(image: np.ndarray, width: int, height: int) -> np.ndarray:
        """Resize image to specified dimensions"""
        return cv2.resize(image, (width, height))
