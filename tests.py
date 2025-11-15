from functions.run_python_file import run_python_file

files = ["main.py", "main.py", "tests.py", "../main.py", "nonexistent.py", "lorem.txt"]
contents = [[], ["3 + 5"], [], [], [], []]
for file, content in zip(files, contents):
    print(f'{run_python_file("/data/bootdev/ai_agent/calculator", file, content)}')