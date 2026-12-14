class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._show_calls = 0
            self._age_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def show_stats(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow,"
                f" {self._age_calls} age, {self._show_calls} show"
            )

    def __init__(self, name: str, height: float = 0.0, age: int = 0) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._stats = self._Stats()

    @staticmethod
    def check_age(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous_class(cls) -> Plant:
        return cls("Unknown plant", 0, 0)

    def grow(self, amount: float) -> None:
        self._stats.record_grow()
        self._height = round(self._height + amount, 1)

    def age_up(self, days: int) -> None:
        self._stats.record_age()
        self._age += days

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self._name}: {round(self._height, 1)}cm,"
              f" {self._age} days old")

    def show_stats(self) -> None:
        self._stats.show_stats()


class Tree(Plant):
    def __init__(self, name: str, height: float,
                 age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._produce_shade_calls = 0

    def produce_shade(self) -> None:
        self._produce_shade_calls += 1
        print(
            f"Tree {self._name} now produces a shade of"
            f" {round(self._height, 1)}cm long"
            f" and {round(self.trunk_diameter, 1)}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {round(self.trunk_diameter, 1)}cm")

    def show_stats(self) -> None:
        super().show_stats()
        print(f"{self._produce_shade_calls} shade")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_blooming = False

    def bloom(self) -> None:
        self.is_blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.is_blooming:
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seeds = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42


def display_stats(plant: Plant) -> None:
    plant.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}")
    print()
    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    print("[statistics for Rose]")
    display_stats(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow(8)
    flower.bloom()
    flower.show()
    print("[statistics for Rose]")
    display_stats(flower)
    print()
    print("=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print("[statistics for Oak]")
    display_stats(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print("[statistics for Oak]")
    display_stats(tree)
    print()
    print("=== Seed")
    seed = Seed("Sunflower", 80.0, 45, "yellow")
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.grow(30)
    seed.age_up(20)
    seed.bloom()
    seed.show()
    print("[statistics for Sunflower]")
    display_stats(seed)
    print()
    print("=== Anonymous")
    anonymous = Plant.create_anonymous_class()
    anonymous.show()
    print("[statistics for Unknown plant]")
    display_stats(anonymous)
