def get_file_content(working_directory, file_path):
    import os
    from functions.config import MAX_CHARACTERS
    
    wd = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(wd, file_path))
    if not os.path.isfile(target):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    if not target.startswith(wd):
        return f"Error: Cannot read {file_path} as it is outside the permitted working directory"
    
    try:
        with open(target) as fid:
            content = fid.read(MAX_CHARACTERS)
            if len(content) == MAX_CHARACTERS:
                content += f'[...File "{file_path}" truncated at {MAX_CHARACTERS} characters.]'
            return content
        
    except Exception as e:
        return f"Error: {str(e)}"
    

def schema_get_files_content():
    from google.genai import types
    schema_get_files_content = types.FunctionDeclaration(
        name="get_file_content",
        description="Reads the content of the specified file, constrained to the working directory.",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="The file path to read from, relative to the working directory.",
                ),
            },
            required=["file_path"],
        ),
    )
    return schema_get_files_content