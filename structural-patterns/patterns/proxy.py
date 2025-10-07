# The proxy object controls the access to the real object, adding a
#  layer of functionality, such as logging, caching, or access control.

# Ex:

# Imagine you have a SensitiveDataFetcher that can retrieve confidential information.
# You want to control who can access this data and also log every access attempt.

import time

# The Real Subject: Fetches sensitive data
class SensitiveDataFetcher:
    def __init__(self):
        print("SensitiveDataFetcher initialized (can be a costly operation).")
        time.sleep(1)  # Simulate some setup

    def fetch_data(self):
        print("SensitiveDataFetcher: Fetching confidential data.")
        return "VERY SECRET DATA"

# The Proxy: Controls access and adds logging
class SecureDataFetcherProxy:
    def __init__(self, user_role):
        self.real_fetcher = None
        self.user_role = user_role

    def fetch_data(self):
        print(f"Proxy: Access attempt by user with role '{self.user_role}'.")

        if self.user_role == "admin":
            if self.real_fetcher is None:
                self.real_fetcher = SensitiveDataFetcher()
            data = self.real_fetcher.fetch_data()
            print("Proxy: Access granted. Data retrieved and logged.")
            return f"[LOGGED] {data}"
        else:
            print("Proxy: Access denied. Insufficient privileges.")
            return "Access Denied"

# Client code
if __name__ == "__main__":
    admin_user = SecureDataFetcherProxy("admin")
    regular_user = SecureDataFetcherProxy("user")

    print("\n--- Admin User Access ---")
    admin_data = admin_user.fetch_data()
    print(f"Admin Data: {admin_data}")

    print("\n--- Regular User Access ---")
    regular_data = regular_user.fetch_data()
    print(f"Regular User Data: {regular_data}")

    print("\n--- Admin User Access Again (Real object already created) ---")
    admin_data_again = admin_user.fetch_data()
    print(f"Admin Data (Again): {admin_data_again}")