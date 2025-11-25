class Person:
    def __init__(self, name):
        self.name = name
        self.state = "idle"

    def running(self):
        self.state = "running"
        print(f"{self.name} is now running..")

    def walking(self):
        self.state = "walking"
        print(f"{self.name} is now walking..")

    def sleeping(self):
        self.state = "sleeping"
        print(f"{self.name} is now sleeping..")

    def show_state(self):
        print(f"{self.name} is now in {self.state} state..")



person1 = Person("Ali")
person1.show_state()
person1.walking()
person1.show_state()
person1.sleeping()
person1.show_state()