import sys
from fix_agent import fix_code

def read_file(path):
    with open(path, "r") as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python check_file.py <path_to_python_file>")
        sys.exit(1)

    file_path = sys.argv[1]
    buggy_code = read_file(file_path)

    print("\nOriginal Code:")
    print(buggy_code)

    fixed_code = fix_code(buggy_code)
    print("\nFixed Code:")
    print(fixed_code)

if __name__ == "__main__":
    main()
