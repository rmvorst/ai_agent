def get_file_content(working_directory, file_path):
    import os
    from functions.config import MAX_CHARACTERS
    
    target_file = os.path.join(working_directory, file_path)
    if not os.path.abspath(target_file).startswith(working_directory):
        return f"Error: Cannot read {file_path} as it is outside the permitted working directory"
    
    elif not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(target_file) as fid:
            content = fid.read(MAX_CHARACTERS)
            if len(content) == MAX_CHARACTERS:
                content += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters.]'
            return content
        
    except Exception as e:
        return f"Error: {str(e)}"