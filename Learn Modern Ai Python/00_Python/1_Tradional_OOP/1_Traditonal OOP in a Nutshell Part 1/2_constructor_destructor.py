class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def __del__(self):
        print(f"{self.brand} is destroyed...")


my_car = Car("Toyota", "Corolla")
# del my_car