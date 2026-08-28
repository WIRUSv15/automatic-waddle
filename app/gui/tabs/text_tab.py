"""
Text analysis tab
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QComboBox, QTextEdit, QFileDialog)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from app.ai.text_analyzer import TextAnalyzer
import json


class TextWorker(QThread):
    result_ready = pyqtSignal(str)
    
    def __init__(self, analyzer, text, operation):
        super().__init__()
        self.analyzer = analyzer
        self.text = text
        self.operation = operation
    
    def run(self):
        if self.operation == "sentiment":
            result = self.analyzer.analyze_sentiment(self.text)
        elif self.operation == "summary":
            result = self.analyzer.summarize_text(self.text)
        elif self.operation == "keywords":
            result = self.analyzer.extract_keywords(self.text)
        elif self.operation == "stats":
            result = self.analyzer.text_statistics(self.text)
        else:
            result = {}
        
        self.result_ready.emit(json.dumps(result, indent=2))


class TextTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.analyzer = TextAnalyzer()
        self.current_text = ""
        self.init_ui()

    def init_ui(self):
        """Initialize text analysis tab"""
        layout = QVBoxLayout()
        
        # File/text input
        input_layout = QHBoxLayout()
        load_btn = QPushButton("Load File")
        load_btn.clicked.connect(self.load_file)
        input_layout.addWidget(load_btn)
        
        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self.clear_text)
        input_layout.addWidget(clear_btn)
        input_layout.addStretch()
        layout.addLayout(input_layout)
        
        # Text input
        self.text_input = QTextEdit()
        self.text_input.setPlaceholderText("Enter or paste text here...")
        layout.addWidget(self.text_input)
        
        # Analysis options
        analysis_layout = QHBoxLayout()
        analysis_layout.addWidget(QLabel("Analysis:"))
        self.operation_combo = QComboBox()
        self.operation_combo.addItems(["sentiment", "summary", "keywords", "stats"])
        analysis_layout.addWidget(self.operation_combo)
        
        analyze_btn = QPushButton("Analyze")
        analyze_btn.clicked.connect(self.analyze_text)
        analysis_layout.addWidget(analyze_btn)
        analysis_layout.addStretch()
        layout.addLayout(analysis_layout)
        
        # Results display
        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        layout.addWidget(self.results_display)
        
        self.setLayout(layout)

    def load_file(self):
        """Load text from file"""
        file_path, _ = QFileDialog.getOpenFileName(self, "Load Text File", "", "Text Files (*.txt)")
        if file_path:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.current_text = f.read()
                self.text_input.setPlainText(self.current_text)

    def clear_text(self):
        """Clear text input"""
        self.text_input.clear()
        self.current_text = ""
        self.results_display.clear()

    def analyze_text(self):
        """Analyze text"""
        self.current_text = self.text_input.toPlainText()
        if not self.current_text:
            self.results_display.setText("Please enter some text first.")
            return
        
        operation = self.operation_combo.currentText()
        self.worker = TextWorker(self.analyzer, self.current_text, operation)
        self.worker.result_ready.connect(self.display_results)
        self.worker.start()

    def display_results(self, results):
        """Display analysis results"""
        self.results_display.setText(results)
