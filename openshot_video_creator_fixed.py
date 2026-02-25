#!/usr/bin/env python3
"""
🎬 OpenShot Video Creator with AI Automation - FIXED VERSION
Create videos using OpenShot via Python automation
"""

import subprocess
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Any
import tempfile
import time
import os

class OpenShotVideoCreator:
    """🎬 AI-powered OpenShot video automation"""
    
    def __init__(self):
        self.openshot_executable = "/Applications/OpenShot Video Editor.app/Contents/MacOS/OpenShot Video Editor"
        self.project_file = None
        self.workspace = Path.home() / "openshot_projects"
        self.workspace.mkdir(exist_ok=True)
        self.temp_dir = Path(tempfile.mkdtemp())
        
    def create_video_project(self, project_name: str, config: Dict) -> str:
        """Create OpenShot project file (.osp)"""
        
        print(f"🎬 Creating OpenShot project: {project_name}")
        
        # Project configuration
        project_data = {
            "project_name": project_name,
            "width": config.get("width", 1920),
            "height": config.get("height", 1080),
            "fps": config.get("fps", 30),
            "duration": config.get("duration", 10),
            "background_color": config.get("background_color", "#000000")
        }
        
        # Create OpenShot project XML
        project_xml = self.generate_project_xml(project_data)
        
        # Save project file
        project_file = self.workspace / f"{project_name}.osp"
        with open(project_file, 'w') as f:
            f.write(project_xml)
        
        self.project_file = project_file
        print(f"   ✅ Project created: {project_file}")
        
        return str(project_file)
    
    def generate_project_xml(self, project_data: Dict) -> str:
        """Generate OpenShot project XML structure"""
        
        # Create root element
        root = ET.Element("openshot-project")
        root.set("version", "2.6.1")
        root.set("appversion", "2.6.1")
        
        # Project info
        info = ET.SubElement(root, "info")
        ET.SubElement(info, "title").text = project_data["project_name"]
        ET.SubElement(info, "description").text = "AI-generated video project"
        ET.SubElement(info, "author").text = "AI Agent"
        
        # Settings
        settings = ET.SubElement(root, "settings")
        ET.SubElement(settings, "width").text = str(project_data["width"])
        ET.SubElement(settings, "height").text = str(project_data["height"])
        ET.SubElement(settings, "fps").text = str(project_data["fps"])
        ET.SubElement(settings, "duration").text = str(project_data["duration"])
        
        # Layers
        layers = ET.SubElement(root, "layers")
        
        # Add background layer
        layer = ET.SubElement(layers, "layer")
        ET.SubElement(layer, "id").text = "1"
        ET.SubElement(layer, "name").text = "Background"
        ET.SubElement(layer, "color").text = project_data["background_color"]
        
        # Add text layer
        text_layer = ET.SubElement(layers, "layer")
        ET.SubElement(text_layer, "id").text = "2"
        ET.SubElement(text_layer, "name").text = "Title Text"
        ET.SubElement(text_layer, "text").text = project_data.get("title", "AI Generated Video")
        ET.SubElement(text_layer, "font_size").text = "72"
        ET.SubElement(text_layer, "color").text = "#FFFFFF"
        
        # Timeline
        timeline = ET.SubElement(root, "timeline")
        
        # Add clips
        clips = ET.SubElement(timeline, "clips")
        
        # Background clip
        bg_clip = ET.SubElement(clips, "clip")
        ET.SubElement(bg_clip, "id").text = "bg_1"
        ET.SubElement(bg_clip, "layer").text = "1"
        ET.SubElement(bg_clip, "start").text = "0"
        ET.SubElement(bg_clip, "end").text = str(project_data["duration"])
        ET.SubElement(bg_clip, "color").text = project_data["background_color"]
        
        # Title clip
        title_clip = ET.SubElement(clips, "clip")
        ET.SubElement(title_clip, "id").text = "title_1"
        ET.SubElement(title_clip, "layer").text = "2"
        ET.SubElement(title_clip, "start").text = "0"
        ET.SubElement(title_clip, "end").text = "5"
        ET.SubElement(title_clip, "text").text = project_data.get("title", "AI Generated Video")
        
        # Effects
        effects = ET.SubElement(root, "effects")
        
        # Add fade in effect
        fade_in = ET.SubElement(effects, "effect")
        ET.SubElement(fade_in, "id").text = "fade_in_1"
        ET.SubElement(fade_in, "type").text = "FadeIn"
        ET.SubElement(fade_in, "clip_id").text = "title_1"
        ET.SubElement(fade_in, "duration").text = "1"
        
        # Add fade out effect
        fade_out = ET.SubElement(effects, "effect")
        ET.SubElement(fade_out, "id").text = "fade_out_1"
        ET.SubElement(fade_out, "type").text = "FadeOut"
        ET.SubElement(fade_out, "clip_id").text = "title_1"
        ET.SubElement(fade_out, "duration").text = "1"
        ET.SubElement(fade_out, "start").text = str(project_data["duration"] - 1)
        
        # Export settings
        export = ET.SubElement(root, "export")
        ET.SubElement(export, "format").text = "mp4"
        ET.SubElement(export, "codec").text = "libx264"
        ET.SubElement(export, "quality").text = "high"
        ET.SubElement(export, "resolution").text = f"{project_data['width']}x{project_data['height']}"
        
        return ET.tostring(root, encoding='unicode', method='xml')
    
    def add_media_clip(self, media_path: str, start_time: float, duration: float, layer: int = 1):
        """Add media clip to project"""
        
        if not self.project_file:
            print("❌ No project file created yet")
            return False
        
        print(f"📹 Adding media clip: {media_path}")
        
        # Read existing project
        tree = ET.parse(self.project_file)
        root = tree.getroot()
        
        # Find clips section
        clips = root.find("timeline/clips")
        
        # Create new clip
        clip = ET.SubElement(clips, "clip")
        clip_id = f"media_{len(clips)}"
        ET.SubElement(clip, "id").text = clip_id
        ET.SubElement(clip, "layer").text = str(layer)
        ET.SubElement(clip, "start").text = str(start_time)
        ET.SubElement(clip, "end").text = str(start_time + duration)
        ET.SubElement(clip, "file").text = media_path
        ET.SubElement(clip, "type").text = "video"
        
        # Save updated project
        tree.write(self.project_file, encoding='unicode', xml_declaration=True)
        
        print(f"   ✅ Media clip added: {clip_id}")
        return clip_id
    
    def add_text_clip(self, text: str, start_time: float, duration: float, 
                     font_size: int = 48, color: str = "#FFFFFF", layer: int = 2):
        """Add text clip to project"""
        
        if not self.project_file:
            print("❌ No project file created yet")
            return False
        
        print(f"📝 Adding text clip: {text}")
        
        # Read existing project
        tree = ET.parse(self.project_file)
        root = tree.getroot()
        
        # Find clips section
        clips = root.find("timeline/clips")
        
        # Create new text clip
        clip = ET.SubElement(clips, "clip")
        clip_id = f"text_{len(clips)}"
        ET.SubElement(clip, "id").text = clip_id
        ET.SubElement(clip, "layer").text = str(layer)
        ET.SubElement(clip, "start").text = str(start_time)
        ET.SubElement(clip, "end").text = str(start_time + duration)
        ET.SubElement(clip, "text").text = text
        ET.SubElement(clip, "font_size").text = str(font_size)
        ET.SubElement(clip, "color").text = color
        ET.SubElement(clip, "type").text = "text"
        
        # Save updated project
        tree.write(self.project_file, encoding='unicode', xml_declaration=True)
        
        print(f"   ✅ Text clip added: {clip_id}")
        return clip_id
    
    def export_video_ffmpeg(self, output_path: str, config: Dict):
        """Export video using FFmpeg directly (more reliable)"""
        
        print(f"🎬 Exporting video with FFmpeg: {output_path}")
        
        # Use the temp directory from the instance
        bg_path = self.temp_dir / "background.png"
        
        if not bg_path.exists():
            print(f"   ❌ Background file not found: {bg_path}")
            return False
        
        # Create video from background image and text overlays
        cmd = [
            "ffmpeg", "-y",
            "-loop", "1",
            "-i", str(bg_path),
            "-t", str(config["duration"]),
            "-vf", self.generate_ffmpeg_filter_complex(config),
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "23",
            "-pix_fmt", "yuv420p",
            output_path
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                print(f"   ✅ Video exported: {output_path}")
                return True
            else:
                print(f"   ❌ Export failed: {result.stderr}")
                return False
                
        except subprocess.TimeoutExpired:
            print("   ❌ Export timeout")
            return False
        except Exception as e:
            print(f"   ❌ Export error: {e}")
            return False
    
    def generate_ffmpeg_filter_complex(self, config: Dict) -> str:
        """Generate FFmpeg filter complex for text overlays"""
        
        filters = []
        
        # Add title text
        filters.append(f"drawtext=text='{config.get('title', 'AI Video')}:fontfile=/System/Library/Fonts/Arial.ttf:fontsize=72:fontcolor=white:x=(w-text_w)/2:y=h*0.2:enable='between(t,0,3)'")
        
        # Add subtitle
        filters.append("drawtext=text='Created with AI Automation':fontfile=/System/Library/Fonts/Arial.ttf:fontsize=36:fontcolor=gray:x=(w-text_w)/2:y=h*0.4:enable='between(t,3,6)'")
        
        # Add ending text
        filters.append("drawtext=text='Thank You!':fontfile=/System/Library/Fonts/Arial.ttf:fontsize=48:fontcolor=white:x=(w-text_w)/2:y=h*0.7:enable='between(t,8,10)'")
        
        return ",".join(filters)
    
    def preview_project(self):
        """Open project in OpenShot GUI for preview"""
        
        if not self.project_file:
            print("❌ No project file created yet")
            return False
        
        print(f"👁️  Opening project in OpenShot GUI...")
        
        cmd = ["open", "-a", "OpenShot Video Editor", str(self.project_file)]
        
        try:
            subprocess.run(cmd, check=True)
            print("   ✅ OpenShot opened with project")
            return True
        except Exception as e:
            print(f"   ❌ Failed to open OpenShot: {e}")
            return False

class AIVideoCreator:
    """🤖 AI-powered video creation assistant"""
    
    def __init__(self):
        self.openshot = OpenShotVideoCreator()
        self.temp_dir = Path(tempfile.mkdtemp())
        
    def create_ai_video(self, prompt: str, output_path: str = None) -> str:
        """Create video from AI prompt"""
        
        print(f"🤖 Creating AI video from prompt: {prompt}")
        
        # Parse prompt for video elements
        video_config = self.parse_prompt(prompt)
        
        # Create project
        project_name = f"ai_video_{int(time.time())}"
        project_file = self.openshot.create_video_project(project_name, video_config)
        
        # Generate content based on prompt
        self.generate_video_content(video_config)
        
        # Add clips to timeline
        self.build_timeline(video_config)
        
        # Export video using FFmpeg (more reliable)
        if not output_path:
            output_path = f"{project_name}.mp4"
        
        success = self.openshot.export_video_ffmpeg(output_path, video_config)
        
        if success:
            print(f"🎉 AI video created: {output_path}")
            return str(output_path)
        else:
            print("❌ Failed to create AI video")
            return None
    
    def parse_prompt(self, prompt: str) -> Dict:
        """Parse AI prompt to extract video configuration"""
        
        config = {
            "width": 1920,
            "height": 1080,
            "fps": 30,
            "duration": 10,
            "background_color": "#000000",
            "title": "AI Generated Video"
        }
        
        # Extract keywords from prompt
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
        if "dark" in prompt_lower or "black" in prompt_lower:
            config["background_color"] = "#000000"
        elif "light" in prompt_lower or "white" in prompt_lower:
            config["background_color"] = "#FFFFFF"
        elif "blue" in prompt_lower:
            config["background_color"] = "#0000FF"
        elif "green" in prompt_lower:
            config["background_color"] = "#00FF00"
        elif "red" in prompt_lower:
            config["background_color"] = "#FF0000"
        
        # Title
        words = prompt.split()[:5]  # First 5 words
        config["title"] = " ".join(words).title()
        
        return config
    
    def generate_video_content(self, config: Dict):
        """Generate video content based on configuration"""
        
        print("🎨 Generating video content...")
        
        # Generate background image using FFmpeg
        bg_cmd = [
            "ffmpeg", "-y",
            "-f", "lavfi",
            "-i", f"color={config['background_color']}:size={config['width']}x{config['height']}:duration={config['duration']}",
            "-frames:v", "1",
            str(self.temp_dir / "background.png")
        ]
        
        try:
            subprocess.run(bg_cmd, capture_output=True, check=True)
            print(f"   ✅ Background generated: {self.temp_dir / 'background.png'}")
            # Verify file exists
            if (self.temp_dir / "background.png").exists():
                print(f"   📁 Background file confirmed: {(self.temp_dir / 'background.png').stat().st_size} bytes")
            else:
                print(f"   ❌ Background file not found after generation")
        except subprocess.CalledProcessError as e:
            print(f"   ❌ Background generation failed: {e}")
    
    def build_timeline(self, config: Dict):
        """Build video timeline with clips"""
        
        print("📝 Building timeline...")
        
        # Add background
        self.openshot.add_media_clip(
            str(self.temp_dir / "background.png"),
            start_time=0,
            duration=config["duration"],
            layer=1
        )
        
        # Add title
        self.openshot.add_text_clip(
            text=config["title"],
            start_time=0,
            duration=3,
            font_size=72,
            color="#FFFFFF",
            layer=2
        )
        
        # Add subtitle
        self.openshot.add_text_clip(
            text="Created with AI Automation",
            start_time=3,
            duration=3,
            font_size=36,
            color="#CCCCCC",
            layer=2
        )
        
        # Add ending text
        self.openshot.add_text_clip(
            text="Thank You!",
            start_time=config["duration"] - 2,
            duration=2,
            font_size=48,
            color="#FFFFFF",
            layer=2
        )
        
        print("   ✅ Timeline built")

# Example usage
def main():
    """Main demonstration"""
    
    print("🎬 OpenShot AI Video Creator - FIXED VERSION")
    print("=" * 50)
    
    # Create AI video creator
    ai_creator = AIVideoCreator()
    
    # Example prompts
    prompts = [
        "Create a short blue background video with title Welcome to AI",
        "Generate a long 4K dark video about technology",
        "Make a medium green video with title Creative Automation"
    ]
    
    for i, prompt in enumerate(prompts):
        print(f"\n🎯 Video {i+1}: {prompt}")
        
        # Create video
        output_path = f"ai_video_{i+1}.mp4"
        result = ai_creator.create_ai_video(prompt, output_path)
        
        if result:
            print(f"   ✅ Success: {result}")
            # Check if file exists and get size
            if os.path.exists(result):
                size = os.path.getsize(result) / (1024*1024)  # MB
                print(f"   📊 File size: {size:.1f} MB")
        else:
            print(f"   ❌ Failed")
    
    # Optional: Open last project in GUI
    print("\n👁️  Opening last project in OpenShot GUI...")
    ai_creator.openshot.preview_project()

if __name__ == "__main__":
    main()
