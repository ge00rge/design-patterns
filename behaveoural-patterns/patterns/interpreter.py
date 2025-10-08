
# Where is interpreter pattern used?

# 1. Calculators: Interpreting mathematical expressions
#                 like 5 + 3 * 2 to get the correct result.

# 2. Programming Languages: Interpreting simple commands or scripts.

# 3. Regular Expressions: When searching for patterns in text, like
#    finding all words that start with “A.”

# 4. Chatbots: To understand simple commands from users, like “Turn on the lights.”

# Ex:


from abc import ABC, abstractmethod

class Expression(ABC):
    """Abstract base class for all expressions."""
    @abstractmethod
    def evaluate(self):
        pass

class Number(Expression):
    """Represents a number."""
    def __init__(self, value):
        self.value = value

    def evaluate(self):
        return self.value

class Add(Expression):
    """Represents an addition operation."""
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self):
        return self.left.evaluate() + self.right.evaluate()

# Client code
if __name__ == "__main__":
    # Expression: 1 + 2
    one = Number(1)
    two = Number(2)
    addition = Add(one, two)
    result = addition.evaluate()
    print(f"1 + 2 = {result}")  # Output: 1 + 2 = 3