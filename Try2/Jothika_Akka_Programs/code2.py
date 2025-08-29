import subprocess
import sys
import importlib
import traceback
import os
from pathlib import Path

VENV_DIR = Path(".venv")

def ensure_venv():
    """Create venv if it doesn't exist and return its python executable."""
    if not VENV_DIR.exists():
        print("Creating virtual environment...")
        subprocess.check_call([sys.executable, "-m", "venv", str(VENV_DIR)])
    # point to venv python
    if os.name == "nt":
        return str(VENV_DIR / "Scripts" / "python.exe")
    else:
        return str(VENV_DIR / "bin" / "python")

def run_code_with_auto_install(code_str):
    """
    Run Python code from a string inside a venv.
    Automatically installs any missing packages.
    """
    venv_python = ensure_venv()

    # Extract imports
    import_lines = [line for line in code_str.splitlines() if line.startswith("import") or line.startswith("from")]

    for line in import_lines:
        try:
            if line.startswith("import"):
                module_name = line.split()[1].split(".")[0]
            elif line.startswith("from"):
                module_name = line.split()[1].split(".")[0]
            importlib.import_module(module_name)
        except ImportError:
            print(f"Installing missing package in venv: {module_name}")
            subprocess.check_call([venv_python, "-m", "pip", "install", module_name])

    # Run code inside this process, so imports work
    try:
        local_vars = {}
        exec(code_str, {}, local_vars)
        return local_vars
    except Exception:
        print("Error running code:")
        traceback.print_exc()
        return None

# Example usage
code_string = """
import requests
response = requests.get('https://api.github.com')
status = response.status_code
"""
result = run_code_with_auto_install(code_string)
print(result.get("status"))