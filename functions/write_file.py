
import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        #get absolute path
        working_dir_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(working_directory, file_path))

        #find longest shared subpath - will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_abs]) == working_dir_abs

        #exceptions
        if not valid_target_dir:
            return (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')

        if os.path.isdir(target_abs):
            return (f'Error: Cannot write to "{file_path}" as it is a directory')

        #check if diretories exist
        os.makedirs(os.path.dirname(target_abs),exist_ok=True)

        #open the file
        with open(target_abs, "w") as f:
            f.write(content)
            return (f'Successfully wrote to "{file_path}" ({len(content)} characters written)')

    except Exception as e:
        return f"Error: {str(e)}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites the file at the specified path with the given content",
    parameters=types.Schema(
        required=["file_path", "content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write or overwrite"),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be overwritten into the file"
            ),
        },
    ),
)
