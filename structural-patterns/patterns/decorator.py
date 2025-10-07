#  Imagine you have a plain coffee. Now, you want to add extra features to it,
#  like milk, sugar, or whipped cream. The Decorator pattern allows you to add these
#  features dynamically to an object without changing its original structure.

# Ex:
# The Component: The base object we want to decorate
class Coffee:
    def cost(self):
        return 5  # Base cost of coffee
    def description(self):
        return "Simple coffee"

# The Decorator Interface: Defines the structure for decorators
class CoffeeDecorator:
    def __init__(self, coffee):
        self.coffee = coffee
    def cost(self):
        return self.coffee.cost()
    def description(self):
        return self.coffee.description()

# Concrete Decorators: Add extra features
class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return self.coffee.cost() + 1
    def description(self):
        return self.coffee.description() + ", with milk"

class SugarDecorator(CoffeeDecorator):
    def cost(self):
        return self.coffee.cost() + 0.5
    def description(self):
        return self.coffee.description() + ", with sugar"

class WhippedCreamDecorator(CoffeeDecorator):
    def cost(self):
        return self.coffee.cost() + 1.5
    def description(self):
        return self.coffee.description() + ", with whipped cream"

# Client code
if __name__ == "__main__":
    plain_coffee = Coffee()
    print(f"{plain_coffee.description()} costs ${plain_coffee.cost():.2f}")
    coffee_with_milk = MilkDecorator(plain_coffee)
    print(f"{coffee_with_milk.description()} costs ${coffee_with_milk.cost():.2f}")
    coffee_with_sugar = SugarDecorator(plain_coffee)
    print(f"{coffee_with_sugar.description()} costs ${coffee_with_sugar.cost():.2f}")
    fancy_coffee = WhippedCreamDecorator(SugarDecorator(MilkDecorator(plain_coffee)))
    print(f"{fancy_coffee.description()} costs ${fancy_coffee.cost():.2f}")
    another_fancy_coffee = MilkDecorator(WhippedCreamDecorator(plain_coffee))
    print(f"{another_fancy_coffee.description()} costs ${another_fancy_coffee.cost():.2f}")