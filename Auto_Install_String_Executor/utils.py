import sys
import subprocess
import importlib.util
from importlib.abc import MetaPathFinder
import stdlib_list
import inspect


PACKAGE_MAPPING = {
    "PIL": "Pillow",
    "sklearn": "scikit-learn",
}
stdlib_modules = set(stdlib_list.stdlib_list("3.12"))
currently_in = set()

class AutoInstallImporter(MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        frame = inspect.stack()[1]
        caller_file = frame.filename
        if caller_file != __file__:
            return None

        if fullname in currently_in:
            return None
        

        if fullname in stdlib_modules:
            return None
        currently_in.add(fullname)
        if importlib.util.find_spec(fullname) is not None:
            return None

        package_name = PACKAGE_MAPPING.get(fullname, fullname)
        try:
            print(f"{fullname} not found. Installing '{package_name}'...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
            print(f"{fullname} installed successfully.")
        except subprocess.CalledProcessError:
            print(f"Could not install {package_name}, skipping...")
        finally:
            currently_in.remove(fullname)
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