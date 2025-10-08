# Think of it as having different modes for an object.

#  In each mode, the same action might lead to a different outcome.
#  The object itself manages which state it's in and how it transitions
#  between states.

# Promotes clean code by avoiding large conditional statements and
# promoting the Single Responsibility Principle (SRP) and the Open/Closed
# Principle (OCP).

# Ex:

# Imagine a simple music player. It can be in different states:
# Playing, Paused, or Stopped. The actions you can perform
# (like pressing the play button) will have different results
# depending on the current state of the player.


from abc import ABC, abstractmethod

class MusicPlayerState(ABC):
    """Abstract base class for music player states."""
    def __init__(self, player):
        self.player = player

    @abstractmethod
    def play(self):
        pass

    @abstractmethod
    def pause(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class PlayingState(MusicPlayerState):
    def play(self):
        print("Already playing.")

    def pause(self):
        print("Pausing the music.")
        self.player.change_state(PausedState(self.player))

    def stop(self):
        print("Stopping the music.")
        self.player.change_state(StoppedState(self.player))

class PausedState(MusicPlayerState):
    def play(self):
        print("Resuming playback.")
        self.player.change_state(PlayingState(self.player))

    def pause(self):
        print("Already paused.")

    def stop(self):
        print("Stopping the music.")
        self.player.change_state(StoppedState(self.player))

class StoppedState(MusicPlayerState):
    def play(self):
        print("Starting playback.")
        self.player.change_state(PlayingState(self.player))

    def pause(self):
        print("Cannot pause when stopped.")

    def stop(self):
        print("Already stopped.")


class MusicPlayer:
    """Context: The object whose behavior changes based on its state."""
    def __init__(self):
        self._state = StoppedState(self)

    def change_state(self, new_state):
        self._state = new_state

    def play(self):
        self._state.play()

    def pause(self):
        self._state.pause()

    def stop(self):
        self._state.stop()


# Client code (Using the music player)
if __name__ == "__main__":
    player = MusicPlayer()

    player.play()   # Output: Starting playback.
    player.pause()  # Output: Pausing the music.
    player.play()   # Output: Resuming playback.
    player.stop()   # Output: Stopping the music.
    player.pause()  # Output: Cannot pause when stopped.
    player.stop()  # Output: Already stopped.
    player.play()   # Output: Starting playback.