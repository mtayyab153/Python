from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    
    def test(self):
        print("hello")

class Car(Vehicle):
    pass

v = Vehicle()
# gives error because car class haven't override abstract method
car = Car()
# car.start()

class Truck(Vehicle):
    def start(self):
        return "Truck Started.."
    

truck = Truck()
print(truck.start())


