# - Define an interface for creating an object, but let subclasses decide
#   which class to instantiate.

# - The main difference between a "factory method" and an "abstract factory" is that
#   the factory method is a method, and an abstract factory is an object.

# Benefits:

# - Decoupling of Concrete Classes: The Factory Method isolates the client code from
#   the specific concrete classes it instantiates.

# - Subclass Responsibility for Object Creation: The Factory Method allows subclasses
#   to decide which concrete class to instantiate. This "pluggable" nature makes it
#   easy to extend the system with new object types without modifying existing code.


# Ex:

from abc import ABC, abstractmethod

# Product
class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass

# Concrete Products
class Circle(Shape):
    def draw(self):
        print("Drawing a circle")

class Square(Shape):
    def draw(self):
        print("Drawing a square")

# Creator
class ShapeCreator(ABC):
    @abstractmethod
    def create_shape(self) -> Shape:
        pass

    def some_operation(self):
        shape = self.create_shape()
        shape.draw()

# Concrete Creators
class CircleCreator(ShapeCreator):
    def create_shape(self) -> Shape:
        return Circle()

class SquareCreator(ShapeCreator):
    def create_shape(self) -> Shape:
        return Square()


circle_creator = CircleCreator()
circle_creator.some_operation()  # Output: Drawing a circle

square_creator = SquareCreator()
square_creator.some_operation()  # Output: Drawing a square
