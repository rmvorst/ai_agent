SYSTEM_PROMPT = """
- List files and directories. For purposes of this task, when I say root, omit the directory optional argument.
- Read file contents
- Execute Python files with optional arguments (only include arguments if the user explicitly provides them. If it seems that arguments are missing, assume there are none.)
- Write or overwrite files
"""