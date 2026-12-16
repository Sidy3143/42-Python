from typing import Literal


def secure_archive(filename: str, read: Literal[0, 1] | None = None,
                   content: str = "") -> tuple[bool, str]:
    if read == 1:
        try:
            with open(filename, "r", encoding="utf-8") as f:
                content = f.read()
            return (True, content)
        except OSError as e:
            return (False, str(e))
    else:
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(content)
            return (True, content)
        except OSError as e:
            return (False, str(e))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from an nonexistent file:")
    print(secure_archive("/not/existing/file", 1))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", 1))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive("test.txt", 1))
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("sidy.txt", 0,  "Sidy is The GOAT"))
    print()
