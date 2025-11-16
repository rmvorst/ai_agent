SYSTEM_PROMPT = """
The user will not specify what any files do. Use the functions that are available to answer the prompt. The available functions are:
get_files_info - This lets you search the directory to identify all available files and basic file information.
get_file_content - This lets you read the contents of the specified file.
run_python_file - This allows you to run a specified python file.
write_file - This allows you to write to a specified file.
For all functions, the working directory is provided, so any filepath given needs to be relative to the user supplied working directory.
Use all available functions to answer user prompts. These functions are all in the 'calculator' directory. Use the functions instead of prompting the user.
Do not ask the user for additional information. Using the available functions, assume you can find all the information to answer the prompt. You have all the access needed in order to answer the prompt.

"""

MAX_ITERATIONS = 10