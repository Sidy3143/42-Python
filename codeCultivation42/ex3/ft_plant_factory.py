class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> str:
        return f"{self.name}: {self.height}cm, {self.age} days old"


def main() -> None:
    plant_specs = [("Rose", 25, 30),
                   ("Oak", 200, 365),
                   ("Cactus", 5, 90),
                   ("Sunflower", 80, 45),
                   ("Fern", 15, 120)
                   ]
    plants = [Plant(name, height, age) for name, height, age in plant_specs]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print(f"Created: {plant.show()}")


if __name__ == "__main__":
    main()
