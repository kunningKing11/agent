import os
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    try:
        file_path_full = os.path.join(working_directory, file_path)
        if os.path.commonpath(
            [
                os.path.normpath(os.path.abspath(file_path_full)),
                os.path.normpath(os.path.abspath(working_directory)),
            ]
        ) != os.path.normpath(os.path.abspath(working_directory)):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path_full):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        with open(file_path_full, "r") as f:
            contents = f.read(MAX_CHARS)
            if f.read(1):
                contents += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return contents
    except Exception as e:
        return f'Error: Failed to read "{file_path}": {str(e)}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to read the content from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
