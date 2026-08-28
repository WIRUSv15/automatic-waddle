"""
Advanced Reasoning Tab
Zaawansowany AI z głębokim myśleniem
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, 
                             QTextEdit, QPushButton, QLabel, QProgressBar)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt6.QtGui import QFont
from app.ai.advanced_reasoning import get_advanced_ai


class ReasoningWorker(QThread):
    response_ready = pyqtSignal(str)
    progress = pyqtSignal(int)
    
    def __init__(self, ai, question):
        super().__init__()
        self.ai = ai
        self.question = question
    
    def run(self):
        # Symuluj myślenie
        for i in range(0, 100, 10):
            self.progress.emit(i)
            self.msleep(200)
        
        # Rzeczywista analiza
        response = self.ai.think_deeply(self.question)
        self.progress.emit(100)
        
        self.response_ready.emit(response)


class AdvancedReasoningTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.ai = get_advanced_ai()
        self.init_ui()

    def init_ui(self):
        """Initialize advanced reasoning interface"""
        layout = QVBoxLayout()
        
        # Header
        header = QLabel("🧠 Advanced AI - Deep Reasoning Engine")
        header_font = QFont()
        header_font.setBold(True)
        header_font.setPointSize(12)
        header.setFont(header_font)
        layout.addWidget(header)
        
        # Info
        info = QLabel(
            "✓ Głębokie myślenie\n"
            "✓ Wieloźródłowa analiza\n"
            "✓ Weryfikacja logiki\n"
            "✓ Komponenty pytania rozbite"
        )
        layout.addWidget(info)
        
        # Input
        layout.addWidget(QLabel("Zadaj pytanie:"))
        self.input_field = QTextEdit()
        self.input_field.setMaximumHeight(100)
        self.input_field.setPlaceholderText("Co Cię interesuje? Zadaj głębokie pytanie...")
        layout.addWidget(self.input_field)
        
        # Send button
        send_btn = QPushButton("🧠 Myśl Głęboko")
        send_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 3px;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover { background-color: #106ebe; }
        """)
        send_btn.clicked.connect(self.analyze)
        layout.addWidget(send_btn)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)
        
        # Results
        layout.addWidget(QLabel("Analiza i Wyniki:"))
        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        self.results_display.setStyleSheet("""
            QTextEdit {
                background-color: #2d2d2d;
                color: #00ff00;
                border: 1px solid #3d3d3d;
                padding: 10px;
                font-family: Courier;
            }
        """)
        layout.addWidget(self.results_display)
        
        # Controls
        control_layout = QHBoxLayout()
        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self.clear_all)
        control_layout.addWidget(clear_btn)
        control_layout.addStretch()
        layout.addLayout(control_layout)
        
        self.setLayout(layout)
        
        # Initial message
        self.results_display.setText(
            "🧠 Advanced AI Reasoning Engine Ready\n\n"
            "Features:\n"
            "• Deep question decomposition\n"
            "• Multi-source web analysis\n"
            "• Synthesis & verification\n"
            "• Insight generation\n\n"
            "Ask anything - AI will think deeply!"
        )

    def analyze(self):
        """Trigger deep analysis"""
        question = self.input_field.toPlainText().strip()
        if not question:
            self.results_display.setText("❌ Please enter a question first")
            return
        
        self.input_field.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.results_display.clear()
        
        self.worker = ReasoningWorker(self.ai, question)
        self.worker.response_ready.connect(self.display_results)
        self.worker.progress.connect(self.progress_bar.setValue)
        self.worker.start()

    def display_results(self, response):
        """Display analysis results"""
        self.results_display.setText(response)
        self.input_field.setEnabled(True)
        self.progress_bar.setVisible(False)

    def clear_all(self):
        """Clear everything"""
        self.input_field.clear()
        self.results_display.clear()
        self.ai.clear_history()
