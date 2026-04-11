from functions.get_files_info import get_files_info

def main():
    results = []
    results.append(get_files_info("calculator", "."))
    results.append(get_files_info("calculator", "pkg"))
    results.append(get_files_info("calculator", "/bin"))
    results.append(get_files_info("calculator", "../"))
    for result in results:
        print(result)

if __name__ == "__main__":
    main()
