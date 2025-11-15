from functions.write_file import write_file

files = ["lorem.txt", "pkg/morelore.txt", "/tmp/temp.txt"]
contents = ["wait, this isn't lorem ipsum", "lorem ipsum dolor sit amet", "this should not be allowed"]
for file, content in zip(files, contents):
    print(f"\nResult for '{file}' directory:")
    print(f'{write_file("/data/bootdev/ai_agent/calculator", file, content)}')