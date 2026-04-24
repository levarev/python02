def input_temperature(temp_str: str) -> int:
    if int(temp_str) < 0:
        raise ValueError("cold")
    elif int(temp_str) > 40:
        raise ValueError("hot")
    return int(temp_str)


def test_temperature(temp_str: str) -> None:
    print(f"input data is '{temp_str}'")
    try:
        input_temperature(temp_str)
        print(f"Temperature is now {temp_str}°C")
    except ValueError as e:
        if "cold" in str(e):
            print(f"Caught input_temperature error: "
                  f"{temp_str}°C is too cold for plants (min 0°C)")
        elif "hot" in str(e):
            print(f"Caught input_temperature error: "
                  f"{temp_str}°C is too hot for plants (max 40°C)")
        else:
            print(f"Caught input_temperature error: {str(e)}")


print('=== Garden Temperature Checker ===')
print()
test_temperature("25")
print()
test_temperature("abc")
print()
test_temperature("100")
print()
test_temperature("-50")
print()
print("All tests completed - program didn't crash!")
