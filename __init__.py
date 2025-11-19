bl_info = {
    "name": "LLM Blender Assistant",
    "author": "Blender MAA",
    "version": (1, 0, 0),
    "blender": (3, 0, 0),
    "location": "View3D > Sidebar > LLM Assistant",
    "description": "AI-powered Blender modeling assistant using Claude with multi-agent system",
    "category": "3D View",
}

import bpy
from . import operators
from . import ui_panel
from . import preferences

# Register all modules
modules = (
    preferences,
    operators,
    ui_panel,
)

def register():
    for module in modules:
        module.register()

def unregister():
    for module in reversed(modules):
        module.unregister()

if __name__ == "__main__":
    register()

