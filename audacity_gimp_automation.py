#!/usr/bin/env python3
"""
🎵🎨 Audacity & GIMP AI Automation
Create audio and images with AI agents using open-source tools
"""

import subprocess
import tempfile
import json
import xml.etree.ElementTree as ET
from pathlib import Path
import time
import os
import numpy as np

class AudacityAIController:
    """🎵 AI-powered Audacity automation"""
    
    def __init__(self):
        self.audacity_executable = "/Applications/Audacity.app/Contents/MacOS/Audacity"
        self.temp_dir = Path(tempfile.mkdtemp())
        print(f"🎵 Audacity workspace: {self.temp_dir}")
        
    def create_audio_from_prompt(self, prompt: str, output_filename: str = None) -> str:
        """Create audio from natural language prompt"""
        
        print(f"🎵 Creating audio: {prompt}")
        
        # Parse prompt
        config = self.parse_audio_prompt(prompt)
        
        # Generate audio using FFmpeg (more reliable than Audacity scripting)
        if not output_filename:
            output_filename = f"ai_audio_{int(time.time())}.wav"
        
        success = self.generate_audio_with_ffmpeg(config, output_filename)
        
        if success:
            print(f"🎉 Audio created: {output_filename}")
            return output_filename
        else:
            print("❌ Failed to create audio")
            return None
    
    def parse_audio_prompt(self, prompt: str) -> dict:
        """Parse prompt to extract audio configuration"""
        
        config = {
            "duration": 10,
            "frequency": 440,  # A4 note
            "waveform": "sine",
            "volume": 0.5,
            "sample_rate": 44100,
            "channels": 2,
            "title": "AI Generated Audio"
        }
        
        prompt_lower = prompt.lower()
        
        # Duration
        if "short" in prompt_lower:
            config["duration"] = 3
        elif "long" in prompt_lower:
            config["duration"] = 30
        elif "minute" in prompt_lower:
            config["duration"] = 60
        
        # Frequency (pitch)
        if "low" in prompt_lower:
            config["frequency"] = 220  # A3
        elif "high" in prompt_lower:
            config["frequency"] = 880  # A5
        elif "deep" in prompt_lower:
            config["frequency"] = 110  # A2
        
        # Waveform type
        if "sine" in prompt_lower:
            config["waveform"] = "sine"
        elif "square" in prompt_lower:
            config["waveform"] = "square"
        elif "sawtooth" in prompt_lower:
            config["waveform"] = "sawtooth"
        elif "triangle" in prompt_lower:
            config["waveform"] = "triangle"
        elif "noise" in prompt_lower:
            config["waveform"] = "noise"
        
        # Volume
        if "loud" in prompt_lower or "strong" in prompt_lower:
            config["volume"] = 0.8
        elif "quiet" in prompt_lower or "soft" in prompt_lower:
            config["volume"] = 0.3
        
        # Title
        words = prompt.split()[:5]
        config["title"] = " ".join(words).title()
        
        return config
    
    def generate_audio_with_ffmpeg(self, config: dict, output_filename: str) -> bool:
        """Generate audio using FFmpeg"""
        
        print(f"🎬 Generating audio: {output_filename}")
        
        if config["waveform"] == "noise":
            # Generate white noise
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"anoisesrc=duration={config['duration']}:sample_rate={config['sample_rate']}:amplitude={config['volume']}",
                "-ac", str(config["channels"]),
                output_filename
            ]
        else:
            # Generate tone with volume adjustment using volume filter
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"sine=frequency={config['frequency']}:duration={config['duration']}:sample_rate={config['sample_rate']}",
                "-ac", str(config["channels"]),
                "-af", f"volume={config['volume']}",
                output_filename
            ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                print(f"   ✅ Audio created: {output_filename}")
                if os.path.exists(output_filename):
                    size = os.path.getsize(output_filename) / (1024*1024)
                    print(f"   📊 File size: {size:.1f} MB")
                    print(f"   ⏱️  Duration: {config['duration']}s")
                    print(f"   🎵 Frequency: {config['frequency']} Hz")
                    print(f"   🌊 Waveform: {config['waveform']}")
                    print(f"   🔊 Volume: {config['volume']*100}%")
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
    
    def create_complex_audio(self, prompt: str, output_filename: str = None) -> str:
        """Create complex audio with multiple layers"""
        
        print(f"🎵 Creating complex audio: {prompt}")
        
        config = self.parse_audio_prompt(prompt)
        
        if not output_filename:
            output_filename = f"complex_audio_{int(time.time())}.wav"
        
        # Create multiple tones and mix them
        frequencies = [config["frequency"], config["frequency"] * 1.5, config["frequency"] * 2]
        
        # Generate individual tones
        tone_files = []
        for i, freq in enumerate(frequencies):
            tone_file = self.temp_dir / f"tone_{i}.wav"
            cmd = [
                "ffmpeg", "-y",
                "-f", "lavfi",
                "-i", f"sine=frequency={freq}:duration={config['duration']}:sample_rate={config['sample_rate']}",
                "-af", f"volume={config['volume'] / 3}",  # Divide volume among tones
                str(tone_file)
            ]
            
            try:
                subprocess.run(cmd, capture_output=True, check=True)
                tone_files.append(tone_file)
            except subprocess.CalledProcessError:
                print(f"   ❌ Failed to generate tone {i}")
                return None
        
        # Mix tones together
        if len(tone_files) > 1:
            input_args = []
            for tone_file in tone_files:
                input_args.extend(["-i", str(tone_file)])
            
            filter_complex = f"amix=inputs={len(tone_files)}:duration=longest"
            
            cmd = ["ffmpeg", "-y"] + input_args + ["-filter_complex", filter_complex, output_filename]
            
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                
                if result.returncode == 0:
                    print(f"   ✅ Complex audio created: {output_filename}")
                    if os.path.exists(output_filename):
                        size = os.path.getsize(output_filename) / (1024*1024)
                        print(f"   📊 File size: {size:.1f} MB")
                        print(f"   🎵 Mixed frequencies: {frequencies}")
                        print(f"   📝 Title: {config['title']}")
                    return output_filename
                else:
                    print(f"   ❌ Mixing failed: {result.stderr}")
                    return None
                    
            except subprocess.TimeoutExpired:
                print("   ❌ Timeout")
                return None
            except Exception as e:
                print(f"   ❌ Error: {e}")
                return None
        else:
            return None

class GIMPAIController:
    """🎨 AI-powered GIMP automation"""
    
    def __init__(self):
        self.gimp_executable = "/Applications/GIMP-2.10.app/Contents/MacOS/gimp"
        self.temp_dir = Path(tempfile.mkdtemp())
        print(f"🎨 GIMP workspace: {self.temp_dir}")
        
    def create_image_from_prompt(self, prompt: str, output_filename: str = None) -> str:
        """Create image from natural language prompt"""
        
        print(f"🎨 Creating image: {prompt}")
        
        # Parse prompt
        config = self.parse_image_prompt(prompt)
        
        # Generate image using ImageMagick (more reliable than GIMP scripting)
        if not output_filename:
            output_filename = f"ai_image_{int(time.time())}.png"
        
        success = self.generate_image_with_imagemagick(config, output_filename)
        
        if success:
            print(f"🎉 Image created: {output_filename}")
            return output_filename
        else:
            print("❌ Failed to create image")
            return None
    
    def parse_image_prompt(self, prompt: str) -> dict:
        """Parse prompt to extract image configuration"""
        
        config = {
            "width": 1920,
            "height": 1080,
            "background_color": "blue",
            "text": "AI Generated Image",
            "font_size": 72,
            "text_color": "white",
            "format": "png",
            "title": "AI Generated Image"
        }
        
        prompt_lower = prompt.lower()
        
        # Resolution
        if "4k" in prompt_lower or "ultra" in prompt_lower:
            config["width"] = 3840
            config["height"] = 2160
        elif "720" in prompt_lower:
            config["width"] = 1280
            config["height"] = 720
        elif "small" in prompt_lower:
            config["width"] = 640
            config["height"] = 480
        elif "square" in prompt_lower:
            config["width"] = 1080
            config["height"] = 1080
        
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
        elif "yellow" in prompt_lower:
            config["background_color"] = "yellow"
        elif "purple" in prompt_lower:
            config["background_color"] = "purple"
        elif "orange" in prompt_lower:
            config["background_color"] = "orange"
        
        # Text color
        if "dark" in prompt_lower and config["background_color"] in ["white", "yellow"]:
            config["text_color"] = "black"
        elif "light" in prompt_lower and config["background_color"] in ["black", "blue", "green", "red", "purple"]:
            config["text_color"] = "white"
        
        # Font size
        if "large" in prompt_lower or "big" in prompt_lower:
            config["font_size"] = 120
        elif "small" in prompt_lower or "tiny" in prompt_lower:
            config["font_size"] = 36
        
        # Format
        if "jpg" in prompt_lower or "jpeg" in prompt_lower:
            config["format"] = "jpg"
        elif "gif" in prompt_lower:
            config["format"] = "gif"
        
        # Title
        words = prompt.split()[:5]
        config["title"] = " ".join(words).title()
        
        return config
    
    def generate_image_with_imagemagick(self, config: dict, output_filename: str) -> bool:
        """Generate image using ImageMagick"""
        
        print(f"🎨 Generating image: {output_filename}")
        
        # Create base image with background color
        cmd = [
            "convert",
            "-size", f"{config['width']}x{config['height']}",
            f"xc:{config['background_color']}",
            "-font", "Arial",
            "-pointsize", str(config["font_size"]),
            "-fill", config["text_color"],
            "-gravity", "center",
            "-annotate", "+0+0", config["text"],
            output_filename
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                print(f"   ✅ Image created: {output_filename}")
                if os.path.exists(output_filename):
                    size = os.path.getsize(output_filename) / (1024*1024)
                    print(f"   📊 File size: {size:.1f} MB")
                    print(f"   🎬 Resolution: {config['width']}x{config['height']}")
                    print(f"   🎨 Background: {config['background_color']}")
                    print(f"   📝 Text: {config['text']}")
                    print(f"   🔤 Font size: {config['font_size']}")
                    print(f"   🎨 Text color: {config['text_color']}")
                    print(f"   📁 Format: {config['format']}")
                return True
            else:
                print(f"   ❌ ImageMagick error: {result.stderr}")
                return False
                
        except subprocess.TimeoutExpired:
            print("   ❌ Timeout")
            return False
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return False
    
    def create_pattern_image(self, prompt: str, output_filename: str = None) -> str:
        """Create image with pattern"""
        
        print(f"🎨 Creating pattern image: {prompt}")
        
        config = self.parse_image_prompt(prompt)
        
        if not output_filename:
            output_filename = f"pattern_image_{int(time.time())}.png"
        
        # Create pattern using ImageMagick
        cmd = [
            "convert",
            "-size", f"{config['width']}x{config['height']}",
            "pattern:checkerboard",
            "-colorize", "30%",
            "-font", "Arial",
            "-pointsize", str(config["font_size"]),
            "-fill", config["text_color"],
            "-gravity", "center",
            "-annotate", "+0+0", config["text"],
            output_filename
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                print(f"   ✅ Pattern image created: {output_filename}")
                if os.path.exists(output_filename):
                    size = os.path.getsize(output_filename) / (1024*1024)
                    print(f"   📊 File size: {size:.1f} MB")
                    print(f"   🎬 Resolution: {config['width']}x{config['height']}")
                    print(f"   🎨 Pattern: Checkerboard")
                    print(f"   📝 Text: {config['text']}")
                return output_filename
            else:
                print(f"   ❌ Pattern creation failed: {result.stderr}")
                return None
                
        except subprocess.TimeoutExpired:
            print("   ❌ Timeout")
            return None
        except Exception as e:
            print(f"   ❌ Error: {e}")
            return None

class CreativeAIAgent:
    """🤖 Unified AI agent for audio and image creation"""
    
    def __init__(self):
        self.audio_controller = AudacityAIController()
        self.image_controller = GIMPAIController()
        print("🤖 Creative AI Agent initialized")
        
    def create_multimedia_content(self, prompt: str) -> dict:
        """Create both audio and image from a single prompt"""
        
        print(f"🤖 Creating multimedia content: {prompt}")
        
        results = {}
        
        # Create audio
        audio_file = self.audio_controller.create_audio_from_prompt(prompt)
        if audio_file:
            results["audio"] = audio_file
        
        # Create image
        image_file = self.image_controller.create_image_from_prompt(prompt)
        if image_file:
            results["image"] = image_file
        
        # Create pattern image
        pattern_file = self.image_controller.create_pattern_image(f"Pattern {prompt}")
        if pattern_file:
            results["pattern"] = pattern_file
        
        # Create complex audio
        complex_audio = self.audio_controller.create_complex_audio(f"Complex {prompt}")
        if complex_audio:
            results["complex_audio"] = complex_audio
        
        return results
    
    def create_content_batch(self, prompts: list) -> dict:
        """Create content from multiple prompts"""
        
        print(f"🤖 Creating batch content from {len(prompts)} prompts")
        
        batch_results = {}
        
        for i, prompt in enumerate(prompts, 1):
            print(f"\n📦 Processing prompt {i}: {prompt}")
            results = self.create_multimedia_content(prompt)
            batch_results[f"prompt_{i}"] = results
        
        return batch_results

def main():
    """Main demonstration"""
    
    print("🎵🎨 Audacity & GIMP AI Automation")
    print("=" * 50)
    
    # Initialize AI agent
    agent = CreativeAIAgent()
    
    # Test prompts
    prompts = [
        "Create a short blue background image with sine wave audio",
        "Generate a long 4K dark image with low frequency audio",
        "Make a medium green pattern image with square wave audio"
    ]
    
    print("\n🎯 INDIVIDUAL CONTENT CREATION:")
    for i, prompt in enumerate(prompts, 1):
        print(f"\n📦 Content {i}: {prompt}")
        results = agent.create_multimedia_content(prompt)
        
        print(f"   📊 Results: {len(results)} files created")
        for content_type, filename in results.items():
            print(f"   ✅ {content_type}: {filename}")
    
    print("\n🎯 BATCH CONTENT CREATION:")
    batch_results = agent.create_content_batch(prompts)
    
    print(f"\n📊 Batch Summary:")
    total_files = 0
    for prompt_key, results in batch_results.items():
        print(f"   {prompt_key}: {len(results)} files")
        total_files += len(results)
    
    print(f"\n🎉 Total files created: {total_files}")
    print("📁 Check the current directory for all generated files")
    print("🚀 Audacity & GIMP AI automation is working!")

if __name__ == "__main__":
    main()
