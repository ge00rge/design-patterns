# Used in:

# - Event Listeners in UI frameworks.
# - Realtime Systems (e.g., chat apps, stock price updates).
# - Pub/Sub Systems (e.g., notifications or messaging).

# Ex:

class WeatherStation:
    def __init__(self):
        self._temperature = None
        self._humidity = None
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def set_measurements(self, temperature, humidity):
        self._temperature = temperature
        self._humidity = humidity
        self.notify_observers()

    def notify_observers(self):
        for observer in self._observers:
            observer.update(self._temperature, self._humidity)


class Display:
    @staticmethod
    def update(self, temperature, humidity):
        print(f"Current Temperature: {temperature}°C, Humidity: {humidity}%")


class Logger:
    @staticmethod
    def update(self, temperature, humidity):
        with open("weather_log.txt", "a") as f:
            f.write(f"Temperature: {temperature}°C, Humidity: {humidity}%, Time: Now\n")
        print("Weather data logged.")


# Usage
weather_station = WeatherStation()
display = Display()
logger = Logger()

weather_station.attach(display)
weather_station.attach(logger)

weather_station.set_measurements(25, 60)
# Output:
# Current Temperature: 25°C, Humidity: 60%
# Weather data logged.

weather_station.set_measurements(28, 65)
# Output:
# Current Temperature: 28°C, Humidity: 65%
# Weather data logged.

weather_station.detach(logger)

weather_station.set_measurements(30, 70)
# Output:
# Current Temperature: 30°C, Humidity: 70%