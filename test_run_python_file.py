from functions.run_python_file import run_python_file

print("Result for 'test_01' file:")
print(run_python_file("calculator", "main.py"))

print("Result for 'test_02' file:")
print(run_python_file("calculator", "main.py", ["3 + 5"]))

print("Result for 'test_03' file:")
print(run_python_file("calculator", "tests.py"))

print("Result for 'test_04' file:")
print(run_python_file("calculator", "../main.py"))

print("Result for 'test_05' file:")
print(run_python_file("calculator", "nonexistent.py"))

print("Result for 'test_06' file:")
print(run_python_file("calculator", "lorem.txt"))
