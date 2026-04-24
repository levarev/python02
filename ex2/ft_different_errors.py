def garden_operations(operation_number: int) -> int:
    try:
        if operation_number == 0:
            int('abc')
        elif operation_number == 1:
            1 / 0
        elif operation_number == 2:
            open("text.txt", "r")
        elif operation_number == 3:
            5 + '5'
        print('Operation completed successfully')
    except Exception as e:
        test_error_types(e)
    return operation_number


def test_error_types(e: Exception) -> None:
    if isinstance(e, ValueError):
        print(f'Caught ValueError: {str(e)}')
    elif isinstance(e, ZeroDivisionError):
        print(f'Caught ZeroDivisionError: {str(e)}')
    elif isinstance(e, FileNotFoundError):
        print(f'Caught FileNotFoundError: {str(e)}')
    elif isinstance(e, TypeError):
        print(f'Caught TypeError: {str(e)}')


print('=== Garden Error Types Demo ===')
print('Testing operation 0...')
garden_operations(0)
print('Testing operation 1...')
garden_operations(1)
print('Testing operation 2...')
garden_operations(2)
print('Testing operation 3...')
garden_operations(3)
print('Testing operation 4...')
garden_operations(4)
print('\nAll error types tested successfully!')
