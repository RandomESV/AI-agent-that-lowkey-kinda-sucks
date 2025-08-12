import os
import subprocess
from google import genai
from google.genai import types
schema_run_python_file = types.FunctionDeclaration(
        name="run_python_file",
        description="Run the code in a Python file within the specified working directory for a maximum of 30 seconds. Has an output containing the standard output, the standard error, and the exit code when it applies.",
        parameters=types.Schema(
                type=types.Type.OBJECT,
                properties={
                        "file_path": types.Schema(
                                type=types.Type.STRING,
                                description="The relative path to the file that will be run, relative to the working directory.",
                        ),
                        "args": types.Schema(
                                type=types.Type.ARRAY,
                                description="A list of additional arguments that can be passed while running the file",
                                items=types.Schema(type=types.Type.STRING),
                        ),
                },
        ), 
)
def run_python_file(working_directory, file_path, args=[]):
	try:
		path = os.path.join(working_directory, file_path)
		abs_path = os.path.abspath(path)
		if not abs_path.startswith(os.path.abspath(working_directory)):
			raise Exception(f'Cannot execute "{file_path}" as it is outside the permitted working directory')
		if not os.path.exists(abs_path):
			raise Exception(f'File "{file_path}" not found.')
		if not abs_path.endswith(".py"):
			raise Exception(f'"{file_path}" is not a Python file.')
	except Exception as e:
		return e

	try:
		completed_process = subprocess.run(["python", abs_path] + args, capture_output=True, timeout=30, cwd=os.path.abspath(working_directory), text = True)
		STDOUT = completed_process.stdout
		STDERR = completed_process.stderr
		exit_code = completed_process.returncode
		if exit_code != 0:
			return f"""STDOUT: {STDOUT}
STDERR: {STDERR}
Process exited with code {exit_code}"""
		elif STDOUT == None:
			return "No output produced"
		else: return f"""STDOUT: {STDOUT}
STDERR: {STDERR}"""

	except Exception as e:
		return f"Error: executing Python file: {e}"
