# Architecture Overview

## System Design

The LLM Blender Assistant uses a **two-agent architecture** with multi-threading to keep Blender responsive:

```
User Prompt
    ↓
[Planning Agent] → Analyzes & breaks down into steps
    ↓
[Code Generation Agent] → Generates Blender Python code
    ↓
[Code Execution] → Runs on Blender's main thread
    ↓
3D Model Created!
```

## Components

### 1. **Claude Client** (`claude_client.py`)
- Handles async HTTP requests to Anthropic's Claude API
- Uses `httpx` for async/await support
- Supports streaming (future enhancement)
- Error handling and timeout management

### 2. **Planning Agent** (`agents.py`)
- **Role**: Interprets user prompts and creates structured plans
- **Input**: Natural language prompt
- **Output**: JSON plan with steps, operations, and complexity
- **System Prompt**: Focused on breaking down 3D modeling tasks

### 3. **Code Generation Agent** (`agents.py`)
- **Role**: Generates executable Blender Python code
- **Input**: Plan from Planning Agent + original prompt + Blender context
- **Output**: Clean, executable Blender Python code
- **System Prompt**: Expert Blender API knowledge, code quality focus

### 4. **Operators** (`operators.py`)
- **LLM_ASSISTANT_OT_Generate**: Main operator that triggers generation
- **LLM_ASSISTANT_OT_Stop**: Stops ongoing generation
- **Async Processing**: Runs in background thread to keep Blender responsive
- **Code Execution**: Uses Blender's timer system to execute code on main thread

### 5. **UI Panel** (`ui_panel.py`)
- Sidebar panel in 3D Viewport
- Prompt input field
- Real-time status display
- Error messages and help text

### 6. **Preferences** (`preferences.py`)
- API key management
- Model selection
- Settings persistence

## Threading Model

```
Main Thread (Blender UI)
    ↓
User clicks "Generate"
    ↓
[Background Thread] → Async API calls (non-blocking)
    ↓
Code queued for execution
    ↓
[Blender Timer] → Executes code on main thread
    ↓
Model appears in viewport
```

### Why This Design?

1. **Non-blocking**: API calls don't freeze Blender
2. **Thread-safe**: Uses locks for shared state
3. **Main thread execution**: Blender's `bpy` API requires main thread
4. **Real-time updates**: Status updates visible to user

## Data Flow

1. User enters prompt in UI
2. Operator triggers async processing
3. Planning Agent calls Claude API (async)
4. Code Generation Agent calls Claude API (async)
5. Generated code queued in thread-safe variable
6. Blender timer picks up code and executes
7. Status updates shown in UI
8. Model appears in viewport

## Error Handling

- **API Errors**: Caught and displayed in UI
- **Code Execution Errors**: Full traceback shown
- **Missing Dependencies**: Clear error messages
- **Network Issues**: Timeout handling (5 minutes)

## Future Enhancements

- Streaming responses for real-time code generation
- Code preview before execution
- Undo/redo support
- Multiple model support
- Local model support (Ollama, etc.)
- Code history and editing
- Multi-step refinement

