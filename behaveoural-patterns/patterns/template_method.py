# Ex:

# Imagine you have a recipe for baking a cake. The general steps
# are always the same:
# 1. Mix dry ingredients.
# 2. Mix wet ingredients.
# 3. Combine wet and dry ingredients

# However, the specific dry ingredients, wet ingredients, baking time,
# and type of frosting will change depending on whether you're making
# a chocolate cake, a vanilla cake, or a strawberry cake.

# The template method design pattern is like having this cake recipe
# (the template method) where the overall steps are defined, but some
# of the individual steps are left as "blanks" to be filled in by
# specific cake recipes (the concrete subclasses).

from abc import ABC, abstractmethod

class CakeBaker(ABC):
    """Abstract class defining the cake-baking template."""

    def bake_cake(self):
        """The template method."""
        self.mix_dry_ingredients()
        self.mix_wet_ingredients()
        self.combine_ingredients()
        self.pour_in_pan()
        self.bake()
        self.cool()
        self.add_frosting()
        print("Cake is ready!")

    def mix_dry_ingredients(self):
        print("Mixing basic dry ingredients (flour, sugar, etc.).")

    @abstractmethod
    def mix_wet_ingredients(self):
        pass  # To be implemented by subclasses

    def combine_ingredients(self):
        print("Combining wet and dry ingredients.")

    def pour_in_pan(self):
        print("Pouring batter into a pan.")

    @abstractmethod
    def bake(self):
        pass  # To be implemented by subclasses

    def cool(self):
        print("Cooling the cake.")

    @abstractmethod
    def add_frosting(self):
        pass  # To be implemented by subclasses

class ChocolateCakeBaker(CakeBaker):
    def mix_wet_ingredients(self):
        print("Mixing wet ingredients for chocolate cake (eggs, milk, oil, cocoa).")

    def bake(self):
        print("Baking chocolate cake at 350°F for 35 minutes.")

    def add_frosting(self):
        print("Adding chocolate frosting.")

class VanillaCakeBaker(CakeBaker):
    def mix_wet_ingredients(self):
        print("Mixing wet ingredients for vanilla cake (eggs, milk, butter, vanilla extract).")

    def bake(self):
        print("Baking vanilla cake at 325°F for 30 minutes.")

    def add_frosting(self):
        print("Adding vanilla buttercream frosting.")

# Usage
if __name__ == "__main__":
    chocolate_baker = ChocolateCakeBaker()
    print("Baking a Chocolate Cake:")
    chocolate_baker.bake_cake()
    print("\nBaking a Vanilla Cake:")
    vanilla_baker = VanillaCakeBaker()
    vanilla_baker.bake_cake()