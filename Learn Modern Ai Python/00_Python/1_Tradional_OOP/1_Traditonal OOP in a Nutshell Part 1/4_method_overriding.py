class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Animal Sound.."
    

class Dog(Animal):
    def __init__(self, name):
      super().__init__(name) # Call the parent class constructor

    def speak(self): # Overriding the parent method speak()
        return "Woof!"

# Create an instance of the Dog class
dog = Dog("Tommy")
print(f"{dog.name} says {dog.speak()}")  # Output: Buddy says Woof!