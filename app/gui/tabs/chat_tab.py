"""
Chat interface tab
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, 
                             QTextEdit, QPushButton, QComboBox, QLabel)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from app.ai.chat_engine import ChatEngine


class ChatWorker(QThread):
    response_ready = pyqtSignal(str)
    
    def __init__(self, engine, message):
        super().__init__()
        self.engine = engine
        self.message = message
    
    def run(self):
        response = self.engine.chat(self.message)
        self.response_ready.emit(response)


class ChatTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.engine = ChatEngine()
        self.init_ui()

    def init_ui(self):
        """Initialize chat interface"""
        layout = QVBoxLayout()
        
        # Model selector
        model_layout = QHBoxLayout()
        model_layout.addWidget(QLabel("Model:"))
        self.model_combo = QComboBox()
        self.model_combo.addItems(["gpt-3.5-turbo", "gpt-4", "local-llama"])
        model_layout.addWidget(self.model_combo)
        model_layout.addStretch()
        layout.addLayout(model_layout)
        
        # Chat display
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        layout.addWidget(self.chat_display)
        
        # Input area
        input_layout = QHBoxLayout()
        self.input_field = QTextEdit()
        self.input_field.setMaximumHeight(80)
        input_layout.addWidget(self.input_field)
        
        # Send button
        send_btn = QPushButton("Send")
        send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(send_btn)
        
        layout.addLayout(input_layout)
        
        # Clear button
        clear_btn = QPushButton("Clear History")
        clear_btn.clicked.connect(self.clear_history)
        layout.addWidget(clear_btn)
        
        self.setLayout(layout)

    def send_message(self):
        """Send message to AI"""
        message = self.input_field.toPlainText().strip()
        if not message:
            return
        
        # Display user message
        self.chat_display.append(f"<b style='color:#0078d4'>You:</b> {message}")
        self.input_field.clear()
        
        # Get AI response
        model = self.model_combo.currentText()
        self.worker = ChatWorker(self.engine, message)
        self.worker.response_ready.connect(self.display_response)
        self.worker.start()

    def display_response(self, response):
        """Display AI response"""
        self.chat_display.append(f"<b style='color:#00d000'>AI:</b> {response}")

    def clear_history(self):
        """Clear chat history"""
        self.chat_display.clear()
        self.engine.clear_history()
