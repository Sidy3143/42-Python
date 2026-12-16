def secure_archive(filename: str, read: int | None = None, content: str | None = None) -> tuple[bool, str]:
    if read:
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
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/not/existing/file"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
