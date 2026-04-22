
import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        #get absolute path
        working_dir_abs = os.path.abspath(working_directory)
        target_abs = os.path.abspath(os.path.join(working_directory, file_path))

        #find longest shared subpath - will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_abs]) == working_dir_abs

        #exceptions
        if not valid_target_dir:
            return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')

        if not os.path.isfile(target_abs):
            return (f'Error: "{file_path}" does not exist or is not a regular file')

        if not target_abs.endswith('.py'):
            return (f'Error: "{file_path}" is not a Python file')

        #build command
        command = ["python", target_abs]
        if args:
            command.extend(args)

        #run process
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        #build output string
        output_parts = []

        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            output_parts.append("No output produced")
        else:
            if result.stdout:
                output_parts.append(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                output_parts.append(f"STDERR:\n{result.stderr}")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"



schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute the Python file at the given path, optionally with command-line arguments",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to execute"),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python file"
            ),
        },
    ),
)
