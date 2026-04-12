import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        file_path_full = os.path.abspath(os.path.join(working_directory, file_path))
        if os.path.commonpath(
            [
                os.path.normpath(os.path.abspath(file_path_full)),
                os.path.normpath(os.path.abspath(working_directory)),
            ]
        ) != os.path.normpath(os.path.abspath(working_directory)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path_full):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", file_path_full]
        if args:
            command.extend(args)
        result = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
        output = ""
        if result.returncode != 0:
            output += f'Process exited with code {result.returncode}'
        stdout_length = len(result.stdout)
        stderr_length = len(result.stderr)
        both_empty = (stdout_length == 0) and (stderr_length == 0)
        if both_empty:
            return 'No output produced'
        if (stdout_length != 0):
            output += f"\nSTDOUT:\n{result.stdout}"
        if (stderr_length != 0):
            output += f"\nSTDERR:\n{result.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {str(e)}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read the content from, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to pass to the Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument to pass to the Python file",
                ),
            ),
        },
    ),
)
