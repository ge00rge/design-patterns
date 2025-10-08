# It allows an object to save its current state (or part of its
# state) so that it can be restored later without violating the
# rules of encapsulation.

# The Memento Pattern is useful when you need to “undo” changes or
# revert an object back to a previous state.

# Ex:

# let's think about a simple text editor. You type some text,
# and you want to be able to undo your changes. The memento pattern
# can help with this.



class TextEditor:
    """The Originator: Represents the text editor."""
    def __init__(self):
        self.text = ""

    def type(self, words):
        self.text += words + " "
        print(f"Typed: {self.text}")

    def save(self):
        """Creates a Memento containing the current text."""
        return TextMemento(self.text)

    def restore(self, memento):
        """Restores the text from a Memento."""
        self.text = memento.text
        print(f"Restored: {self.text}")





class TextMemento:
    """The Memento: Stores the internal state (text) of the TextEditor."""
    def __init__(self, text):
        self.text = text

class History:
    """The Caretaker: Stores Mementos (save points)."""
    def __init__(self):
        self._history = []

    def push(self, memento):
        self._history.append(memento)

    def pop(self):
        if self._history:
            return self._history.pop()
        return None


# Client code (Using the text editor)
if __name__ == "__main__":
    editor = TextEditor()
    history = History()

    # Type something
    editor.type("Hello")
    history.push(editor.save())

    # Type more
    editor.type("world")
    history.push(editor.save())

    # Oops, made a mistake, undo!
    print("\nUndoing...")
    undo_state = history.pop()
    if undo_state:
        editor.restore(undo_state)

    # Type something again after undo
    editor.type("again")
    history.push(editor.save())

    # Undo again
    print("\nUndoing again...")
    undo_state = history.pop()
    if undo_state:
        editor.restore(undo_state)