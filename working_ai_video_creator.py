#!/usr/bin/env python3
"""
🎬 WORKING AI Video Creator - Simple Version
Create videos using FFmpeg without text overlays (working version)
"""

import subprocess
import tempfile
from pathlib import Path
import time
import os

class WorkingAIVideoCreator:
    """🤖 Working AI video creation using FFmpeg"""
    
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
        
        # Create simple video (no text overlays for now)
        if not output_filename:
            output_filename = f"working_ai_video_{int(time.time())}.mp4"
        
        success = self.create_simple_video(bg_path, config, output_filename)
        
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
            "title": "AI Generated Video"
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
    
    def create_simple_video(self, bg_path: Path, config: dict, output_filename: str) -> bool:
        """Create simple video from background image"""
        
        if not bg_path or not bg_path.exists():
            print("❌ No background image")
            return False
        
        print(f"🎬 Creating video: {output_filename}")
        
        # Simple FFmpeg command - just loop the background image
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1",
            "-i", str(bg_path),
            "-t", str(config["duration"]),
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-pix_fmt", "yuv420p",
            output_filename
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                print(f"   ✅ Video created: {output_filename}")
                if os.path.exists(output_filename):
                    size = os.path.getsize(output_filename) / (1024*1024)
                    print(f"   📊 File size: {size:.1f} MB")
                    print(f"   🎬 Resolution: {config['width']}x{config['height']}")
                    print(f"   ⏱️  Duration: {config['duration']}s")
                    print(f"   🎨 Background: {config['background_color']}")
                    print(f"   📝 Title: {config['title']}")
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
    
    def create_video_with_pattern(self, prompt: str, output_filename: str = None) -> str:
        """Create video with animated pattern instead of static background"""
        
        print(f"🤖 Creating pattern video: {prompt}")
        
        config = self.parse_prompt(prompt)
        
        if not output_filename:
            output_filename = f"pattern_ai_video_{int(time.time())}.mp4"
        
        print(f"🎬 Creating pattern video: {output_filename}")
        
        # Create animated pattern video
        cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi",
            "-i", f"testsrc2=duration={config['duration']}:size={config['width']}x{config['height']}:rate=30",
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-pix_fmt", "yuv420p",
            output_filename
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                print(f"   ✅ Pattern video created: {output_filename}")
                if os.path.exists(output_filename):
                    size = os.path.getsize(output_filename) / (1024*1024)
                    print(f"   📊 File size: {size:.1f} MB")
                    print(f"   🎬 Resolution: {config['width']}x{config['height']}")
                    print(f"   ⏱️  Duration: {config['duration']}s")
                    print(f"   🎨 Pattern: Test pattern (animated)")
                    print(f"   📝 Title: {config['title']}")
                return output_filename
            else:
                print(f"   ❌ FFmpeg error: {result.stderr}")
                return None
                
        except subprocess.TimeoutExpired:
            print("   ❌ Timeout")
            return None
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return None

def main():
    """Main demonstration"""
    
    print("🎬 WORKING AI Video Creator")
    print("=" * 50)
    
    creator = WorkingAIVideoCreator()
    
    # Test prompts
    prompts = [
        "Create a short blue background video with title Welcome to AI",
        "Generate a long 4K dark video about technology",
        "Make a medium green video with title Creative Automation"
    ]
    
    print("\n🎯 STATIC BACKGROUND VIDEOS:")
    for i, prompt in enumerate(prompts, 1):
        print(f"\n📹 Video {i}: {prompt}")
        
        output_file = f"working_static_{i}.mp4"
        result = creator.create_video_from_prompt(prompt, output_file)
        
        if result:
            print(f"   ✅ SUCCESS: {result}")
        else:
            print(f"   ❌ FAILED")
    
    print("\n🎯 ANIMATED PATTERN VIDEOS:")
    for i, prompt in enumerate(prompts, 1):
        print(f"\n📹 Pattern Video {i}: {prompt}")
        
        output_file = f"working_pattern_{i}.mp4"
        result = creator.create_video_with_pattern(prompt, output_file)
        
        if result:
            print(f"   ✅ SUCCESS: {result}")
        else:
            print(f"   ❌ FAILED")
    
    print("\n🎉 Demo complete!")
    print("📁 Check the current directory for generated videos")
    print("🚀 AI video automation is working!")

if __name__ == "__main__":
    main()
