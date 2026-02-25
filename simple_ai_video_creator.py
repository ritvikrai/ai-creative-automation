#!/usr/bin/env python3
"""
🎬 Simple AI Video Creator - WORKING VERSION
Create videos using FFmpeg with AI automation
"""

import subprocess
import tempfile
from pathlib import Path
import time
import os

class SimpleAIVideoCreator:
    """🤖 Simple AI video creation using FFmpeg"""
    
    def __init__(self):
        self.temp_dir = Path(tempfile.mkdtemp())
        print(f"📁 Working directory: {self.temp_dir}")
        
    def create_video_from_prompt(self, prompt: str, output_filename: str = None) -> str:
        """Create video from natural language prompt"""
        
        print(f"🤖 Creating video: {prompt}")
        
        # Parse prompt
        config = self.parse_prompt(prompt)
        
        # Generate background
        bg_path = self.generate_background(config)
        
        # Create video with text overlays
        if not output_filename:
            output_filename = f"ai_video_{int(time.time())}.mp4"
        
        success = self.create_video_with_text(bg_path, config, output_filename)
        
        if success:
            print(f"🎉 Video created: {output_filename}")
            return output_filename
        else:
            print("❌ Failed to create video")
            return None
    
    def parse_prompt(self, prompt: str) -> dict:
        """Parse prompt to extract video configuration"""
        
        config = {
            "width": 1920,
            "height": 1080,
            "duration": 10,
            "background_color": "black",
            "title": "AI Generated Video",
            "texts": []
        }
        
        prompt_lower = prompt.lower()
        
        # Duration
        if "short" in prompt_lower:
            config["duration"] = 5
        elif "long" in prompt_lower:
            config["duration"] = 30
        elif "minute" in prompt_lower:
            config["duration"] = 60
        
        # Resolution
        if "4k" in prompt_lower or "ultra" in prompt_lower:
            config["width"] = 3840
            config["height"] = 2160
        elif "720" in prompt_lower:
            config["width"] = 1280
            config["height"] = 720
        
        # Background color
        if "blue" in prompt_lower:
            config["background_color"] = "blue"
        elif "green" in prompt_lower:
            config["background_color"] = "green"
        elif "red" in prompt_lower:
            config["background_color"] = "red"
        elif "white" in prompt_lower or "light" in prompt_lower:
            config["background_color"] = "white"
        elif "black" in prompt_lower or "dark" in prompt_lower:
            config["background_color"] = "black"
        
        # Title (first few words)
        words = prompt.split()[:5]
        config["title"] = " ".join(words).title()
        
        # Add text overlays
        config["texts"] = [
            {"text": config["title"], "start": 0, "end": 3, "size": 72, "color": "white"},
            {"text": "Created with AI Automation", "start": 3, "end": 6, "size": 36, "color": "gray"},
            {"text": "Thank You!", "start": config["duration"] - 2, "end": config["duration"], "size": 48, "color": "white"}
        ]
        
        return config
    
    def generate_background(self, config: dict) -> Path:
        """Generate background image"""
        
        print("🎨 Generating background...")
        
        bg_path = self.temp_dir / "background.png"
        
        cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi",
            "-i", f"color={config['background_color']}:size={config['width']}x{config['height']}:duration={config['duration']}",
            "-frames:v", "1",
            str(bg_path)
        ]
        
        try:
            subprocess.run(cmd, capture_output=True, check=True)
            print(f"   ✅ Background: {bg_path}")
            return bg_path
        except subprocess.CalledProcessError as e:
            print(f"   ❌ Background failed: {e}")
            return None
    
    def create_video_with_text(self, bg_path: Path, config: dict, output_filename: str) -> bool:
        """Create video with text overlays"""
        
        if not bg_path or not bg_path.exists():
            print("❌ No background image")
            return False
        
        print(f"🎬 Creating video: {output_filename}")
        
        # Build filter complex for text overlays
        filters = []
        
        for text_config in config["texts"]:
            start = text_config["start"]
            end = text_config["end"]
            text = text_config["text"]
            size = text_config["size"]
            color = text_config["color"]
            
            filter_str = f"drawtext=text='{text}':fontsize={size}:fontcolor={color}:x=(w-text_w)/2:y=h*0.3:enable='between(t,{start},{end})'"
            filters.append(filter_str)
        
        filter_complex = ",".join(filters)
        
        # FFmpeg command
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1",
            "-i", str(bg_path),
            "-t", str(config["duration"]),
            "-vf", filter_complex,
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-pix_fmt", "yuv420p",
            output_filename
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            
            if result.returncode == 0:
                print(f"   ✅ Video created: {output_filename}")
                if os.path.exists(output_filename):
                    size = os.path.getsize(output_filename) / (1024*1024)
                    print(f"   📊 File size: {size:.1f} MB")
                return True
            else:
                print(f"   ❌ FFmpeg error: {result.stderr}")
                return False
                
        except subprocess.TimeoutExpired:
            print("   ❌ Timeout")
            return False
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return False

def main():
    """Main demonstration"""
    
    print("🎬 Simple AI Video Creator - WORKING VERSION")
    print("=" * 50)
    
    creator = SimpleAIVideoCreator()
    
    # Test prompts
    prompts = [
        "Create a short blue background video with title Welcome to AI",
        "Generate a long 4K dark video about technology",
        "Make a medium green video with title Creative Automation"
    ]
    
    for i, prompt in enumerate(prompts, 1):
        print(f"\n🎯 Video {i}: {prompt}")
        
        output_file = f"simple_ai_video_{i}.mp4"
        result = creator.create_video_from_prompt(prompt, output_file)
        
        if result:
            print(f"   ✅ SUCCESS: {result}")
        else:
            print(f"   ❌ FAILED")
    
    print("\n🎉 Demo complete!")
    print("📁 Check the current directory for generated videos")

if __name__ == "__main__":
    main()
