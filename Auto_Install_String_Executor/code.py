from utils import custom_print
import builtins

code = """
import requests
import numpy
resp = requests.get("https://api.github.com")

print("Status (PROD):", resp.status_code)
"""


builtins.print = custom_print
print(code)