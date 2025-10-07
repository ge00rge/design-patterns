#  This pattern is particularly useful when both the abstraction (the high-level logic)
#  and the implementation (the low-level details) need to change,
#  but you don’t want changes in one part to ripple through the other.

#  The result is code that’s flexible, extendable, and easy to maintain.

# Nice analogy:

#    Imagine you’re running an online payment system with different payment methods
#    like Credit Cards and PayPal.

#    You also have different banks that process these payments.
#    Without the Bridge pattern, you might end up creating classes like CreditCardWithBankA,
#    CreditCardWithBankB, PayPalWithBankA, etc. It quickly becomes a tangled mess.

#    Instead, you can apply the Bridge pattern, where you define payment methods and
#    banks separately, and “bridge” them together, allowing them to change independently.


# Ex:

from abc import ABC, abstractmethod

# The Implementation: Defines the interface for payment processors (Banks)
class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass

# Concrete Implementations of Payment Processors (Banks)
class BankAProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Bank A: Processing payment of ${amount}")
        return True  # Simulate successful processing

class BankBProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Bank B: Processing payment of ${amount} with extra security checks.")
        return True

class BankCProcessor(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Bank C: Initiating payment of ${amount} via their secure gateway.")
        return True

# The Abstraction: Defines the interface for payment methods
class PaymentMethod(ABC):
    def __init__(self, payment_processor: PaymentProcessor):
        self.payment_processor = payment_processor

    @abstractmethod
    def process(self, amount):
        pass

# Refined Abstractions: Concrete Payment Methods
class CreditCardPayment(PaymentMethod):
    def process(self, amount):
        print("Processing credit card payment...")
        return self.payment_processor.process_payment(amount)

class PayPalPayment(PaymentMethod):
    def process(self, amount):
        print("Processing PayPal payment...")
        return self.payment_processor.process_payment(amount)

class ApplePayPayment(PaymentMethod):
    def process(self, amount):
        print("Processing Apple Pay payment...")
        return self.payment_processor.process_payment(amount)

# Client code
if __name__ == "__main__":
    bank_a = BankAProcessor()
    bank_b = BankBProcessor()
    bank_c = BankCProcessor()

    credit_card_bank_a = CreditCardPayment(bank_a)
    paypal_bank_b = PayPalPayment(bank_b)
    apple_pay_bank_c = ApplePayPayment(bank_c)
    credit_card_bank_c = CreditCardPayment(bank_c) # Credit Card processed by Bank C

    print("\n--- Processing Payments ---")
    credit_card_bank_a.process(100)
    paypal_bank_b.process(50)
    apple_pay_bank_c.process(75)
    credit_card_bank_c.process(200)

    print("\n--- Dynamically changing the bank for a payment method ---")
    paypal_bank_a = PayPalPayment(bank_a) # Now PayPal will be processed by Bank A
    paypal_bank_a.process(30)
