# Quick Start Guide

## Installation Steps

1. **Install httpx (and optionally h2) in Blender's Python:**
   ```bash
   # Find Blender's Python (example paths):
   # Windows: "C:\Program Files\Blender Foundation\Blender 3.6\3.6\python\bin\python.exe"
   # macOS: /Applications/Blender.app/Contents/Resources/3.6/python/bin/python3
   
   # Required:
   python -m pip install httpx
   
   # Optional (for HTTP/2 support - better performance):
   python -m pip install h2
   ```

   Or use Blender's built-in Python console:
   - Open Blender
   - Go to Scripting workspace
   - Open Python console
   - Run: `import subprocess; subprocess.check_call(['python', '-m', 'pip', 'install', 'httpx'])`
   - (Optional) Run: `import subprocess; subprocess.check_call(['python', '-m', 'pip', 'install', 'h2'])`

2. **Install the Addon:**
   - Edit → Preferences → Add-ons → Install...
   - Select the `blender_addon` folder
   - Enable "LLM Blender Assistant"

3. **Configure API Key:**
   - Preferences → Add-ons → LLM Blender Assistant
   - Enter your Anthropic API key
   - Get one at: https://console.anthropic.com/

## Usage

1. Open 3D Viewport
2. Press `N` to open sidebar (if closed)
3. Go to "LLM Assistant" tab
4. Type your prompt (e.g., "Create a red cube")
5. Click "Generate Model"
6. Wait for the agents to work their magic!

## Example Prompts

- "Create a simple cube with a red material"
- "Make a sphere with a glass material"
- "Create a torus with a metallic blue material"
- "Make a cylinder and add a subdivision surface modifier"
- "Create a simple house with walls, roof, and a door"

## Troubleshooting

**"httpx not installed"**: Install httpx in Blender's Python (see step 1). The addon will work without h2, but installing h2 enables HTTP/2 for better performance.

**"API key required"**: Set your API key in addon preferences

**Code execution errors**: Try rephrasing your prompt or breaking it into simpler steps

