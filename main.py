"""
Advanced AI Desktop Application
Tkinter version - works on all Windows without Qt DLL issues
With Music, Image, Video generation (Suno-like, DALL-E-like, Runway-like)
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
from app.ai.advanced_reasoning import AdvancedAI


class AdvancedAIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced AI - Deep Reasoning + Content Generation")
        self.root.geometry("1400x900")
        
        self.ai = AdvancedAI()
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Notebook (tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tabs
        self.setup_reasoning_tab()
        self.setup_chat_tab()
        self.setup_music_tab()
        self.setup_image_tab()
        self.setup_video_tab()
        self.setup_content_tab()
        
        # Status bar
        self.status = tk.StringVar(value="Ready")
        status_bar = tk.Label(self.root, textvariable=self.status, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def setup_reasoning_tab(self):
        """Deep Reasoning tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🧠 Deep Reasoning")
        
        tk.Label(frame, text="Ask your question:").pack(anchor=tk.W, padx=10, pady=5)
        self.reasoning_input = tk.Text(frame, height=4, width=100)
        self.reasoning_input.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(frame, text="🔍 Analyze Deeply", command=self.analyze_reasoning).pack(pady=10)
        
        self.reasoning_progress = tk.StringVar(value="Waiting...")
        tk.Label(frame, textvariable=self.reasoning_progress).pack(anchor=tk.W, padx=10)
        
        tk.Label(frame, text="Analysis Results:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.reasoning_output = scrolledtext.ScrolledText(frame, height=20, width=100)
        self.reasoning_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
    def setup_chat_tab(self):
        """Chat tab with web search"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="💬 Chat")
        
        tk.Label(frame, text="Chat with AI (uses web search):").pack(anchor=tk.W, padx=10, pady=5)
        self.chat_input = tk.Text(frame, height=3, width=100)
        self.chat_input.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(frame, text="📨 Send", command=self.send_chat).pack(pady=10)
        
        tk.Label(frame, text="Response:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.chat_output = scrolledtext.ScrolledText(frame, height=20, width=100)
        self.chat_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    def setup_music_tab(self):
        """🎵 Music Generator (Suno-like)"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🎵 Music Generator")
        
        tk.Label(frame, text="Music Prompt:").pack(anchor=tk.W, padx=10, pady=5)
        self.music_input = tk.Text(frame, height=3, width=100)
        self.music_input.pack(fill=tk.X, padx=10, pady=5)
        
        # Style selector
        style_frame = ttk.Frame(frame)
        style_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(style_frame, text="Style:").pack(side=tk.LEFT)
        self.music_style = ttk.Combobox(style_frame, values=["pop", "rock", "hip-hop", "ambient", "classical", "electronic"])
        self.music_style.set("pop")
        self.music_style.pack(side=tk.LEFT, padx=5)
        
        tk.Label(style_frame, text="Duration (sec):").pack(side=tk.LEFT, padx=(20, 5))
        self.music_duration = ttk.Spinbox(style_frame, from_=10, to=120, width=5)
        self.music_duration.set(30)
        self.music_duration.pack(side=tk.LEFT)
        
        tk.Button(frame, text="🎵 Generate Music", command=self.generate_music).pack(pady=10)
        
        self.music_progress = tk.StringVar(value="Waiting...")
        tk.Label(frame, textvariable=self.music_progress).pack(anchor=tk.W, padx=10)
        
        tk.Label(frame, text="Generation Result:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.music_output = scrolledtext.ScrolledText(frame, height=15, width=100)
        self.music_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    def setup_image_tab(self):
        """🎨 Image Generator (DALL-E-like)"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🎨 Image Generator")
        
        tk.Label(frame, text="Image Description:").pack(anchor=tk.W, padx=10, pady=5)
        self.image_input = tk.Text(frame, height=4, width=100)
        self.image_input.pack(fill=tk.X, padx=10, pady=5)
        
        # Style selector
        style_frame = ttk.Frame(frame)
        style_frame.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(style_frame, text="Style:").pack(side=tk.LEFT)
        self.image_style = ttk.Combobox(style_frame, values=["realistic", "digital_art", "oil_painting", "watercolor", "3d", "anime", "cartoon", "abstract"])
        self.image_style.set("realistic")
        self.image_style.pack(side=tk.LEFT, padx=5)
        
        tk.Button(frame, text="🎨 Generate Image", command=self.generate_image).pack(pady=10)
        
        self.image_progress = tk.StringVar(value="Waiting...")
        tk.Label(frame, textvariable=self.image_progress).pack(anchor=tk.W, padx=10)
        
        tk.Label(frame, text="Generation Result:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.image_output = scrolledtext.ScrolledText(frame, height=15, width=100)
        self.image_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    def setup_video_tab(self):
        """🎬 Video Generator (text-to-video)"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="🎬 Video Generator")
        
        tk.Label(frame, text="Video Description:").pack(anchor=tk.W, padx=10, pady=5)
        self.video_input = tk.Text(frame, height=4, width=100)
        self.video_input.pack(fill=tk.X, padx=10, pady=5)
        
        # Style & duration
        opt_frame = ttk.Frame(frame)
        opt_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(opt_frame, text="Style:").pack(side=tk.LEFT)
        self.video_style = ttk.Combobox(opt_frame, values=["realistic", "animation", "anime", "motion_graphics", "cinematic", "cartoon"])
        self.video_style.set("cinematic")
        self.video_style.pack(side=tk.LEFT, padx=5)
        
        tk.Label(opt_frame, text="Duration (sec):").pack(side=tk.LEFT, padx=(20, 5))
        self.video_duration = ttk.Spinbox(opt_frame, from_=5, to=30, width=5)
        self.video_duration.set(10)
        self.video_duration.pack(side=tk.LEFT)
        
        tk.Button(frame, text="🎬 Generate Video", command=self.generate_video).pack(pady=10)
        
        self.video_progress = tk.StringVar(value="Waiting...")
        tk.Label(frame, textvariable=self.video_progress).pack(anchor=tk.W, padx=10)
        
        tk.Label(frame, text="Generation Result:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.video_output = scrolledtext.ScrolledText(frame, height=15, width=100)
        self.video_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    def setup_content_tab(self):
        """⭐ Complete Content Generator"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="⭐ Full Content")
        
        tk.Label(frame, text="Main Concept/Idea:").pack(anchor=tk.W, padx=10, pady=5)
        self.content_input = tk.Text(frame, height=4, width=100)
        self.content_input.pack(fill=tk.X, padx=10, pady=5)
        
        # Checkboxes
        check_frame = ttk.Frame(frame)
        check_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.gen_music = tk.BooleanVar(value=True)
        tk.Checkbutton(check_frame, text="🎵 Generate Music", variable=self.gen_music).pack(side=tk.LEFT, padx=10)
        
        self.gen_images = tk.BooleanVar(value=True)
        tk.Checkbutton(check_frame, text="🎨 Generate Images", variable=self.gen_images).pack(side=tk.LEFT, padx=10)
        
        self.gen_video = tk.BooleanVar(value=True)
        tk.Checkbutton(check_frame, text="🎬 Generate Video", variable=self.gen_video).pack(side=tk.LEFT, padx=10)
        
        tk.Button(frame, text="⭐ Generate All", command=self.generate_all_content, bg="#FF6B6B", fg="white").pack(pady=10)
        
        self.content_progress = tk.StringVar(value="Waiting...")
        tk.Label(frame, textvariable=self.content_progress).pack(anchor=tk.W, padx=10)
        
        tk.Label(frame, text="Generation Results:").pack(anchor=tk.W, padx=10, pady=(10, 5))
        self.content_output = scrolledtext.ScrolledText(frame, height=15, width=100)
        self.content_output.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
    
    # Methods
    def analyze_reasoning(self):
        """Run deep reasoning analysis"""
        question = self.reasoning_input.get("1.0", tk.END).strip()
        if not question:
            messagebox.showwarning("Empty input", "Please enter a question")
            return
        
        self.reasoning_progress.set("Analyzing...")
        self.reasoning_output.delete("1.0", tk.END)
        self.status.set("Processing...")
        
        def run():
            try:
                result = self.ai.analyze_deeply(question)
                self.reasoning_output.insert(tk.END, result)
                self.reasoning_progress.set("✅ Complete")
                self.status.set("Ready")
            except Exception as e:
                self.reasoning_output.insert(tk.END, f"❌ Error: {str(e)}")
                self.status.set("Error")
        
        threading.Thread(target=run, daemon=True).start()
    
    def send_chat(self):
        """Send chat message"""
        message = self.chat_input.get("1.0", tk.END).strip()
        if not message:
            return
        
        self.chat_input.delete("1.0", tk.END)
        self.chat_output.insert(tk.END, f"You: {message}\n\n")
        self.status.set("AI thinking...")
        
        def run():
            try:
                response = self.ai.analyze_deeply(message)
                self.chat_output.insert(tk.END, f"AI: {response}\n\n")
                self.status.set("Ready")
            except Exception as e:
                self.chat_output.insert(tk.END, f"❌ Error: {str(e)}\n")
        
        threading.Thread(target=run, daemon=True).start()
    
    def generate_music(self):
        """Generate music from prompt"""
        prompt = self.music_input.get("1.0", tk.END).strip()
        if not prompt:
            messagebox.showwarning("Empty", "Enter music prompt")
            return
        
        self.music_progress.set("Generating music...")
        self.music_output.delete("1.0", tk.END)
        self.status.set("Generating music...")
        
        def run():
            try:
                result = self.ai.generate_music(prompt, self.music_style.get(), int(self.music_duration.get()))
                self.music_output.insert(tk.END, f"🎵 Music Generation:\n\n{result}\n\nStatus: {result.get('status', 'unknown')}")
                self.music_progress.set("✅ Music generation started")
                self.status.set("Ready")
            except Exception as e:
                self.music_output.insert(tk.END, f"❌ Error: {str(e)}")
        
        threading.Thread(target=run, daemon=True).start()
    
    def generate_image(self):
        """Generate image from description"""
        prompt = self.image_input.get("1.0", tk.END).strip()
        if not prompt:
            messagebox.showwarning("Empty", "Enter image description")
            return
        
        self.image_progress.set("Generating image...")
        self.image_output.delete("1.0", tk.END)
        self.status.set("Generating image...")
        
        def run():
            try:
                result = self.ai.generate_image(prompt, self.image_style.get())
                self.image_output.insert(tk.END, f"🎨 Image Generation:\n\n{result}\n\nStatus: {result.get('status', 'unknown')}")
                self.image_progress.set("✅ Image generation started")
                self.status.set("Ready")
            except Exception as e:
                self.image_output.insert(tk.END, f"❌ Error: {str(e)}")
        
        threading.Thread(target=run, daemon=True).start()
    
    def generate_video(self):
        """Generate video from description"""
        prompt = self.video_input.get("1.0", tk.END).strip()
        if not prompt:
            messagebox.showwarning("Empty", "Enter video description")
            return
        
        self.video_progress.set("Generating video...")
        self.video_output.delete("1.0", tk.END)
        self.status.set("Generating video...")
        
        def run():
            try:
                result = self.ai.generate_video(prompt, self.video_style.get(), int(self.video_duration.get()))
                self.video_output.insert(tk.END, f"🎬 Video Generation:\n\n{result}\n\nStatus: {result.get('status', 'unknown')}")
                self.video_progress.set("✅ Video generation started")
                self.status.set("Ready")
            except Exception as e:
                self.video_output.insert(tk.END, f"❌ Error: {str(e)}")
        
        threading.Thread(target=run, daemon=True).start()
    
    def generate_all_content(self):
        """Generate complete content package"""
        concept = self.content_input.get("1.0", tk.END).strip()
        if not concept:
            messagebox.showwarning("Empty", "Enter main concept")
            return
        
        self.content_progress.set("Generating all content...")
        self.content_output.delete("1.0", tk.END)
        self.status.set("Full content generation...")
        
        def run():
            try:
                result = self.ai.generate_content(
                    concept,
                    with_music=self.gen_music.get(),
                    with_images=self.gen_images.get(),
                    with_video=self.gen_video.get()
                )
                
                output = f"⭐ Complete Content Generation\n\nConcept: {concept}\n\n"
                if result.get('success'):
                    if self.gen_music.get():
                        output += f"🎵 Music: {result['content'].get('music', {}).get('message', 'N/A')}\n\n"
                    if self.gen_images.get():
                        output += f"🎨 Images: {len(result['content'].get('images', []))} generated\n\n"
                    if self.gen_video.get():
                        output += f"🎬 Video: {result['content'].get('video', {}).get('message', 'N/A')}\n\n"
                    output += "All content generation started! Check outputs in respective tabs."
                else:
                    output += f"❌ Error: {result.get('error', 'Unknown')}"
                
                self.content_output.insert(tk.END, output)
                self.content_progress.set("✅ All content generation started")
                self.status.set("Ready")
            except Exception as e:
                self.content_output.insert(tk.END, f"❌ Error: {str(e)}")
        
        threading.Thread(target=run, daemon=True).start()


def main():
    root = tk.Tk()
    app = AdvancedAIApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
