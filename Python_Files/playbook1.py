from Auto_Initializer import install_auto_importer
install_auto_importer()

import requests
import numpy as np

print(requests.get("https://httpbin.org/ip").json())
print(np.arange(5))