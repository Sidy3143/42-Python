import sys

def parse_params(arguments):
    mydict = {}
    for i in range(len(arguments)):
        key_value = arguments[i].split(":")
        if len(key_value) == 1:
            print(f"Error - invalid parameter {key_value[0]}")
            continue
        try:
            key = key_value[0]
            if key in mydict:
                raise KeyError(f"Redundant item '{key}' - discarding")
            value = int(key_value[1])
            mydict[key] = value
        except ValueError as e:
            print(f"Quantity error for {key}: {e}")
        except KeyError as e:
            print(f"{e}")
    return mydict

if __name__ == "__main__":
    args = sys.argv
    if len(args) == 1:
        print("No argument provided")
        sys.exit(0)
    mydict = parse_params(args[1:])
    print(f"dict: {mydict}")
