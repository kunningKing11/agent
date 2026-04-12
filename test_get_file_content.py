from functions.get_file_content import get_file_content

def main():
    results = []
    results.append(get_file_content("calculator", "lorem.txt"))
    results.append(get_file_content("calculator", "main.py"))
    results.append(get_file_content("calculator", "pkg/calculator.py"))
    results.append(get_file_content("calculator", "/bin/cat"))
    results.append(get_file_content("calculator", "pkg/does_not_exist.py"))
    for result in results:
        print(result)

if __name__ == "__main__":
    main()
