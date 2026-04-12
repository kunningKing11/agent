import os


def write_file(working_directory, file_path, content):
    try:
        file_path_full = os.path.join(working_directory, file_path)
        if os.path.commonpath(
            [
                os.path.normpath(os.path.abspath(file_path_full)),
                os.path.normpath(os.path.abspath(working_directory)),
            ]
        ) != os.path.normpath(os.path.abspath(working_directory)):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(file_path_full):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(file_path_full), exist_ok=True)
        with open(file_path_full, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Failed to write to "{file_path}": {str(e)}'
