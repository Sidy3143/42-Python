class PlantError(Exception):
    def __init__(self, message: str = "Unknown plant error"):
        super().__init__(message)


def is_capitalised(word: str) -> bool:
    return word == word.capitalize()


def water_plant(plant_name: str) -> None:
    if is_capitalised(plant_name):
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(plants: list[str]) -> None:
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught PlantError: {e}")
        print(".. ending tests and returning to main")
    finally:
        print("Closing watering system")
        print()


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()
    print("Testing valid plants...")
    test_watering_system(["Tomato", "Lettuce", "Carrots"])
    print("Testing invalid plants...")
    test_watering_system(["lettuce", "carrots"])
    print("Cleanup always happens, even with errors!")
