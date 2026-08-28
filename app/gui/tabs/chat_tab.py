"""
Chat interface tab with local LLM
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, 
                             QTextEdit, QPushButton, QComboBox, QLabel, QSpinBox)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QColor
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
        self.update_status()

    def init_ui(self):
        """Initialize chat interface"""
        layout = QVBoxLayout()
        
        # Status and model selector
        status_layout = QHBoxLayout()
        
        # Connection status
        self.status_label = QLabel("🔴 Connecting...")
        status_font = QFont()
        status_font.setBold(True)
        self.status_label.setFont(status_font)
        status_layout.addWidget(self.status_label)
        
        # Model selector
        status_layout.addWidget(QLabel("Model:"))
        self.model_combo = QComboBox()
        self.model_combo.addItems(self.engine.get_available_models())
        self.model_combo.currentTextChanged.connect(self.change_model)
        status_layout.addWidget(self.model_combo)
        
        # Temperature control
        status_layout.addWidget(QLabel("Temperature:"))
        self.temp_spin = QSpinBox()
        self.temp_spin.setRange(0, 100)
        self.temp_spin.setValue(70)
        self.temp_spin.setSuffix("%")
        status_layout.addWidget(self.temp_spin)
        
        status_layout.addStretch()
        layout.addLayout(status_layout)
        
        # Chat display
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        layout.addWidget(self.chat_display)
        
        # Input area
        input_layout = QHBoxLayout()
        self.input_field = QTextEdit()
        self.input_field.setMaximumHeight(80)
        self.input_field.setPlaceholderText("Type your message... (Shift+Enter for new line, Enter to send)")
        input_layout.addWidget(self.input_field)
        
        # Send button
        send_btn = QPushButton("Send")
        send_btn.setMinimumWidth(80)
        send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(send_btn)
        
        layout.addLayout(input_layout)
        
        # Control buttons
        control_layout = QHBoxLayout()
        clear_btn = QPushButton("Clear History")
        clear_btn.clicked.connect(self.clear_history)
        control_layout.addWidget(clear_btn)
        
        refresh_btn = QPushButton("Check Connection")
        refresh_btn.clicked.connect(self.update_status)
        control_layout.addWidget(refresh_btn)
        
        control_layout.addStretch()
        layout.addLayout(control_layout)
        
        self.setLayout(layout)
        self.input_field.setFocus()

    def update_status(self):
        """Update connection status"""
        if self.engine.check_connection():
            self.status_label.setText("🟢 Ollama Connected")
            self.status_label.setStyleSheet("color: #00d000;")
        else:
            self.status_label.setText("🔴 Ollama Offline")
            self.status_label.setStyleSheet("color: #ff0000;")

    def change_model(self, model_name):
        """Change the active model"""
        if model_name and self.engine.set_model(model_name):
            self.chat_display.append(f"<b style='color:#ffaa00'>📝 Switched to model: {model_name}</b>")
        elif model_name:
            self.chat_display.append(f"<b style='color:#ff0000'>❌ Could not load model: {model_name}</b>")

    def send_message(self):
        """Send message to AI"""
        message = self.input_field.toPlainText().strip()
        if not message:
            return
        
        if not self.engine.is_connected:
            self.chat_display.append("<b style='color:#ff0000'>❌ Error: Ollama is not running</b>")
            return
        
        # Display user message
        self.chat_display.append(f"<b style='color:#0078d4'>You:</b> {message}")
        self.input_field.clear()
        self.input_field.setEnabled(False)
        
        # Get AI response
        self.worker = ChatWorker(self.engine, message)
        self.worker.response_ready.connect(self.display_response)
        self.worker.start()

    def display_response(self, response):
        """Display AI response"""
        self.chat_display.append(f"<b style='color:#00d000'>AI:</b> {response}")
        self.input_field.setEnabled(True)
        self.input_field.setFocus()

    def clear_history(self):
        """Clear chat history"""
        self.chat_display.clear()
        self.engine.clear_history()
        self.chat_display.append("<b style='color:#ffaa00'>📝 Chat history cleared</b>")

