
#  whether you’re dealing with a single object or a collection of objects,
#  you interact with both in the same way.

#  Consider how file systems work. You have folders that can contain either
#  files or other folders. A folder acts as a container, while files are the
#  leaf elements — they don’t contain anything inside them. You want to be
#  able to perform actions (like Display()) on individual files, but also on
#  folders and all their contents. This part-whole hierarchy is exactly where
#  the Composite Pattern shines.


# Ex:
from abc import ABC, abstractmethod

class Item(ABC):
    @abstractmethod
    def get_size(self):
        pass

class SingleItem(Item):
    def __init__(self, name, size):
        self.name = name
        self.size = size
    def get_size(self):
        return self.size
    def __str__(self):
        return f"Item: {self.name} (Size: {self.size})"

class Box(Item):
    def __init__(self, name):
        self.name = name
        self.items = []
    def add(self, item):
        self.items.append(item)
    def remove(self, item):
        self.items.remove(item)
    def get_size(self):
        total_size = 0
        for item in self.items:
            total_size += item.get_size()
        return total_size
    def __str__(self):
        content = ", ".join(str(item) for item in self.items)
        return f"Box: {self.name} (Contains: {content})"


# Client code
if __name__ == "__main__":
    book1 = SingleItem("The Hitchhiker's Guide to the Galaxy", 5)
    toy_car = SingleItem("Red Racer", 2)
    toy_robot = SingleItem("Bolt", 3)
    small_box = Box("Small Box")
    small_box.add(toy_car)
    small_box.add(toy_robot)
    large_box = Box("Large Box")
    large_box.add(book1)
    large_box.add(small_box)
    print(book1)
    print(small_box)
    print(large_box)
    print(f"\nSize of {book1.name}: {book1.get_size()}")
    print(f"Size of {small_box.name}: {small_box.get_size()}")
    print(f"Size of {large_box.name}: {large_box.get_size()}")