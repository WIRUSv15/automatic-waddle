"""
Advanced AI Desktop Application
Tkinter version - works on all Windows without Qt DLL issues
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
from app.ai.advanced_reasoning import AdvancedAI


class AdvancedAIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced AI - Deep Reasoning Engine")
        self.root.geometry("1200x800")
        
        self.ai = AdvancedAI()
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Deep Reasoning
        self.setup_reasoning_tab()
        
        # Tab 2: Chat
        self.setup_chat_tab()
        
        # Status bar
        self.status = tk.StringVar(value="Ready")
        status_bar = tk.Label(self.root, textvariable=self.status, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def setup_reasoning_tab(self):
        """Deep Reasoning tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🧠 Deep Reasoning")
        
        # Input
        tk.Label(frame, text="Ask your question:").pack(anchor=tk.W, padx=10, pady=5)
        self.reasoning_input = tk.Text(frame, height=4, width=80)
        self.reasoning_input.pack(fill=tk.X, padx=10, pady=5)
        
        # Button
        tk.Button(frame, text="🔍 Analyze Deeply", command=self.analyze_reasoning).pack(pady=10)
        
        # Progress
        self.reasoning_progress = tk.StringVar(value="Waiting...")
        tk.Label(frame, textvariable=self.reasoning_progress).pack(anchor=tk.W, padx=10)
        
        # Output
        tk.Label(frame, text="Analysis Results:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.reasoning_output = scrolledtext.ScrolledText(frame, height=20, width=100)
        self.reasoning_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
    def setup_chat_tab(self):
        """Chat tab with web search"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="💬 Chat")
        
        # Input
        tk.Label(frame, text="Chat with AI (uses web search):").pack(anchor=tk.W, padx=10, pady=5)
        self.chat_input = tk.Text(frame, height=3, width=80)
        self.chat_input.pack(fill=tk.X, padx=10, pady=5)
        
        # Button
        tk.Button(frame, text="📨 Send", command=self.send_chat).pack(pady=10)
        
        # Output
        tk.Label(frame, text="Response:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.chat_output = scrolledtext.ScrolledText(frame, height=20, width=100)
        self.chat_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
    def analyze_reasoning(self):
        """Run deep reasoning analysis"""
        question = self.reasoning_input.get("1.0", tk.END).strip()
        if not question:
            messagebox.showwarning("Empty input", "Please enter a question")
            return
        
        self.reasoning_progress.set("Analyzing... (searching web sources)")
        self.reasoning_output.delete("1.0", tk.END)
        self.status.set("Processing deep reasoning analysis...")
        
        def run_analysis():
            try:
                self.reasoning_output.insert(tk.END, "🔍 Starting analysis...\n\n")
                result = self.ai.analyze_deeply(question)
                self.reasoning_output.insert(tk.END, result)
                self.reasoning_progress.set("✅ Analysis complete")
                self.status.set("Ready")
            except Exception as e:
                self.reasoning_output.insert(tk.END, f"❌ Error: {str(e)}")
                self.reasoning_progress.set("❌ Failed")
                self.status.set("Error occurred")
        
        thread = threading.Thread(target=run_analysis)
        thread.daemon = True
        thread.start()
        
    def send_chat(self):
        """Send chat message"""
        message = self.chat_input.get("1.0", tk.END).strip()
        if not message:
            messagebox.showwarning("Empty message", "Please enter a message")
            return
        
        self.chat_input.delete("1.0", tk.END)
        self.chat_output.insert(tk.END, f"You: {message}\n\n")
        self.status.set("AI is thinking...")
        
        def run_chat():
            try:
                response = self.ai.analyze_deeply(message)
                self.chat_output.insert(tk.END, f"AI: {response}\n\n")
                self.status.set("Ready")
            except Exception as e:
                self.chat_output.insert(tk.END, f"❌ Error: {str(e)}\n")
                self.status.set("Error")
        
        thread = threading.Thread(target=run_chat)
        thread.daemon = True
        thread.start()


def main():
    root = tk.Tk()
    app = AdvancedAIApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
