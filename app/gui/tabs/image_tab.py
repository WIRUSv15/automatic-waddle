"""
Image processing tab
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QComboBox, QFileDialog, QSpinBox, QScrollArea)
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt
from app.ai.image_processor import ImageProcessor
import cv2
import numpy as np


class ImageTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.processor = ImageProcessor()
        self.current_image = None
        self.init_ui()

    def init_ui(self):
        """Initialize image processing tab"""
        layout = QVBoxLayout()
        
        # File selection
        file_layout = QHBoxLayout()
        file_layout.addWidget(QLabel("Image:"))
        load_btn = QPushButton("Load Image")
        load_btn.clicked.connect(self.load_image)
        file_layout.addWidget(load_btn)
        file_layout.addStretch()
        layout.addLayout(file_layout)
        
        # Image display
        self.image_label = QLabel("No image loaded")
        self.image_label.setMinimumSize(400, 300)
        self.image_label.setStyleSheet("border: 1px solid #3d3d3d;")
        layout.addWidget(self.image_label)
        
        # Processing options
        options_layout = QHBoxLayout()
        options_layout.addWidget(QLabel("Filter:"))
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["blur", "gaussian", "median", "grayscale", "edges", "face-detect"])
        options_layout.addWidget(self.filter_combo)
        
        apply_btn = QPushButton("Apply Filter")
        apply_btn.clicked.connect(self.apply_filter)
        options_layout.addWidget(apply_btn)
        options_layout.addStretch()
        layout.addLayout(options_layout)
        
        # Save button
        save_btn = QPushButton("Save Image")
        save_btn.clicked.connect(self.save_image)
        layout.addWidget(save_btn)
        
        self.setLayout(layout)

    def load_image(self):
        """Load image from file"""
        file_path, _ = QFileDialog.getOpenFileName(self, "Load Image", "", "Images (*.jpg *.png *.bmp)")
        if file_path:
            self.current_image = self.processor.load_image(file_path)
            self.display_image(self.current_image)

    def apply_filter(self):
        """Apply selected filter"""
        if self.current_image is None:
            return
        
        filter_type = self.filter_combo.currentText()
        
        if filter_type == "edges":
            result = self.processor.detect_edges(self.current_image)
        elif filter_type == "face-detect":
            result, _ = self.processor.detect_faces(self.current_image)
        else:
            result = self.processor.apply_filter(self.current_image, filter_type)
        
        self.current_image = result
        self.display_image(result)

    def display_image(self, image):
        """Display image in label"""
        if len(image.shape) == 2:
            h, w = image.shape
            bytes_per_line = w
            q_image = QImage(image.data, w, h, bytes_per_line, QImage.Format.Format_Grayscale8)
        else:
            h, w, ch = image.shape
            bytes_per_line = ch * w
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            q_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        
        pixmap = QPixmap.fromImage(q_image)
        scaled_pixmap = pixmap.scaledToWidth(400, Qt.TransformationMode.SmoothTransformation)
        self.image_label.setPixmap(scaled_pixmap)

    def save_image(self):
        """Save processed image"""
        if self.current_image is None:
            return
        
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Image", "", "PNG (*.png);;JPG (*.jpg)")
        if file_path:
            self.processor.save_image(self.current_image, file_path)
