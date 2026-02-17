import os

def get_files_info(working_directory, directory="."):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        
        # Create a full path with absolute working directory and directory
        target_dir = os.path.normpath(os.path.join(working_dir_abs,directory))
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
                
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            # print(f'Result for {target_dir} directory:')
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'        
        
        dir_files = os.listdir(target_dir)
        file_info = []
        for file in dir_files:
            # print(f'- {file}: file_size={os.path.getsize(os.path.join(target_dir,file))} bytes is_dir={os.path.isdir(os.path.join(target_dir,file))}')
            file_info.append(f'- {file}: file_size={os.path.getsize(os.path.join(target_dir,file))} bytes, is_dir={os.path.isdir(os.path.join(target_dir,file))}')
        files = '\n'.join(file_info)
        if directory == '.':
            dir_sim = 'current'
        else:
            dir_sim = directory
        print(f'Result for {dir_sim} directory:')
        return f'{files}'
    except Exception as e:
        return f'Error: listing files: {e}'
    
    