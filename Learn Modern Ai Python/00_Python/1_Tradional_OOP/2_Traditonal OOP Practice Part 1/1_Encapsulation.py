class Car:
    def __init__(self, color, speed):
        self.color = color
        self.__speed = speed

    def accelerate(self):
        self.__speed += 10

    def get_speed(self):
        return self.__speed
    

car = Car("red", 80)
print("Speed Before Accleraing: ", car.get_speed())
car.accelerate()
print("Speed After Accleraing: ", car.get_speed())
# print(car._Car__speed)
# print(car._test)