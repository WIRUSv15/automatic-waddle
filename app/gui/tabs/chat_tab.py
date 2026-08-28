"""
Chat interface with Live Web Search
Pobiera aktualne dane z internetu przed każdą odpowiedzią
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, 
                             QTextEdit, QPushButton, QCheckBox, QLabel, QSpinBox)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QColor
from app.ai.online_chat import get_chat_engine


class ChatWorker(QThread):
    response_ready = pyqtSignal(str)
    search_results = pyqtSignal(str)
    
    def __init__(self, engine, message, use_search):
        super().__init__()
        self.engine = engine
        self.message = message
        self.use_search = use_search
    
    def run(self):
        response = self.engine.chat(self.message, use_web_search=self.use_search)
        self.response_ready.emit(response)
        
        # Emituj wyniki wyszukiwania
        results = self.engine.get_last_search_results()
        if results:
            results_text = "🔍 ŹRÓDŁA:\n"
            for i, result in enumerate(results, 1):
                results_text += f"{i}. {result.get('title', 'N/A')}\n"
                results_text += f"   {result.get('link', 'N/A')}\n"
            self.search_results.emit(results_text)


class ChatTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.engine = get_chat_engine()
        self.init_ui()

    def init_ui(self):
        """Initialize chat interface"""
        layout = QVBoxLayout()
        
        # Header
        header_label = QLabel("🤖 AI Assistant with Live Internet Access")
        header_font = QFont()
        header_font.setBold(True)
        header_font.setPointSize(12)
        header_label.setFont(header_font)
        layout.addWidget(header_label)
        
        # Options
        options_layout = QHBoxLayout()
        
        # Web search toggle
        self.search_checkbox = QCheckBox("🔍 Enable Web Search (get latest data)")
        self.search_checkbox.setChecked(True)
        options_layout.addWidget(self.search_checkbox)
        
        options_layout.addStretch()
        layout.addLayout(options_layout)
        
        # Chat display
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setStyleSheet("""
            QTextEdit {
                background-color: #2d2d2d;
                color: #ffffff;
                border: 1px solid #3d3d3d;
                padding: 10px;
                border-radius: 3px;
            }
        """)
        layout.addWidget(self.chat_display)
        
        # Sources display
        self.sources_display = QTextEdit()
        self.sources_display.setReadOnly(True)
        self.sources_display.setMaximumHeight(100)
        self.sources_display.setPlaceholderText("Sources from web search will appear here...")
        layout.addWidget(self.sources_display)
        
        # Input area
        input_layout = QHBoxLayout()
        self.input_field = QTextEdit()
        self.input_field.setMaximumHeight(80)
        self.input_field.setPlaceholderText("Ask anything... (Enter to send)")
        input_layout.addWidget(self.input_field)
        
        # Send button
        send_btn = QPushButton("Send")
        send_btn.setMinimumWidth(100)
        send_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 3px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
        """)
        send_btn.clicked.connect(self.send_message)
        input_layout.addWidget(send_btn)
        
        layout.addLayout(input_layout)
        
        # Control buttons
        control_layout = QHBoxLayout()
        clear_btn = QPushButton("Clear Chat")
        clear_btn.clicked.connect(self.clear_chat)
        control_layout.addWidget(clear_btn)
        
        control_layout.addStretch()
        layout.addLayout(control_layout)
        
        self.setLayout(layout)
        self.input_field.setFocus()
        
        # Initial message
        self.chat_display.append("<b style='color:#00d000'>✅ Connected to Internet AI</b>")
        self.chat_display.append("<b style='color:#ffaa00'>📡 Ready to answer with latest data</b>\n")

    def send_message(self):
        """Send message to AI"""
        message = self.input_field.toPlainText().strip()
        if not message:
            return
        
        # Display user message
        self.chat_display.append(f"<b style='color:#0078d4'>You:</b> {message}")
        self.input_field.clear()
        self.input_field.setEnabled(False)
        
        # Add loading indicator
        self.chat_display.append("<b style='color:#ffaa00'>⏳ AI is thinking (may search web)...</b>")
        
        # Get AI response
        use_search = self.search_checkbox.isChecked()
        self.worker = ChatWorker(self.engine, message, use_search)
        self.worker.response_ready.connect(self.display_response)
        self.worker.search_results.connect(self.display_sources)
        self.worker.start()

    def display_response(self, response):
        """Display AI response"""
        # Usuń loading message
        text = self.chat_display.toPlainText()
        if "⏳ AI is thinking" in text:
            self.chat_display.clear()
            # Odbuduj chat bez loading message
            lines = text.split('\n')[:-1]
            for line in lines:
                self.chat_display.append(line)
        
        self.chat_display.append(f"<b style='color:#00d000'>AI:</b> {response}")
        self.input_field.setEnabled(True)
        self.input_field.setFocus()

    def display_sources(self, sources_text):
        """Display web search sources"""
        self.sources_display.setText(sources_text)

    def clear_chat(self):
        """Clear chat history"""
        self.chat_display.clear()
        self.sources_display.clear()
        self.engine.clear_history()
        self.chat_display.append("<b style='color:#ffaa00'>📝 Chat cleared</b>")
