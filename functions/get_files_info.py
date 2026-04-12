import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        file_path_full = os.path.join(working_directory, directory)
        if os.path.commonpath(
            [
                os.path.normpath(os.path.abspath(file_path_full)),
                os.path.normpath(os.path.abspath(working_directory)),
            ]
        ) != os.path.normpath(os.path.abspath(working_directory)):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(file_path_full):
            return f'Error: "{directory}" is not a directory'
        files_info = ""
        for item in os.listdir(file_path_full):
            item_path = os.path.join(file_path_full, item)
            file_size = os.path.getsize(item_path)
            files_info += (
                f"- {item}={file_size} bytes, is_dir={os.path.isdir(item_path)}\n"
            )
        return files_info
    except Exception as e:
        return f"Error: {str(e)}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
