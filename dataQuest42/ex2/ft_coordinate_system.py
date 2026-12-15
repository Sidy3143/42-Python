import math

def get_player_pos():
    numbers = []
    while (len(numbers) < 3):
        inputs = input("Enter new coordinates as floats in format 'x,y,z':").split(",")
        if len(inputs) != 3:
            print("Invalid syntax")
            continue
        try:
            for i in range(len(inputs)):
                num = float(inputs[i].strip())
                numbers.append(num)
        except ValueError as e:
            numbers = []
            print(f"Error on parameter {inputs[i]}: {e}")
    return (numbers[0], numbers[1], numbers[2])


if __name__ == "__main__":
    numbers1 = get_player_pos()
    print(f"Got a first tuple: ({numbers1[0]}, {numbers1[1]}, {numbers1[2]})")
    print(f"It includes: X={numbers1[0]}, Y={numbers1[1]}, Z={numbers1[2]}")
    print(f"Distance to center: {round(math.sqrt(numbers1[0]**2 + numbers1[1]**2 + numbers1[2]**2), 4)}")
    print()
    print("Get a second set of coordinates")
    numbers2 = get_player_pos()
    print(f"It includes: X={numbers2[0]}, Y={numbers2[1]}, Z={numbers2[2]}")
    print(f"Distance between the 2 sets of coordinates: {round(math.sqrt((numbers1[0] - numbers2[0])**2 + (numbers1[1] - numbers2[1])**2 + (numbers1[2] - numbers2[2])**2), 4)}")
