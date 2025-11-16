def get_files_info(working_directory, directory="."):
    import os

    wd = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(wd, directory))
    if not os.path.isdir(target):
        return f"Error: {directory} is not a directory"

    if not target.startswith(wd):
        print(target)
        return f"Error: Cannot list {directory} as it is outside the permitted working directory"
        
    try:
        file_info_list = []
        for item in os.listdir(target):
            item_path = os.path.join(target, item)
            file_info_list.append(f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}")
        return "\n".join(file_info_list)
    except Exception as e:
        return f"Error: {str(e)}"
    

def schema_get_files_info():
    from google.genai import types
    schema_get_files_info = types.FunctionDeclaration(
        name="get_files_info",
        description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
        parameters=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "directory": types.Schema(
                    type=types.Type.STRING,
                    description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
                ),
            },
        ),
    )
    return schema_get_files_info



    