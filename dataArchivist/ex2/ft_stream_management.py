import sys

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        print()
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        filename = sys.argv[1]
        print(f"Accessing file '{filename}'")
        file = None
        content = None
        try:
            file = open(filename)
            content = file.read()
            print("---")
            print()
            print(content)
            print()
            print("---")
        except OSError as e:
            sys.stderr.write(
                f"[STDERR] Error opening file"
                f" '{filename}': {e}\n"
            )
        finally:
            if file is not None:
                file.close()
                print(f"File '{filename}' closed.")
            print()
        if content is not None:
            print("Transform data:")
            print("---")
            print()
            file = open(filename, "r", encoding="utf-8")
            content = file.read()
            lines = content.splitlines()
            newlines = "\n".join(line+"#" for line in lines)
            print(newlines)
            print()
            print("---")
            file.close()
            sys.stdout.write("Enter new file name (or empty): ")
            sys.stdout.flush()
            new_filename = sys.stdin.readline().rstrip("\r\n")
            if new_filename:
                print(f"Saving data to '{new_filename}'")
                try:
                    new_file = open(new_filename, "w", encoding="utf-8")
                    new_file.write(newlines)
                    print(f"Data saved in file '{new_filename}'")
                except OSError as e:
                    sys.stderr.write(
                        f"[STDERR] Error saving file "
                        f"'{new_filename}': {e}"
                    )
                    print("Data not saved.")
                finally:
                    if new_file is not None:
                        new_file.close()
                    print()
            else:
                print("Not saving data.")
                print()
