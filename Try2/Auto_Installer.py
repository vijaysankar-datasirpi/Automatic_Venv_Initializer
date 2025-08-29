import importlib
import subprocess
import sys

def import_or_install(module_name, package_name=None):
    package_name = package_name or module_name
    try:
        return importlib.import_module(module_name)
    except ImportError:
        print(f"{module_name} not found./n Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        return importlib.import_module(module_name)


requests = import_or_install("requests")