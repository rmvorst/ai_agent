def write_file(working_directory, file_path, content):
    import os
    
    target_file = os.path.join(working_directory, file_path)
    if not os.path.abspath(target_file).startswith(working_directory):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    with open(target_file, 'w') as fid:
        fid.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'