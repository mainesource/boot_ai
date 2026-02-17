import functions.get_files_info

def test():
    
    results = functions.get_files_info.get_files_info("calculator", ".")
    print(results)

    results = functions.get_files_info.get_files_info("calculator", "pkg")
    print(results)

    results = functions.get_files_info.get_files_info("calculator", "/bin")
    print("Result for the '/bin' directory")
    print(results)

    print("Result for the '../' directory")
    results = functions.get_files_info.get_files_info("calculator", "../")
    print(results)

if __name__ == "__main__":
    test()
