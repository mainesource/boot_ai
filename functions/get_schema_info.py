from google.genai import types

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

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="show content inside file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path of the file to read",
            ),
        },
    ),    
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write content to a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to read",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to file",
            ),
        },
    ),    
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of command-line arguments",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),    
)