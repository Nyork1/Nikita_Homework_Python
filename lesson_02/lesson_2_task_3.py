import math


def square(side):
    area = side * side
    rounded_area = math.ceil(area)
    return rounded_area


result = square(2.2)
print(result)
