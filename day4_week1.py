Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
... import os
... 
... print("===== DAY 4: FILE NAVIGATION =====")
... 
... # Display current directory
... print("\n1. CURRENT DIRECTORY")
... print(os.getcwd())
... 
... # Display files and folders
... print("\n2. FILES AND FOLDERS")
... for item in os.listdir():
...     print(item)
... 
... # Create a new directory
... folder_name = "ThingQbator_Practice"
... 
... if not os.path.exists(folder_name):
...     os.mkdir(folder_name)
...     print("\nFolder created:", folder_name)
... else:
...     print("\nFolder already exists:", folder_name)
... 
... # Create a file inside the folder
... file_path = os.path.join(folder_name, "practice.txt")
... 
... with open(file_path, "w") as file:
...     file.write("Learning command line and file navigation.")
... 
... print("\nFile created:", file_path)
... 
... # Check if file exists
... if os.path.exists(file_path):
...     print("File verification: Successful")
... 
... print("\nDay 4 exercise completed!")
