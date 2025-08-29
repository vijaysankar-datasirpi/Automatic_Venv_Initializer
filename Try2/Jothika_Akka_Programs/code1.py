import subprocess
import sys
import os
from pathlib import Path

VENV_DIR = Path(".venv")

def ensure_venv():
    """Create virtual environment if missing, return path to python."""
    if not VENV_DIR.exists():
        print("Creating virtual environment...")
        subprocess.check_call([sys.executable, "-m", "venv", str(VENV_DIR)])
    if os.name == "nt":
        return str(VENV_DIR / "Scripts" / "python.exe")
    else:
        return str(VENV_DIR / "bin" / "python")

def install_missing_packages(code_str, venv_python):
    """Check for missing imports and install them in the venv."""
    import_lines = [line for line in code_str.splitlines()
                    if line.startswith("import") or line.startswith("from")]
    for line in import_lines:
        if line.startswith("import"):
            module_name = line.split()[1].split(".")[0]
        else:
            module_name = line.split()[1].split(".")[0]

        # Check if module exists inside the venv
        try:
            subprocess.check_call(
                [venv_python, "-c", f"import {module_name}"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
        except subprocess.CalledProcessError:
            print(f"Installing missing package in venv: {module_name}")
            subprocess.check_call([venv_python, "-m", "pip", "install", module_name])

def run_code_prod(code_str):
    """
    Prod-style: runs code in a subprocess using venv.
    Safer, isolated from main interpreter.
    """
    venv_python = ensure_venv()

    # ensure dependencies inside venv
    install_missing_packages(code_str, venv_python)

    # Run code in venv
    try:
        result = subprocess.run(
            [venv_python, "-c", code_str],
            capture_output=True,
            text=True,
            check=True
        )
        print("Output (STDOUT):", result.stdout)
        print("Errors (STDERR):", result.stderr)
    except subprocess.CalledProcessError as e:
        print("Code failed:", e.stderr)

# Example usage
code = """
import requests
resp = requests.get("https://api.github.com")
print("Status (PROD):", resp.status_code)
"""
run_code_prod(code)
