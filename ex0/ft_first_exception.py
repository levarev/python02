def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature(temp_str: str) -> None:
    print(f"input data is '{temp_str}'")
    try:
        input_temperature(temp_str)
        print(f"Temperature is now {temp_str}°C")
    except ValueError as e:
        print(f"Caught input_temperature error: {str(e)}")


print('=== Garden Temperature ===')
print()
test_temperature("25")
print()
test_temperature("abc")
print()
print("All tests completed - program didn't crash!")
