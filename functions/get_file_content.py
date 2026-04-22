
import os
import config
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        #get absolute path
        working_dir_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(working_directory, file_path))

        #exceptions
        if os.path.commonpath([working_dir_abs, target_abs]) != working_dir_abs:
            return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(target_abs):
            return (f'Error: File not found or is not a regular file: "{file_path}"')

        #read the file
        with open(target_abs, "r") as f:
            file_content_string = f.read(config.MAX_CHARS)

            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f"Error: {str(e)}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the contents of the specified file",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read and return"
            ),
        },
    ),
)
