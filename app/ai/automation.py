"""
Task automation module
"""

import os
import subprocess
import time
from pathlib import Path
from typing import List, Callable
import json


class TaskAutomation:
    
    def __init__(self):
        self.scheduled_tasks = []
        self.task_history = []

    def execute_command(self, command: str) -> dict:
        """Execute system command"""
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
            return {
                'success': result.returncode == 0,
                'output': result.stdout,
                'error': result.stderr,
                'return_code': result.returncode
            }
        except subprocess.TimeoutExpired:
            return {'success': False, 'error': 'Command timed out'}
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def batch_process_files(self, directory: str, extension: str, processor: Callable) -> List[dict]:
        """Process multiple files in batch"""
        results = []
        try:
            files = Path(directory).glob(f'*.{extension}')
            for file in files:
                try:
                    result = processor(str(file))
                    results.append({'file': str(file), 'success': True, 'result': result})
                except Exception as e:
                    results.append({'file': str(file), 'success': False, 'error': str(e)})
            return results
        except Exception as e:
            return [{'error': str(e)}]

    def monitor_directory(self, directory: str, callback: Callable, interval: int = 5):
        """Monitor directory for changes"""
        seen_files = set()
        
        while True:
            try:
                current_files = set(os.listdir(directory))
                new_files = current_files - seen_files
                
                for file in new_files:
                    callback(os.path.join(directory, file))
                
                seen_files = current_files
                time.sleep(interval)
            except Exception as e:
                print(f"Monitor error: {e}")
                break

    def schedule_task(self, task_name: str, function: Callable, delay: int) -> bool:
        """Schedule task to run after delay (seconds)"""
        def delayed_execution():
            time.sleep(delay)
            try:
                function()
                self.task_history.append({'task': task_name, 'status': 'completed', 'time': time.time()})
            except Exception as e:
                self.task_history.append({'task': task_name, 'status': 'failed', 'error': str(e)})
        
        self.scheduled_tasks.append({
            'name': task_name,
            'function': delayed_execution,
            'scheduled_at': time.time()
        })
        
        return True

    def create_batch_script(self, commands: List[str], script_path: str) -> bool:
        """Create batch script from commands"""
        try:
            with open(script_path, 'w') as f:
                if os.name == 'nt':
                    f.write('@echo off\n')
                    for cmd in commands:
                        f.write(f'{cmd}\n')
                else:
                    f.write('#!/bin/bash\n')
                    for cmd in commands:
                        f.write(f'{cmd}\n')
            
            if os.name != 'nt':
                os.chmod(script_path, 0o755)
            
            return True
        except Exception as e:
            print(f"Error creating script: {e}")
            return False

    def get_task_history(self) -> List[dict]:
        """Get history of executed tasks"""
        return self.task_history
