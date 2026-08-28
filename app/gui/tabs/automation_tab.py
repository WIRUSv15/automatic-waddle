"""
Task automation tab
"""

from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QLineEdit, QTextEdit, QFileDialog, QSpinBox)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from app.ai.automation import TaskAutomation
import json


class AutomationWorker(QThread):
    result_ready = pyqtSignal(str)
    
    def __init__(self, automation, command):
        super().__init__()
        self.automation = automation
        self.command = command
    
    def run(self):
        result = self.automation.execute_command(self.command)
        self.result_ready.emit(json.dumps(result, indent=2))


class AutomationTab(QWidget):
    
    def __init__(self):
        super().__init__()
        self.automation = TaskAutomation()
        self.init_ui()

    def init_ui(self):
        """Initialize automation tab"""
        layout = QVBoxLayout()
        
        # Title
        layout.addWidget(QLabel("Command Execution & Task Automation"))
        
        # Command input
        layout.addWidget(QLabel("Execute Command:"))
        self.command_input = QLineEdit()
        self.command_input.setPlaceholderText("Enter command (e.g., dir, python script.py, etc.)")
        layout.addWidget(self.command_input)
        
        # Execute button
        execute_btn = QPushButton("Execute Command")
        execute_btn.clicked.connect(self.execute_command)
        layout.addWidget(execute_btn)
        
        # Script creation
        layout.addWidget(QLabel("Create Batch Script:"))
        self.script_input = QTextEdit()
        self.script_input.setPlaceholderText("Enter commands (one per line)\nExample:\necho Starting...\npython script.py\necho Done")
        self.script_input.setMaximumHeight(120)
        layout.addWidget(self.script_input)
        
        script_btn = QPushButton("Create & Execute Script")
        script_btn.clicked.connect(self.create_script)
        layout.addWidget(script_btn)
        
        # Results display
        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        layout.addWidget(self.results_display)
        
        # History
        layout.addWidget(QLabel("Task History:"))
        self.history_display = QTextEdit()
        self.history_display.setReadOnly(True)
        self.history_display.setMaximumHeight(100)
        layout.addWidget(self.history_display)
        
        self.setLayout(layout)

    def execute_command(self):
        """Execute command"""
        command = self.command_input.text().strip()
        if not command:
            self.results_display.setText("Please enter a command.")
            return
        
        self.worker = AutomationWorker(self.automation, command)
        self.worker.result_ready.connect(self.display_results)
        self.worker.start()

    def create_script(self):
        """Create and execute script"""
        script_text = self.script_input.toPlainText().strip()
        if not script_text:
            self.results_display.setText("Please enter script commands.")
            return
        
        commands = [line.strip() for line in script_text.split('\n') if line.strip()]
        
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Script", "", 
                                                    "Batch Files (*.bat);;Shell Scripts (*.sh)")
        if file_path:
            if self.automation.create_batch_script(commands, file_path):
                self.results_display.setText(f"Script created: {file_path}\n\nExecuting...")
                self.worker = AutomationWorker(self.automation, file_path)
                self.worker.result_ready.connect(self.display_results)
                self.worker.start()

    def display_results(self, results):
        """Display execution results"""
        self.results_display.setText(results)
        
        # Update history
        history = self.automation.get_task_history()
        history_text = "\n".join([f"[{h.get('status', 'unknown')}] {h.get('task', 'Task')}" for h in history[-5:]])
        self.history_display.setText(history_text)
