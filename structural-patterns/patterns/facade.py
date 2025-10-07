# The Facade pattern is like a user-friendly front desk to a big hotel.
# Imagine you walk into the lobby and need several services like room service,
# laundry, and booking a taxi. Instead of finding each department on your own,
# you simply go to the front desk and ask for what you need.
# The front desk staff handles everything behind the scenes while making it easy for you.

# In software, the Facade acts the same way. It provides a simple way to interact with a
# system that might have a lot of different parts working in the background.

# Ex:

# Subsystem Components (Hotel Departments)
class RoomService:
    def order_food(self, dish):
        print(f"Room Service: Preparing and delivering '{dish}' to your room.")
        return f"Order for '{dish}' placed."

    def request_cleaning(self):
        print("Room Service: Notifying housekeeping for room cleaning.")
        return "Cleaning requested."

class LaundryService:
    def submit_laundry(self, items):
        print(f"Laundry Service: Receiving items: {', '.join(items)} for washing.")
        return f"Laundry for {len(items)} items submitted."

    def request_pickup(self):
        print("Laundry Service: Arranging for laundry pickup from your room.")
        return "Laundry pickup scheduled."


# The Facade: The Hotel Front Desk
class HotelFrontDesk:
    def __init__(self):
        self.room_service = RoomService()
        self.laundry_service = LaundryService()

    def request_room_service(self, dish):
        print("Front Desk: Forwarding your room service request.")
        return self.room_service.order_food(dish)

    def request_laundry(self, items):
        print("Front Desk: Processing your laundry request.")
        self.laundry_service.request_pickup()
        return self.laundry_service.submit_laundry(items)



# Client (The Hotel Guest)
if __name__ == "__main__":
    front_desk = HotelFrontDesk()

    print("\n--- Guest requests ---")
    food_order_status = front_desk.request_room_service("Pizza")
    print(f"Guest: Room service status - {food_order_status}")

    laundry_status = front_desk.request_laundry(["Shirt", "Pants", "Socks"])
    print(f"Guest: Laundry status - {laundry_status}")

