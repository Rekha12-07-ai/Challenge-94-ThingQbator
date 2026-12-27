Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.

... print("===== DAY 3: COMPUTER BASICS =====")
... 
... # Computer hardware
... hardware = {
...     "CPU": "Processes instructions",
...     "RAM": "Temporarily stores active data",
...     "SSD": "Stores data permanently",
...     "Monitor": "Displays visual output",
...     "Keyboard": "Accepts text input",
...     "Mouse": "Controls the pointer"
... }
... 
... print("\nCOMPUTER HARDWARE")
... 
... for component, function in hardware.items():
...     print(component, ":", function)
... 
... # Operating system
... import platform
... 
... print("\nOPERATING SYSTEM INFORMATION")
... print("System:", platform.system())
... print("Version:", platform.version())
... print("Machine:", platform.machine())
... 
... # File basics
... filename = "sample.txt"
... 
... with open(filename, "w") as file:
...     file.write("Welcome to ThingQbator Week 1!")
... 
... print("\nFile Created:", filename)
... 
... with open(filename, "r") as file:
...     content = file.read()
... 
... print("File Content:", content)
... 
... print("\nComputer basics exercise completed!")
