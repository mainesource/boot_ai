import functions.run_python as rp

def test():
    result = rp.run_python_file("calculator", "main.py")
    print(result)

    result = rp.run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)

    result = rp.run_python_file("calculator", "tests.py")
    print(result)

    result = rp.run_python_file("calculator", "../main.py")
    print(result)

    result = rp.run_python_file("calculator", "nonexistent.py")
    print(result)

    result = rp.run_python_file("calculator", "lorem.txt")
    print(result)

    

if __name__ == "__main__":
    test()