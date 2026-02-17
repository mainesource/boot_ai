import functions.get_file_content

def test():
    result = functions.get_file_content.get_file_content("calculator", "lorem.txt")
    print(result)

    result = functions.get_file_content.get_file_content("calculator", "main.py")
    print(result)

    result = functions.get_file_content.get_file_content("calculator", "pkg/calculator.py")
    print(result)

    result = functions.get_file_content.get_file_content("calculator", "/bin/cat")
    print(result)

    result = functions.get_file_content.get_file_content("calculator", "lpkg/does_not_exist.py")
    print(result)

if __name__ == "__main__":
    test()

