import os


def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        if not os.path.isdir(working_dir_abs):
            return f'Error: "{working_directory}" is not a directory'
        
        if os.path.isdir(file_path):
            f'Error: Cannot write to "{file_path}" as it is a directory'
        
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        if not os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs:
            return f'Error: Cannot list "{target_path}" as it is outside the permitted working directory'

        with open(target_path, "w") as file:
            file.write(content) 

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: listing files: {e}'