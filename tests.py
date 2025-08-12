from functions.get_files_info import *
from functions.get_file_content import *
from functions.write_file import *
from functions.run_python import *
from calculator import *
print (f'{run_python_file("calculator", "main.py")}')
print ("--------------------------------------------------------")
print (f'{run_python_file("calculator", "main.py", ["3 + 5"])}')
print ("--------------------------------------------------------")
print (f'{run_python_file("calculator", "tests.py")}')
print ("--------------------------------------------------------")
print (f'{run_python_file("calculator", "../main.py")}')
print ("--------------------------------------------------------")
print (f'{run_python_file("calculator", "nonexistent.py")}')
print ("--------------------------------------------------------")
