import importlib.metadata


def check_package(name, required_version, description):
    try:
        installed_version = importlib.metadata.version(name)
        installed = tuple(int(x) for x in installed.split("."))
        required = tuple(int(x) for x in required_version.split("."))

        if installed < required:
            print(f"[OUTDATED] {name} ({installed_version}) "
                  f"- Required: {required_version}")
            return False

        print(f"[OK] {name} ({installed_version}) "
              f"- {description}")
        return True

    except importlib.metadata.PackageNotFoundError:
        print(f"[MISSING] {name} - Install with pip or Poetry")
        return False


def check_dependencies():
    print("Checking dependencies:")

    found_pandas = check_package(
        "pandas", "2.3.0", "Data manipulation ready"
    )
    found_numpy = check_package(
        "numpy", "2.3.3", "Numerical computation ready"
    )
    found_matplotlib = check_package(
        "matplotlib", "3.10.0", "Visualization ready"
    )

    return found_pandas and found_numpy and found_matplotlib


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...")
    print()
    if check_dependencies():
        print()
        print("Analyzing Matrix data...")
        print()
        import numpy
        import matplotlib
        import pandas

        
    else:
        print()
        print("Missing or outdated dependencies.")
        print("Install using: pip install -r requirements.txt")
        print("Or: poetry install")
