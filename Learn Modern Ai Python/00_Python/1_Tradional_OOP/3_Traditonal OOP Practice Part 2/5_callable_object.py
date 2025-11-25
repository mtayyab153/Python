class MyClass:
    def __call__(self):
        print("I am callable..")


obj = MyClass()
obj()


def say_hello():
    print("Hello..")

class Testing:
    def __call__(self):
        pass

print(callable(say_hello))

obj = Testing()
print(callable(obj))

print(callable("hello"))