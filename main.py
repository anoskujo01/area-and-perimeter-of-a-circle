import math

class Circle:
    """A class to represent a circle and perform geometry calculations."""
    
    def __init__(self, radius):
        self.radius = radius

    def compute_area(self):
        """Calculates the surface area: πr²"""
        return math.pi * (self.radius ** 2)

    def compute_perimeter(self):
        """Calculates the circumference: 2πr"""
        return 2 * math.pi * self.radius


my_circle = Circle(5)
print(f"Area: {my_circle.compute_area():.2f}")
print(f"Perimeter: {my_circle.compute_perimeter():.2f}")
