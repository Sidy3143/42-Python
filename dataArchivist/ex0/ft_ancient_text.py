import sys

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        print()
    else:
        print("=== Cyber Archives Recovery ===")
        file_name = sys.argv[1]
        print(f"Accessing file '{file_name}'")
        file = None
        try:
            file = open(file_name)
            content = file.read()
            print("---")
            print()
            print(content)
            print()
            print("---")
        except FileNotFoundError as e:
            print(f"Error opening file '{file_name}': {e}")
        except PermissionError as e:
            print(f"Error opening file '{file_name}: {e}'")
        finally:
            if file:
                print(f"File '{file_name}' closed.")
                file.close()
            print()
    sys.exit(0)
