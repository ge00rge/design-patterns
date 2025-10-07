# benefits:

# - Reduced Cost of Object Creation: Creating new objects can be resource-intensive
#   in terms of time and computation. The Prototype pattern avoids this by cloning existing,
#   fully initialized objects.

# - Simplified Object Creation:  client code doesn't need to know the concrete classes of the
#   objects it needs to create.


# Ex:

import copy

class Shape:
    def __init__(self, color):
        self.color = color

    def draw(self):
        pass

    def clone(self):
        return copy.copy(self)  # Shallow copy by default

class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    def draw(self):
        print(f"Drawing a {self.color} rectangle with width {self.width} and height {self.height}")

    def clone(self):
        return copy.deepcopy(self) # Deep copy for independent objects


# Client code
if __name__ == "__main__":
    rectangle_prototype = Rectangle("blue", 10, 5)

    rectangle1 = rectangle_prototype.clone()
    rectangle1.color = "green"
    rectangle1.width = 12

    rectangle_prototype.draw()
    rectangle1.draw()
