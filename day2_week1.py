Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
... print("===== DAY 2: TOOLS AND LAB SAFETY =====")
... 
... tools = [
...     "Python",
...     "Visual Studio Code",
...     "Windows Terminal",
...     "File Explorer",
...     "Git"
... ]
... 
... print("\nAPPROVED DEVELOPMENT TOOLS")
... 
... for tool in tools:
...     print("-", tool)
... 
... safety_rules = [
...     "Keep the computer and workspace clean.",
...     "Do not touch electrical connections with wet hands.",
...     "Do not install unknown software.",
...     "Do not share passwords or personal information.",
...     "Save important files regularly.",
...     "Shut down the system safely.",
...     "Follow instructor instructions during lab activities."
... ]
... 
... print("\nLAB SAFETY RULES")
... 
... for i, rule in enumerate(safety_rules, start=1):
...     print(i, ".", rule)
... 
... print("\nTool and safety review completed!")
