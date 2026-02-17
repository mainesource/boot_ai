import os

def dir_check(wd,fp):
    work_dir_abs = os.path.abspath(wd)
    if not os.path.isabs(work_dir_abs):
        return f'Error: "{wd}" is not a directory'

    target_path = os.path.normpath(os.path.join(work_dir_abs, fp))
    if not os.path.isfile(fp):
        return f'Error: File not found or is not a regular file: "{target_path}"'

    valid_target_path = os.path.commonpath([work_dir_abs, target_path]) == work_dir_abs
        
    if not valid_target_path:
        # print(f'Result for {target_dir} directory:')
        return f'Error: Cannot list "{target_path}" as it is outside the permitted working directory'

    

    
