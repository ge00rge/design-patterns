# Imagine you're drawing a lot of trees in a forest.
# Each tree might have similar characteristics like leaf color, texture,
# and trunk thickness, but their position on the screen will be different.
# Storing all this information for every single tree object can be memory-intensive,
# especially if you have thousands or millions of trees.

# The Flyweight pattern helps you optimize memory usage by sharing the common,
# intrinsic parts of objects (like the tree's appearance) among multiple instances,
# while keeping the unique, extrinsic parts (like the tree's position) separate.

# Ex:

# The Flyweight: Represents the intrinsic state (shared)
class TreeType:
    def __init__(self, name, color, texture):
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self, x, y):
        print(f"Drawing {self.name} tree at ({x}, {y}) with color {self.color} and texture {self.texture}")

# The Flyweight Factory: Manages and provides flyweight objects
class TreeFactory:
    tree_types = {}

    @staticmethod
    def get_tree_type(name, color, texture):
        key = (name, color, texture)
        if key not in TreeFactory.tree_types:
            TreeFactory.tree_types[key] = TreeType(name, color, texture)
        return TreeFactory.tree_types[key]

# The Client: Creates and manages the extrinsic state (unique)
class Forest:
    def __init__(self):
        self._trees = []

    def plant_tree(self, name, color, texture, x, y):
        tree_type = TreeFactory.get_tree_type(name, color, texture)
        self._trees.append((tree_type, x, y))

    def draw_forest(self):
        for tree, x, y in self._trees:
            tree.draw(x, y)

# Client code
if __name__ == "__main__":
    forest = Forest()

    # Notice we are using the same tree types multiple times
    forest.plant_tree("Oak", "Green", "Rough", 10, 20)
    forest.plant_tree("Maple", "Red", "Smooth", 30, 40)
    forest.plant_tree("Oak", "Green", "Rough", 50, 60)
    forest.plant_tree("Pine", "Green", "Needles", 70, 80)
    forest.plant_tree("Oak", "Green", "Rough", 90, 100)
    forest.plant_tree("Maple", "Red", "Smooth", 110, 120)

    forest.draw_forest()

    print(f"\nNumber of TreeType objects created: {len(TreeFactory.tree_types)}")