def run_python_file(working_directory, file_path, args=[]):
    import os
    import subprocess

    try:
        wd = os.path.abspath(working_directory)
        target = os.path.abspath(os.path.join(wd, file_path))
        if not os.path.exists(target):
            return f'Error: File "{file_path}" not found.'
        
        if not target.startswith(wd + os.sep):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not target.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        result = subprocess.run(["python", target] + args, cwd=wd, timeout=30, capture_output=True, text=True)

        if not result.stdout and not result.stderr:
            return "No output produced."
        
        output_string = f'STDOUT: {result.stdout.rstrip()}\nSTDERR: {result.stderr.rstrip()}'
        if result.returncode != 0:
            output_string += f'\nProcess exited with code {result.returncode}'
        return output_string
        
    except Exception as e:
        return f'Error: executing Python file: {e}'

