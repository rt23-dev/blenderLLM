"""
Helper script to install httpx (and optionally h2) in Blender's Python environment
Run this from Blender's Python console or as a script
"""
import subprocess
import sys

def install_httpx(include_h2=True):
    """Install httpx and optionally h2 using pip"""
    try:
        packages = ["httpx"]
        if include_h2:
            packages.append("h2")
        
        subprocess.check_call([sys.executable, "-m", "pip", "install"] + packages)
        if include_h2:
            print("✓ httpx and h2 installed successfully!")
        else:
            print("✓ httpx installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing dependencies: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("Installing httpx (and h2) for LLM Blender Assistant...")
    print("Note: h2 is optional but recommended for HTTP/2 support")
    success = install_httpx(include_h2=True)
    if success:
        print("\nYou can now use the LLM Blender Assistant addon!")
        print("Note: The addon will work without h2, but h2 enables HTTP/2 for better performance.")
    else:
        print("\nInstallation failed. Please install dependencies manually:")
        print(f"  {sys.executable} -m pip install httpx")
        print(f"  {sys.executable} -m pip install h2  # Optional, for HTTP/2 support")

