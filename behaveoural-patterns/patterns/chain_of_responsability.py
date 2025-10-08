# Ex:

# Suppose you are an employee in a company now you give a request of
# some approval to your manager if they can approve it , then you can get
# response from them otherwise the request is passed to senior manager ,
# if they can approve it , then you can get response otherwise it goes to
# next person or level , so here you as an employee is completely unaware of
# how your request is getting approved and how multiple people are handling
# your request , this is Chain Responsibility Pattern.


from abc import ABC, abstractmethod

class ApprovalHandler(ABC):
    """Abstract handler for approval requests."""

    def __init__(self, successor=None):
        self.successor = successor

    @abstractmethod
    def handle_request(self, amount):
        pass

class Manager(ApprovalHandler):
    """Concrete handler for manager approvals."""

    def handle_request(self, amount):
        if amount <= 1000:
            print(f"Manager approved the request of amount: ${amount}")
            return True
        elif self.successor:
            print(f"Manager cannot approve the request of amount: ${amount}. Passing to senior manager.")
            return self.successor.handle_request(amount)
        else:
            print(f"Request of amount: ${amount} cannot be approved.")
            return False

class SeniorManager(ApprovalHandler):
    """Concrete handler for senior manager approvals."""

    def handle_request(self, amount):
        if amount <= 5000:
            print(f"Senior Manager approved the request of amount: ${amount}")
            return True
        elif self.successor:
            print(f"Senior Manager cannot approve the request of amount: ${amount}. Passing to director.")
            return self.successor.handle_request(amount)
        else:
            print(f"Request of amount: ${amount} cannot be approved.")
            return False

class Director(ApprovalHandler):
    """Concrete handler for director approvals."""

    def handle_request(self, amount):
        if amount <= 10000:
            print(f"Director approved the request of amount: ${amount}")
            return True
        else:
            print(f"Director cannot approve the request of amount: ${amount}. Request denied.")
            return False

# Client code
if __name__ == "__main__":
    manager = Manager()
    senior_manager = SeniorManager()
    director = Director()

    # Set up the chain of responsibility
    manager.successor = senior_manager
    senior_manager.successor = director

    # Employee makes requests
    employee_requests = [500, 2500, 8000, 15000]

    for amount in employee_requests:
        print(f"\nEmployee submits a request for ${amount}")
        manager.handle_request(amount)