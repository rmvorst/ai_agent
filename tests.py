from functions.get_file_content import get_file_content

files = ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]
for file in files:
    print(f"\nResult for '{file}' directory:")
    print(f'{get_file_content("/data/bootdev/ai_agent/calculator", file)}')