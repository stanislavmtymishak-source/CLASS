import math

class Triangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        # Формула: (основа * висота) / 2
        return 0.5 * self.width * self.height

    def perimeter(self):
        # Гіпотенуза за теоремою Піфагора: c = sqrt(a² + b²)
        hypotenuse = math.sqrt(self.width**2 + self.height**2)
        return self.width + self.height + hypotenuse

# Створення 2 фігур
tri1 = Triangle(3, 4)
tri2 = Triangle(5, 12)

print(f"Трикутник 1: Площа = {tri1.area()}, Периметр = {tri1.perimeter():.2f}")
print(f"Трикутник 2: Площа = {tri2.area()}, Периметр = {tri2.perimeter():.2f}")