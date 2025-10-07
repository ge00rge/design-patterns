# When an object has many optional or mandatory parameters,
# using a standard constructor can become confusing and error-prone.

# The Builder Pattern provides a clear, step-by-step approach to object creation,
# making it easier to set only the necessary properties without
# worrying about parameter order.


# Ex: 

# So, instead of using a constructor

class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.year = None
        self.color = "Default (Black/White)"
        self.has_gps = False
        self.has_autopilot = False


car_basic_1 = Car('Toyota', 'Camry', 1991)
print(car_basic_1)

# We can use:

class CarBuilder:
    def __init__(self, make, model):
        # Initialize the Product object
        self.car = Car(make, model)

    def set_year(self, year):
        # Set an optional property
        self.car.year = year
        return self # IMPORTANT: Returns self for chaining

    def set_color(self, color):
        # Set an optional property
        self.car.color = color
        return self # IMPORTANT: Returns self for chaining

    def add_gps(self):
        # Set a boolean flag
        self.car.has_gps = True
        return self

    def add_autopilot(self):
        # Set another boolean flag
        self.car.has_autopilot = True
        return self
    
    def build(self):
        # Final step: returns the constructed Product
        return self.car


car_basic_2 = CarBuilder('Toyota', 'Camry').set_year(2023).set_color('Silver').build()
print(car_basic_2)

# Advantages:

# 1. Simplifies Object Construction with Many Parameters

# 2. Supports method chaining, makes the code more intuitive and readable, as it provides a logical, step-by-step process for setting attributes

# 3. Handles Optional Parameters Gracefully

# 4. Easier to Extend

