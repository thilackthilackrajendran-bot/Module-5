class Session:
    def __init__(self):
        self.state = "Active"
        print(f"Session initialized: {self.state}")

    def __del__(self):
        print("Session object destroyed.")


current = Session()
del current
