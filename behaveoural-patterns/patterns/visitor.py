
# Ex:

# Imagine you have a zoo with different kinds of animals:
# lions, monkeys, and elephants. You want to perform different
# operations on these animals, such as feeding them, making them
# roar/chatter/trumpet, or checking their health

# The visitor design pattern lets you define a separate "visitor" object
# that can traverse a collection of objects (the animals) and perform a
# specific operation on each of them, without modifying the animal
# classes themselves.

 # Note: The accept() method acts as a gateway, allowing the visitor
# to interact with each object in a type-specific way.


from abc import ABC, abstractmethod

class Animal(ABC):
    """Abstract base class for animals."""
    @abstractmethod
    def accept(self, visitor):
        pass

class Lion(Animal):
    def accept(self, visitor):
        visitor.visit_lion(self)

    def roar(self):
        return "Roar!"

class Monkey(Animal):
    def accept(self, visitor):
        visitor.visit_monkey(self)

    def chatter(self):
        return "Chatter chatter!"


class AnimalVisitor(ABC):
    """Abstract base class for visitors."""
    @abstractmethod
    def visit_lion(self, lion):
        pass

    @abstractmethod
    def visit_monkey(self, monkey):
        pass


class SoundVisitor(AnimalVisitor):
    def visit_lion(self, lion):
        print(f"Lion says: {lion.roar()}")

    def visit_monkey(self, monkey):
        print(f"Monkey says: {monkey.chatter()}")


class FeedingVisitor(AnimalVisitor):
    def visit_lion(self, lion):
        print(f"Feeding the lion some meat.")

    def visit_monkey(self, monkey):
        print(f"Feeding the monkey some bananas.")


# Client code
if __name__ == "__main__":
    zoo_animals = [Lion(), Monkey()]

    sound_visitor = SoundVisitor()
    feeding_visitor = FeedingVisitor()

    print("Making animal sounds:")
    for animal in zoo_animals:
        animal.accept(sound_visitor)

    print("\nFeeding the animals:")
    for animal in zoo_animals:
        animal.accept(feeding_visitor)


    # Imagine adding a new operation, like a health check:
    class HealthCheckVisitor(AnimalVisitor):
        def visit_lion(self, lion):
            print(f"Checking lion's heart rate: Normal.")

        def visit_monkey(self, monkey):
            print(f"Checking monkey's agility: Good.")



    print("\nPerforming health checks:")
    health_visitor = HealthCheckVisitor()
    for animal in zoo_animals:
        animal.accept(health_visitor)