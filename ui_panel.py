"""
UI Panel for LLM Assistant
"""
import bpy
from bpy.props import StringProperty
from bpy.types import Panel
from .operators import get_status

class LLM_ASSISTANT_PT_Panel(Panel):
    """Main panel for LLM Assistant"""
    bl_label = "LLM Blender Assistant"
    bl_idname = "LLM_ASSISTANT_PT_Panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "LLM Assistant"
    
    def draw(self, context):
        layout = self.layout
        
        # Check if httpx is available
        try:
            import httpx
        except ImportError:
            box = layout.box()
            box.label(text="⚠ httpx Not Installed", icon='ERROR')
            box.label(text="httpx is required for this addon")
            box.label(text="Install it in Blender's Python:")
            box.label(text="See README.md for instructions")
            return
        
        # Check if API key is set
        prefs = context.preferences.addons[__name__.split('.')[0]].preferences
        if not prefs.api_key:
            box = layout.box()
            box.label(text="⚠ API Key Required", icon='ERROR')
            box.label(text="Set your Anthropic API key")
            box.label(text="in Addon Preferences")
            box.operator("preferences.addon_show", text="Open Preferences").module = __name__.split('.')[0]
            return
        
        # Prompt input
        box = layout.box()
        box.label(text="Enter Your Prompt:")
        
        # Use text area for prompt
        row = box.row()
        row.scale_y = 2.0
        row.prop(context.scene, "llm_assistant_prompt", text="", expand=True)
        
        # Generate button
        row = layout.row()
        row.scale_y = 1.5
        op = row.operator("llm_assistant.generate", text="Generate Model", icon='PLAY')
        op.prompt = context.scene.llm_assistant_prompt
        
        # Status display
        status = get_status()
        status_box = layout.box()
        
        if status["status"] == "idle":
            status_box.label(text="Ready", icon='CHECKMARK')
        elif status["status"] == "planning":
            status_box.label(text="Planning...", icon='TIME')
            status_box.label(text=status["message"])
        elif status["status"] == "generating":
            status_box.label(text="Generating Code...", icon='SCRIPT')
            status_box.label(text=status["message"])
        elif status["status"] == "executing":
            status_box.label(text="Executing...", icon='PLAY')
            status_box.label(text=status["message"])
        elif status["status"] == "complete":
            status_box.label(text="Complete!", icon='CHECKMARK')
            if status["message"]:
                for line in status["message"].split('\n'):
                    if line.strip():
                        status_box.label(text=line)
        elif status["status"] == "error":
            status_box.label(text="Error", icon='ERROR')
            if status["message"]:
                for line in status["message"].split('\n'):
                    if line.strip():
                        status_box.label(text=line)
        
        # Stop button (if processing)
        if status["status"] in ["planning", "generating", "executing"]:
            row = layout.row()
            row.operator("llm_assistant.stop", text="Stop", icon='X')
        
        # Info section
        layout.separator()
        info_box = layout.box()
        info_box.label(text="How it works:")
        info_box.label(text="1. Planning Agent analyzes your prompt")
        info_box.label(text="2. Code Agent generates Blender Python")
        info_box.label(text="3. Code is executed automatically")

def register():
    # Register scene property for prompt
    bpy.types.Scene.llm_assistant_prompt = StringProperty(
        name="Prompt",
        description="Describe what you want to create",
        default="Create a simple cube with a red material",
    )
    
    bpy.utils.register_class(LLM_ASSISTANT_PT_Panel)

def unregister():
    bpy.utils.unregister_class(LLM_ASSISTANT_PT_Panel)
    del bpy.types.Scene.llm_assistant_prompt

