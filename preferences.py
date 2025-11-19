import bpy
from bpy.props import StringProperty, BoolProperty
from bpy.types import AddonPreferences

class LLMAssistantPreferences(AddonPreferences):
    bl_idname = __name__.split('.')[0]

    api_key: StringProperty(
        name="Anthropic API Key",
        description="Your Anthropic API key for Claude",
        default="",
        subtype='PASSWORD',
    )

    model: StringProperty(
        name="Claude Model",
        description="Claude model to use (e.g., claude-3-5-sonnet-20241022, claude-3-opus-20240229, claude-3-5-haiku-20241022)",
        default="claude-3-5-sonnet-20241022",
    )
    
    skip_planning: BoolProperty(
        name="Skip Planning (Faster)",
        description="Skip planning step for faster generation. May reduce quality for complex requests.",
        default=True,  # Default to True for maximum speed
    )
    
    use_fast_planning: BoolProperty(
        name="Use Fast Model for Planning",
        description="Use Claude Haiku for planning (faster and cheaper). Code generation still uses your selected model.",
        default=True,
    )

    def draw(self, context):
        layout = self.layout
        layout.label(text="LLM Blender Assistant Settings")
        layout.prop(self, "api_key")
        layout.prop(self, "model")
        
        layout.separator()
        layout.label(text="Performance Options:")
        layout.prop(self, "use_fast_planning")
        layout.prop(self, "skip_planning")
        
        layout.separator()
        layout.label(text="Get your API key from: https://console.anthropic.com/")

def register():
    bpy.utils.register_class(LLMAssistantPreferences)

def unregister():
    bpy.utils.unregister_class(LLMAssistantPreferences)

