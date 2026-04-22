from functions.get_file_content import get_file_content

print("Result for 'lorem' file:")
print(get_file_content("calculator", "lorem.txt"))

print("Result for 'main' file:")
print(get_file_content("calculator", "main.py"))

print("Result for 'calc' file:")
print(get_file_content("calculator", "pkg/calculator.py"))

print("Result for 'cat' file:")
print(get_file_content("calculator", "/bin/cat"))

print("Result for 'missing' directory:")
print(get_file_content("calculator", "does_not_exist.py"))
