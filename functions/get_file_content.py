import os
from google import genai
from google.genai import types
from functions.config import *
schema_get_file_content = types.FunctionDeclaration(
	name="get_file_content",
	description="Reads file contents, with it truncating after 10000 characters",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="The relative path to the file that will be read, relative to the working directory.",
			),
		},
	),
)
def get_file_content(working_directory, file_path):
	try:
		path = os.path.join(working_directory, file_path)
		abs_path = os.path.abspath(path)
		if not abs_path.startswith(os.path.abspath(working_directory)):
			raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
		if not os.path.isfile(abs_path):
			raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
		with open(abs_path) as f:
			file_contents = f.read(CHAR_LIMIT)
			if len(file_contents) == CHAR_LIMIT:
				return file_contents + '[...File "{file_path}" truncated at 10000 characters]'
			else:
				return file_contents
	except Exception as e:
		return f"{e}"
