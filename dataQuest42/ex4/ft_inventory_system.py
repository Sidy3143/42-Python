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
                raise KeyError()
            value = int(key_value[1])
            mydict[key] = value
        except ValueError as e:
            print(f"Quantity error for {key}: {e}")
        except KeyError as e:
            print(f"Redundant item '{key}' - discarding")
    return mydict

if __name__ == "__main__":
    args = sys.argv
    if len(args) == 1:
        print("No argument provided")
        sys.exit(0)
    mydict = parse_params(args[1:])
    print(f"Got inventory: {mydict}")
    items = list(mydict.keys())
    values = list(mydict.values())
    print(f"Item list: {items}")
    print(f"Total quantity of the {len(items)} items: {sum(values)}")
    for i in range(len(items)):
        print(f"Item {items[i]} represents {round(values[i]/sum(values) * 100, 1)}%")
    max_index = values.index(max(values))
    min_index = values.index(min(values))
    print(f"Item most abundant: {items[max_index]} with quantity {values[max_index]}")
    print(f"Item least abundant: {items[min_index]} with quantity {values[min_index]}")
    mydict.update({"magic_item": 1})
    print(f"Updated inventory: {mydict}")
