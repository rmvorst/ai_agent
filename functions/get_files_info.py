def get_files_info(working_directory, directory="."):
    import os

    target_directory = os.path.join(working_directory, directory)
    if not os.path.abspath(target_directory).startswith(working_directory):
        return f"Error: Cannot list {directory} as it is outside the permitted working directory"
        
    try:
        file_info_list = []
        for item in os.listdir(target):
            item_path = os.path.join(target, item)
            file_info_list.append(f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}")
        return "\n".join(file_info_list)
    except Exception as e:
        return f"Error: {str(e)}"
    
