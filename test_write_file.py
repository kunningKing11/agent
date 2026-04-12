from functions.write_file import write_file

def main():
    results = []
    results.append(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    results.append(write_file("calculator", "pkg/morelorem", "lorem ipsum dolor sit amet"))
    results.append(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    for result in results:
        print(result)

if __name__ == "__main__":
    main()
