# Benefits:
# - controlled access to a sole instance.
# - is an improvement over global variables.

# Ex:

class DatabaseConnection:
    _instance = None
    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(DatabaseConnection, cls).__new__(cls, *args, **kwargs)
            cls._instance._connection = None  # Initialize connection
            cls._instance._connect()
        return cls._instance
    def _connect(self):
        # Simulate database connection
        print("Establishing database connection...")
        self._connection = "Connection established!" 


# - In the example above we have the class to create a connection against a db
# - This class can be instanced in the main script where the API is started.