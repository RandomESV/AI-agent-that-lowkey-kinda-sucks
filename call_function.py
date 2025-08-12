from google.genai import types
from functions import *
from functions.get_files_info import *
from functions.get_file_content import *
from functions.write_file import *
from functions.run_python import *

def call_function(function_call_part, verbose=False):
	if verbose == True:
		print(f"Calling function: {function_call_part.name}({function_call_part.args})")
	else: print(f" - Calling function: {function_call_part.name}")
	function_name = function_call_part.name
	args = function_call_part.args.copy()
	args["working_directory"] = "./calculator"
	function_map = {
		"get_file_content": get_file_content,
		"get_files_info": get_files_info,
		"write_file" : write_file,
		"run_python_file" : run_python_file
	}
	fn = function_map.get(function_name)
	if fn is None:
		return types.Content(
			role="tool",
			parts=[
				types.Part.from_function_response(
					name=function_name,
					response={"error": f"Unknown function: {function_name}"},
				)
			],
		)
	else:
		try:
			function_result = fn(**args)
		except Exception as e:
			print (f"Error: {e}")
	return types.Content(
		role="tool",
		parts=[
			types.Part.from_function_response(
				name=function_name,
				response={"result": function_result},
			)
		],
	)
