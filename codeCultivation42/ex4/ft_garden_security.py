class Plant:
    def __init__(self, name: str, height: float = 0.0, age: int = 0):
        self._name = name
        self._height = height
        self._age = age

    def show(self) -> str:
        return f"{self._name}: {self._height}cm, {self._age} days old"

    def set_height(self, value: float) -> None:
        if value < 0:
            print(f"{self._name}: Error, height can’t be negative")
            print("Height update rejected")
        else:
            self._height = round(value, 1)
            print(f"Height updated: {self._height}")

    def set_age(self, value: int) -> None:
        if value < 0:
            print(f"{self._name}: Error, age can’t be negative")
            print("Age update rejected")
        else:
            self._age = value
            print(f"Age updated: {self._age}")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age


if __name__ == "__main__":
    plante = Plant("Rose", 15, 10)
    print(f"Plant created: {plante.show()}")
    plante.set_height(25)
    plante.set_age(30)
    print()
    plante.set_height(-10)
    plante.set_age(-3)
    print()
    print(f"Current state: {plante.show()}")
