class EnforceHelloMeta(type):
    def __new__(cls, name, bases, attrs):
        if "say_hello" not in attrs:
            raise TypeError(f"{name} must define say_hello()")
        
        if not name.startswith("A"):
            raise ValueError("Class name must start with 'A'")
        
        return super().__new__(cls, name, bases, attrs)
        # return type(name, bases, attrs)
    

class Animal(metaclass=EnforceHelloMeta):
    def say_hello(self):
        print("Animal hello..")

obj = Animal()

# class Anaconda(metaclass=EnforceHelloMeta):
#     pass


class Dog(metaclass=EnforceHelloMeta):
    def say_hello(self):
        pass

obj = Dog()