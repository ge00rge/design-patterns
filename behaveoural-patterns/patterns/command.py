# Ex:

# Suppose you are living in an automated house in which with the
# help of a remote controller you can turn on lights , AC , speaker , TV etc.

# So you are someone who invokes/generates a command with the help of remote
# controller now this command from remote controller goes to the system from
# which you are willing to get output , and this is how command execution
# takes place .

# Now here you as a client or sender of request is completely unaware of how
# this command is being executed , this is something that we can implement
# using Command Design Pattern. It also takes care of how these commands
# are executed and in order they are given .

from abc import abstractmethod, ABC

class ElectronicDevice(ABC):
    """Receiver interface: Defines the operations that concrete devices can perform."""
    @abstractmethod
    def on(self):
        pass

    @abstractmethod
    def off(self):
        pass

class Light(ElectronicDevice):
    """Concrete receiver: Implements the device-specific operations."""
    def on(self):
        print("Light is on")

    def off(self):
        print("Light is off")

class AC(ElectronicDevice):
    """Concrete receiver: Implements the device-specific operations."""
    def on(self):
        print("AC is on")

    def off(self):
        print("AC is off")




class Command(ABC):
    """Abstract base class for all commands."""
    @abstractmethod
    def execute(self):
        pass


class TurnOnCommand(Command):
    """Concrete command to turn a device on."""
    def __init__(self, device):
        self.device = device

    def execute(self):
        self.device.on()

class TurnOffCommand(Command):
    """Concrete command to turn a device off."""
    def __init__(self, device):
        self.device = device

    def execute(self):
        self.device.off()


class RemoteController:
    """Invoker: Asks the command to carry out the request."""
    def __init__(self):
        self._commands = []  # To store the sequence of commands

    def set_command(self, command):
        self._commands.append(command)

    def press_button(self):
        if self._commands:
            for command in self._commands:
                command.execute()
            self._commands = []  # Clear the executed commands
        else:
            print("No commands to execute.")


# Client code (You in the automated house)
if __name__ == "__main__":
    light = Light()
    ac = AC()


    turn_on_light = TurnOnCommand(light)
    turn_off_light = TurnOffCommand(light)
    turn_on_ac = TurnOnCommand(ac)
    turn_off_ac = TurnOffCommand(ac)



    remote = RemoteController()

    # You press buttons on the remote to set commands
    print("Setting up commands on the remote...")
    remote.set_command(turn_on_light)
    remote.set_command(turn_on_ac)

    print("\nPressing the 'Execute' button on the remote...")
    remote.press_button()