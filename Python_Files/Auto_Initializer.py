import sys
import subprocess
from importlib.machinery import PathFinder

PIP_NAME_MAP = {
    "rest_framework": "djangorestframework",
    "cv2": "opencv-python",
    "PIL": "Pillow",
    "yaml": "PyYAML",
    "bs4": "beautifulsoup4",
    "sklearn": "scikit-learn",
    "skimage": "scikit-image",
    "Crypto": "pycryptodome",
    "kafka": "kafka-python",
    "confluent_kafka": "confluent-kafka",
    "pydantic_core": "pydantic-core"
}

class AutoInstallImporter:
    def find_spec(self, fullname, path=None, target=None):
        spec = PathFinder.find_spec(fullname, path, target)
        if spec is not None:
            return spec

        pkg_to_install = PIP_NAME_MAP.get(fullname, fullname)
        print(f"{fullname} not found. Installing '{pkg_to_install}' into this venv...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "uninstall", pkg_to_install])
        except Exception as e:
            print(f"❌ Failed to install {pkg_to_install}:\n{e}")
            return None

        return PathFinder.find_spec(fullname, path, target)

def install_auto_importer():
    if not any(isinstance(f, AutoInstallImporter) for f in sys.meta_path):
        sys.meta_path.insert(0, AutoInstallImporter())
