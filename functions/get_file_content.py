import os
from config import MAX_LIMIT

def get_file_content(working_directory :str, file_path:str):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        if not os.path.isdir(working_dir_abs):
            return f'Error: "{working_directory}" is not a directory'
        target_path = os.path.normpath(os.path.join(working_dir_abs,file_path))   

        # Will be True or False
        valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        
        if not valid_target_path:
            # print(f'Result for {target_dir} directory:')
            return f'Error: Cannot list "{target_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{target_path}"'
        
        with open(target_path,"r") as file:
            text_file = file.read(MAX_LIMIT)
        return(text_file)
        
    except Exception as e:
        return f'Error: listing files: {e}'

    

