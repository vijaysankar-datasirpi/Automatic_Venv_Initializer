import sys
import subprocess
import importlib
from importlib.abc import MetaPathFinder
import inspect


PACKAGE_MAPPING = {
    "PIL": "Pillow",
    "sklearn": "scikit-learn",
}

class AutoInstallImporter(MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        frame = inspect.stack()[1]
        caller_file = frame.filename
        if caller_file != __file__:
            return None
        try:
            importlib.import_module(fullname)
            return None
        except ImportError:
            package_name = PACKAGE_MAPPING.get(fullname, fullname)
            subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        return None
    
def ensure_venv():
    if sys.prefix == sys.base_prefix:
        subprocess.check_call([sys.executable, "-m", "venv", "venv"])
        print("venv created")
        sys.exit()

sys.meta_path.insert(0, AutoInstallImporter())
original_print = print
def custom_print(obj, *args, **kwargs):
    if isinstance(obj, str) and "import" in obj:
        ensure_venv()
        local_vars = {}
        exec(obj, globals(), local_vars)
    else:
        original_print(obj, *args, **kwargs)