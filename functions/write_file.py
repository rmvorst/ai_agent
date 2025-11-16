def write_file(working_directory, file_path, content):
    import os
    
    wd = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(wd, file_path))
    if not target.startswith(wd):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    with open(target, 'w') as fid:
        fid.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
def schema_write_file():
    from google import genai
    from google.genai import types
    schema_write_file = types.FunctionDeclaration(
        name="write_file",
        description="Writes content to a specified file, constrained to the working directory.",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "file_path": types.Schema(
                    type=types.Type.STRING,
                    description="The file path to write to, relative to the working directory.",
                ),
                "content": types.Schema(
                    type=types.Type.STRING,
                    description="Content that should be written to the file path.",
                ),
            },
            required=["file_path", "content"],
        ),
    )
    return schema_write_file