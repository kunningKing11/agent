from functions.run_python_file import run_python_file

def main():
    results = []
    results.append(run_python_file("calculator", "main.py"))
    results.append(run_python_file("calculator", "main.py", ["3 + 5"]))
    results.append(run_python_file("calculator", "tests.py"))
    results.append(run_python_file("calculator", "../main.py"))
    results.append(run_python_file("calculator", "nonexistent.py"))
    results.append(run_python_file("calculator", "lorem.txt"))
    for result in results:
        print(result)

if __name__ == "__main__":
    main()
