def input_temperature(temp_str: str) -> int:
    if 0 <= int(temp_str) <= 40:
        return int(temp_str)
    elif int(temp_str) <= 0:
        raise ValueError(f"{int(temp_str)}°C is too cold"
                         f" for plants (min 0°C)")
    elif int(temp_str) >= 40:
        raise ValueError(f"{int(temp_str)}°C is too hot for plants"
                         f" (max 40°C)")
    else:
        raise ValueError(f"invalid literal for int()"
                         f" with base 10: '{temp_str}'")


def test_temperature() -> None:
    for value in ["25", "abc", "100", "-50"]:
        print(f"Input data is '{value}'")
        try:
            temp = input_temperature(value)
            print(f"Temperature is now '{temp}'°C")
            print()
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
            print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
