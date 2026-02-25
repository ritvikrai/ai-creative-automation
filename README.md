# 🤖 AI Creative Automation Suite

> **Complete AI-powered creative automation system using open-source tools**

## 🚀 Features

- **🎬 Video Generation**: FFmpeg-powered video creation with natural language prompts
- **🎵 Audio Generation**: Multi-waveform audio synthesis (sine, square, sawtooth, noise)
- **🎨 Image Generation**: ImageMagick-powered graphics with patterns and colors
- **🤖 Natural Language Processing**: Parse creative requirements from text prompts
- **📦 Batch Processing**: Generate multiple content pieces simultaneously
- **🔧 Open-Source Integration**: Automate OpenShot, Audacity, GIMP, FFmpeg

## 🛠️ Installation

### **System Dependencies**
```bash
# macOS
brew install ffmpeg imagemagick

# Linux/Ubuntu
sudo apt update
sudo apt install ffmpeg imagemagick python3 python3-pip

# Windows (manual download)
# 1. Download FFmpeg from https://ffmpeg.org/download.html
# 2. Download ImageMagick from https://imagemagick.org/script/download.php
```

### **Python Dependencies**
```bash
pip install -r requirements.txt
```

### **Requirements.txt**
```txt
numpy>=1.21.0
opencv-python>=4.5.0
Pillow>=8.0.0
librosa>=0.8.0
soundfile>=0.10.0
matplotlib>=3.3.0
requests>=2.25.0
pathlib2>=2.3.0
```

## 🎯 Quick Start

### **1. Video Creation**
```bash
python3 working_ai_video_creator.py
```
*Creates videos from natural language prompts*

### **2. Audio & Image Creation**
```bash
python3 audacity_gimp_automation.py
```
*Generates audio and images from prompts*

### **3. Complete Setup**
```bash
python3 open_source_ai_automation_setup.py
```
*Installs and configures all creative tools*

## 📁 File Descriptions

### **Core Automation Scripts**
- **`working_ai_video_creator.py`** - Main video automation (WORKING)
- **`audacity_gimp_automation.py`** - Audio & image automation (WORKING)
- **`simple_ai_video_creator.py`** - Simple video generation
- **`open_source_ai_automation_setup.py`** - Complete setup system

### **Advanced Scripts**
- **`crazy_ai_creative_suite.py`** - Ultimate AI creative suite
- **`openshot_video_creator.py`** - OpenShot integration
- **`openshot_video_creator_fixed.py`** - Fixed OpenShot version

## 🎨 Usage Examples

### **Video Generation**
```python
from working_ai_video_creator import WorkingAIVideoCreator

creator = WorkingAIVideoCreator()

# Create video from natural language
video_path = creator.create_video_from_prompt(
    "Create a short blue background video with title Welcome to AI"
)
print(f"Video created: {video_path}")
```

### **Audio Generation**
```python
from audacity_gimp_automation import AudacityAIController

audio_controller = AudacityAIController()

# Generate audio from prompt
audio_path = audio_controller.create_audio_from_prompt(
    "Create a short sine wave audio"
)
print(f"Audio created: {audio_path}")
```

### **Image Generation**
```python
from audacity_gimp_automation import GIMPAIController

image_controller = GIMPAIController()

# Generate image from prompt
image_path = image_controller.create_image_from_prompt(
    "Create a blue background image with text"
)
print(f"Image created: {image_path}")
```

### **Batch Processing**
```python
from audacity_gimp_automation import CreativeAIAgent

agent = CreativeAIAgent()

# Process multiple prompts
prompts = [
    "Create a short blue background video",
    "Generate a long 4K dark video",
    "Make a medium green pattern video"
]

results = agent.create_content_batch(prompts)
print(f"Created {len(results)} batches of content")
```

## 🎯 Supported Prompts

### **Video Prompts**
- **Duration**: "short" (5s), "long" (30s), "minute" (60s)
- **Resolution**: "4k" (3840x2160), "720" (1280x720)
- **Colors**: "blue", "green", "red", "dark", "light"
- **Examples**:
  - "Create a short blue background video"
  - "Generate a long 4K dark video"
  - "Make a medium green video"

### **Audio Prompts**
- **Duration**: "short" (3s), "long" (30s), "minute" (60s)
- **Frequency**: "low" (220Hz), "high" (880Hz), "deep" (110Hz)
- **Waveforms**: "sine", "square", "sawtooth", "triangle", "noise"
- **Volume**: "loud" (80%), "quiet" (30%)
- **Examples**:
  - "Create a short sine wave audio"
  - "Generate a long low frequency audio"
  - "Make a medium square wave audio"

### **Image Prompts**
- **Resolution**: "4k" (3840x2160), "720" (1280x720), "small" (640x480), "square" (1080x1080)
- **Colors**: "blue", "green", "red", "white", "black", "yellow", "purple", "orange"
- **Font Size**: "large" (120px), "small" (36px)
- **Format**: "png", "jpg", "gif"
- **Examples**:
  - "Create a blue background image"
  - "Generate a 4K dark image"
  - "Make a small green pattern image"

## 📊 Generated Content

### **Video Capabilities**
- **Formats**: MP4, AVI, MOV
- **Resolutions**: 720p, 1080p, 4K
- **Durations**: 3s to 60s
- **Backgrounds**: Solid colors, animated patterns
- **Text Overlays**: Multiple text layers with timing

### **Audio Capabilities**
- **Formats**: WAV, MP3, FLAC
- **Waveforms**: Sine, square, sawtooth, triangle, noise
- **Frequencies**: 110Hz to 880Hz
- **Channels**: Mono, stereo
- **Complex Mixing**: Multiple frequencies combined

### **Image Capabilities**
- **Formats**: PNG, JPG, GIF
- **Resolutions**: 640x480 to 3840x2160
- **Backgrounds**: Solid colors, patterns
- **Text**: Custom fonts, sizes, colors
- **Patterns**: Checkerboard, geometric designs

## 🧪 Testing

### **Run Tests**
```bash
# Test video creation
python3 -c "
from working_ai_video_creator import WorkingAIVideoCreator
creator = WorkingAIVideoCreator()
result = creator.create_video_from_prompt('Create a short blue video')
print('Video test:', 'PASS' if result else 'FAIL')
"

# Test audio creation
python3 -c "
from audacity_gimp_automation import AudacityAIController
audio = AudacityAIController()
result = audio.create_audio_from_prompt('Create a short sine wave audio')
print('Audio test:', 'PASS' if result else 'FAIL')
"

# Test image creation
python3 -c "
from audacity_gimp_automation import GIMPAIController
image = GIMPAIController()
result = image.create_image_from_prompt('Create a blue image')
print('Image test:', 'PASS' if result else 'FAIL')
"
```

### **Integration Test**
```bash
python3 audacity_gimp_automation.py
```
*Runs complete multimedia generation test*

## 🔧 Configuration

### **Environment Variables**
```bash
export FFMPEG_PATH="/usr/bin/ffmpeg"
export IMAGEMAGICK_PATH="/usr/bin/convert"
export OUTPUT_DIR="./generated_content"
export LOG_LEVEL="INFO"
```

### **Custom Settings**
```python
# Custom configuration
config = {
    "width": 1920,
    "height": 1080,
    "duration": 10,
    "fps": 30,
    "quality": "high"
}
```

## 🚀 Deployment

### **Docker**
```dockerfile
FROM python:3.9-slim

# Install system dependencies
RUN apt-get update && apt-get install -y ffmpeg imagemagick

# Set working directory
WORKDIR /app

# Copy files
COPY . .

# Install Python dependencies
RUN pip install -r requirements.txt

# Run application
CMD ["python3", "working_ai_video_creator.py"]
```

### **Cloud Functions**
```python
# Example for AWS Lambda
def lambda_handler(event, context):
    prompt = event.get('prompt', 'Create a blue video')
    creator = WorkingAIVideoCreator()
    result = creator.create_video_from_prompt(prompt)
    return {'video_path': result}
```

## 🤝 Contributing

### **Development Setup**
```bash
# Clone repository
git clone https://github.com/yourusername/ai-creative-automation.git
cd ai-creative-automation

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python3 -m pytest
```

### **Code Style**
- Follow PEP 8 guidelines
- Use type hints where appropriate
- Add docstrings to all functions
- Include error handling

### **Pull Request Process**
1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Submit pull request with description

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **FFmpeg** - Video/audio processing
- **ImageMagick** - Image manipulation
- **OpenShot** - Video editing
- **Audacity** - Audio editing
- **GIMP** - Image editing
- **OpenAI** - AI research and tools

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/ai-creative-automation/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/ai-creative-automation/discussions)
- **Documentation**: [Wiki](https://github.com/yourusername/ai-creative-automation/wiki)

---

**🚀 Create amazing content with AI automation!**
