import os
from google import genai
from google.genai import types
schema_write_file = types.FunctionDeclaration(
        name="write_file",
        description="Write or overwrite text within a python file.",
        parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                        "file_path": types.Schema(
                                type=types.Type.STRING,
                                description="The relative path to the file that will be written on, relative to the working directory. If the file_path doesn't exist, it is created by the function.",
                        ),
                        "content": types.Schema(
                                type=types.Type.STRING,
                                description="The content that will be written inside the file. The amount of characters in content is returned after the function is called."
                        ),
                },
        ), 
)
def write_file(working_directory, file_path, content):
	try:
		path = os.path.join(working_directory, file_path)
		abs_path = os.path.abspath(path)
		if not abs_path.startswith(os.path.abspath(working_directory)):
			raise Exception(f'Cannot write to "{file_path}" as it is outside the permitted working directory')
		dir_path = os.path.dirname(abs_path)
		if not os.path.exists(dir_path):
			os.makedirs(dir_path, exist_ok=True)
		if os.path.isdir(abs_path):
			raise Exception(f'Cannot write to "{file_path}" - path exists as a directory')
		with open(abs_path, "w") as f:
			f.write(content)
	except Exception as e:
		return f"Error: {str(e)}"
	return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
