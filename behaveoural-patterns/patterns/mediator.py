# It’s common to have multiple objects that communicate with each
# other to achieve a common goal. However, direct communication
# between a large number of objects can lead to a tangled web of
# dependencies, making the code difficult to understand, maintain,
# and extend.

# The mediator acts as a communication hub, routing messages between
# objects and controlling the flow of communication.

# This helps to reduce the complexity of the system and improve its
# maintainability.

# Ex:

# Imagine a group of people chatting in a room. Without a mediator,
# each person would talk directly to everyone else. This can get messy
# and confusing, like trying to follow multiple conversations at once.

# Now, imagine if there's a designated person in the room – the
# mediator – who everyone talks to. If one person wants to say something,
# they tell the mediator, and the mediator then relays the message to the
# appropriate people.

from abc import ABC, abstractmethod


class Person(ABC):
    """An abstract colleague who communicates through the mediator."""
    def __init__(self, name, mediator):
        self.name = name
        self.mediator = mediator

    @abstractmethod
    def send(self, message):
        pass

    @abstractmethod
    def receive(self, message, sender):
        pass

class ChatMediator(ABC):
    """An abstract mediator that defines the interface for communication."""
    @abstractmethod
    def add_person(self, person):
        pass

    @abstractmethod
    def send_message(self, message, sender):
        pass

class ConcreteChatMediator(ChatMediator):
    """A concrete mediator that controls the communication between people."""
    def __init__(self):
        self._people = []

    def add_person(self, person):
        self._people.append(person)

    def send_message(self, message, sender):
        for person in self._people:
            if person != sender:
                person.receive(message, sender.name)




class ConcretePerson(Person):
    """A concrete colleague who can send and receive messages."""
    def send(self, message):
        print(f"{self.name} says: {message}")
        self.mediator.send_message(message, self)

    def receive(self, message, sender):
        print(f"{self.name} received '{message}' from {sender}")



# Client code
if __name__ == "__main__":
    mediator = ConcreteChatMediator()

    alice = ConcretePerson("Alice", mediator)
    bob = ConcretePerson("Bob", mediator)
    charlie = ConcretePerson("Charlie", mediator)

    mediator.add_person(alice)
    mediator.add_person(bob)
    mediator.add_person(charlie)

    alice.send("Hello everyone!")
    bob.send("Hi Alice!")
    charlie.send("Nice to join the chat.")