class GardenError(Exception):
    def __init__(self, message: str = 'Unknown garden error'):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = 'Unknown plant error'):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = 'Unknown water error'):
        super().__init__(message)


def for_plant() -> None:
    try:
        print('Testing PlantError...')
        raise PlantError('The tomato plant is wilting!')
    except PlantError as e:
        print(f'Caught PlantError: {e}')


def for_water() -> None:
    try:
        print('Testing WaterError...')
        raise WaterError('Not enough water in the tank!')
    except WaterError as e:
        print(f'Caught WaterError: {e}')


def for_garden() -> None:
    try:
        print('Testing catching all garden errors...')
        raise WaterError('Not enough water in the tank!')
    except GardenError as e:
        print(f'Caught GardenError: {e}')
    try:
        raise PlantError('The tomato plant is wilting!')
    except GardenError as e:
        print(f'Caught GardenError: {e}')


def unknown() -> None:
    try:
        print('Testing unknown type...')
        raise GardenError()
    except GardenError as e:
        print(e)


print('=== Custom Garden Errors Demo ===\n')
for_plant()
print()
for_water()
print()
for_garden()
print()
unknown()
print()
print('All custom error types work correctly!')
