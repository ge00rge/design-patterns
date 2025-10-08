# Ex:

# Imagine you have a travel app that needs to calculate the best
# route between two points. There isn't just one way to do this!
# You could: Drive (Calculate based on road networks and speed limits),
# Take public transport (Calculate based on bus/train schedules
# and connections) , Walk (Calculate based on pedestrian paths and
# walking speed)

# The strategy design pattern is like having different
# "strategies" or algorithms for calculating the route,
# and your app can choose which strategy to use at any time without
# knowing the specific details of each calculation.

from abc import ABC, abstractmethod

class RouteCalculator(ABC):
    """Abstract base class for route calculation strategies."""
    @abstractmethod
    def calculate_route(self, start, end):
        pass


class DrivingRoute(RouteCalculator):
    def calculate_route(self, start, end):
        return f"Calculating driving route from {start} to {end}."

class PublicTransportRoute(RouteCalculator):
    def calculate_route(self, start, end):
        return f"Calculating public transport route from {start} to {end}."

class WalkingRoute(RouteCalculator):
    def calculate_route(self, start, end):
        return f"Calculating walking route from {start} to {end}."


class Navigator:
    """Context: Uses a specific routing strategy."""
    def __init__(self, router):
        self.router = router

    def get_route(self, start, end):
        return self.router.calculate_route(start, end)


# Usage
if __name__ == "__main__":
    madrid = "Madrid"
    barcelona = "Barcelona"

    driving_navigator = Navigator(DrivingRoute())
    public_transport_navigator = Navigator(PublicTransportRoute())
    walking_navigator = Navigator(WalkingRoute())

    print(driving_navigator.get_route(madrid, barcelona))
    # Output: Calculating driving route from Madrid to Barcelona.

    print(public_transport_navigator.get_route(madrid, barcelona))
    # Output: Calculating public transport route from Madrid to Barcelona.

    print(walking_navigator.get_route(madrid, barcelona))
    # Output: Calculating walking route from Madrid to Barcelona.

    # You can easily switch strategies at runtime:
    navigator = Navigator(DrivingRoute())
    print(navigator.get_route("Home", "Work"))
    # Output: Calculating driving route from Home to Work.

    navigator.router = PublicTransportRoute()
    print(navigator.get_route("Home", "Work"))
    # Output: Calculating public transport route from Home to Work.