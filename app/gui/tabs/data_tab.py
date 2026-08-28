"""
Data analysis tab
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QComboBox, QTextEdit, QFileDialog, QSpinBox)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from app.ai.data_analyzer import DataAnalyzer
import json
import pandas as pd


class DataWorker(QThread):
    result_ready = pyqtSignal(str)
    
    def __init__(self, analyzer, df, operation):
        super().__init__()
        self.analyzer = analyzer
        self.df = df
        self.operation = operation
    
    def run(self):
        if self.operation == "statistics":
            result = self.analyzer.get_statistics(self.df)
        elif self.operation == "correlations":
            result = self.analyzer.get_correlations(self.df)
        elif self.operation == "outliers":
            result = self.analyzer.detect_outliers(self.df)
        else:
            result = {}
        
        self.result_ready.emit(json.dumps(result, indent=2, default=str))


class DataTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.analyzer = DataAnalyzer()
        self.current_data = None
        self.init_ui()

    def init_ui(self):
        """Initialize data analysis tab"""
        layout = QVBoxLayout()
        
        # File selection
        file_layout = QHBoxLayout()
        load_btn = QPushButton("Load CSV")
        load_btn.clicked.connect(self.load_csv)
        file_layout.addWidget(load_btn)
        
        self.file_label = QLabel("No file loaded")
        file_layout.addWidget(self.file_label)
        file_layout.addStretch()
        layout.addLayout(file_layout)
        
        # Data preview
        self.preview_display = QTextEdit()
        self.preview_display.setReadOnly(True)
        self.preview_display.setMaximumHeight(150)
        layout.addWidget(self.preview_display)
        
        # Analysis options
        analysis_layout = QHBoxLayout()
        analysis_layout.addWidget(QLabel("Analysis:"))
        self.operation_combo = QComboBox()
        self.operation_combo.addItems(["statistics", "correlations", "outliers"])
        analysis_layout.addWidget(self.operation_combo)
        
        analyze_btn = QPushButton("Analyze")
        analyze_btn.clicked.connect(self.analyze_data)
        analysis_layout.addWidget(analyze_btn)
        analysis_layout.addStretch()
        layout.addLayout(analysis_layout)
        
        # Results display
        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        layout.addWidget(self.results_display)
        
        self.setLayout(layout)

    def load_csv(self):
        """Load CSV file"""
        file_path, _ = QFileDialog.getOpenFileName(self, "Load CSV", "", "CSV Files (*.csv)")
        if file_path:
            self.current_data = self.analyzer.load_csv(file_path)
            self.file_label.setText(f"Loaded: {file_path.split('/')[-1]}")
            self.preview_display.setText(str(self.current_data.head()))

    def analyze_data(self):
        """Analyze data"""
        if self.current_data is None or self.current_data.empty:
            self.results_display.setText("Please load a CSV file first.")
            return
        
        operation = self.operation_combo.currentText()
        self.worker = DataWorker(self.analyzer, self.current_data, operation)
        self.worker.result_ready.connect(self.display_results)
        self.worker.start()

    def display_results(self, results):
        """Display analysis results"""
        self.results_display.setText(results)
