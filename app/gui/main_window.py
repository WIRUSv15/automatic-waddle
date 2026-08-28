"""
Main application window
"""

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QLabel, QPushButton, QTextEdit, QFileDialog)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QFont
from app.gui.tabs.reasoning_tab import AdvancedReasoningTab
from app.gui.tabs.chat_tab import ChatTab
from app.gui.tabs.image_tab import ImageTab
from app.gui.tabs.text_tab import TextTab
from app.gui.tabs.data_tab import DataTab
from app.gui.tabs.automation_tab import AutomationTab
from config import APP_NAME, APP_VERSION, WINDOW_WIDTH, WINDOW_HEIGHT


class MainWindow(QMainWindow):
    
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        """Initialize user interface"""
        self.setWindowTitle(f"{APP_NAME} v{APP_VERSION}")
        self.setGeometry(100, 100, WINDOW_WIDTH, WINDOW_HEIGHT)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Create layout
        layout = QVBoxLayout(central_widget)
        
        # Create tab widget
        self.tabs = QTabWidget()
        
        # Add tabs
        self.reasoning_tab = AdvancedReasoningTab()
        self.chat_tab = ChatTab()
        self.image_tab = ImageTab()
        self.text_tab = TextTab()
        self.data_tab = DataTab()
        self.automation_tab = AutomationTab()
        
        self.tabs.addTab(self.reasoning_tab, "🧠 Deep Reasoning")
        self.tabs.addTab(self.chat_tab, "💬 Chat")
        self.tabs.addTab(self.image_tab, "🖼️ Images")
        self.tabs.addTab(self.text_tab, "📝 Text")
        self.tabs.addTab(self.data_tab, "📊 Data")
        self.tabs.addTab(self.automation_tab, "⚙️ Automation")
        
        layout.addWidget(self.tabs)
        
        # Create status bar
        self.statusBar().showMessage("Advanced AI Engine Ready")
        
        # Apply stylesheet
        self.apply_stylesheet()

    def apply_stylesheet(self):
        """Apply dark theme"""
        stylesheet = """
            QMainWindow {
                background-color: #1e1e1e;
                color: #ffffff;
            }
            QTabWidget {
                background-color: #1e1e1e;
            }
            QTabBar::tab {
                background-color: #2d2d2d;
                color: #ffffff;
                padding: 8px 20px;
                border: 1px solid #3d3d3d;
            }
            QTabBar::tab:selected {
                background-color: #0078d4;
                border: 1px solid #0078d4;
            }
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
            }
            QLineEdit, QTextEdit {
                background-color: #2d2d2d;
                color: #ffffff;
                border: 1px solid #3d3d3d;
                padding: 5px;
                border-radius: 3px;
            }
            QPushButton {
                background-color: #0078d4;
                color: #ffffff;
                border: none;
                padding: 8px 16px;
                border-radius: 3px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
            QLabel {
                color: #ffffff;
            }
        """
        self.setStyleSheet(stylesheet)

    def closeEvent(self, event):
        """Handle window close"""
        event.accept()
