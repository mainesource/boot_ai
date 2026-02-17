import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        work_dir_abs = os.path.abspath(working_directory)
        if not os.path.isabs(work_dir_abs):
            return f'Error: "{working_directory}" is not a directory'

        target_path = os.path.normpath(os.path.join(work_dir_abs, file_path))        

        valid_target_path = os.path.commonpath([work_dir_abs, target_path]) == work_dir_abs
            
        if not valid_target_path:            
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'"{file_path}" does not exist or is not a regular file'
        
        if '.py' not in file_path:
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_path]
        
        if args:       
            command.extend(args)
        
        try:
            completed_process_obj = subprocess.run(command,cwd=work_dir_abs,text=True, timeout=30, stdout=True, stderr=True)
            if completed_process_obj.returncode != 0:
                print('nonzero return code')
            if completed_process_obj.stdout and completed_process_obj.stderr == None:
                return f"No output produced"
            return f'STDOUT: {completed_process_obj.stdout}\nSTDERR: {completed_process_obj.stderr}'

        except Exception as e:
            return f'Error: {e}'
          
    except:
        pass