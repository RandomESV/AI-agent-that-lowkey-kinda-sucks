import sys
import os
from google import genai
from google.genai import types
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                 type=types.Type.STRING,
                 description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
   ),
)
def get_files_info(working_directory, directory="."):
	try:
		path = os.path.join(working_directory, directory)
		abs_path = os.path.abspath(path)
		if not abs_path.startswith(os.path.abspath(working_directory)):
			raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
		elif not os.path.isdir(abs_path):
			raise Exception(f'Error: "{directory}" is not a directory')

		contents = []
		for name in os.listdir(abs_path):
			entry_path = os.path.join(abs_path, name)
			contents.append(f"- {name}: file_size={os.path.getsize(entry_path)}, is_dir={os.path.isdir(entry_path)}")
		results = "\n".join(contents)
		return results
	except Exception as e:
		print (f"{e}")
