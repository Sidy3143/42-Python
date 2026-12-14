class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def age_one_day(self) -> None:
        self.age += 1

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant1 = Plant("Rose", 25, 30)
    plant1.show()
    initial_height = plant1.height
    for i in range(1, 8):
        plant1.age_one_day()
        plant1.grow()
        print(f"=== Day {i} ===")
        plant1.show()
    growth = round(plant1.height - initial_height, 1)
    print(f"Growth this week: {growth}")
