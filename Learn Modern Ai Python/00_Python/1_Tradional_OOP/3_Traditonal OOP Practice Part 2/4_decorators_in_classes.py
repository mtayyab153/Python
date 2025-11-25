# def greet(func):
#     def wrapper():
#         print("Start..")
#         func()
#         print("End..")
#     return wrapper

# @greet
# def hello():
#     print("Hello")

# hello()


# def decorate(func):
#     def wrapper(*args, **kwargs):
#         print("start...")
#         func(*args, **kwargs)
#         print("end...")
#     return wrapper
# @decorate
# def add(a, b):
#     print(a + b)
# add(1,3)



# def add_sprinkles(func):
#     def wrapper(*args, **kwargs):
#         print("Sprinles added...")
#         func(*args, **kwargs)
#     return wrapper


# def add_fudge(func):
#     def wrapper(*args, **kwargs):
#         print("Fudge added..")
#         func(*args, *kwargs)
#     return wrapper

# @add_sprinkles
# @add_fudge
# def get_ice_cream(flavor):
#     print(f"Here is your {flavor} ice cream 🍦")

# get_ice_cream("vanilla")











import time

def timer(func):
    def wrapper():
        print("outer s")
        start = time.time()
        func()
        end = time.time()
        print(f"Total time: {end - start}")
    return wrapper

def timer2(func):
    def wrapper():
        print("Second Dec Start..")
        func()
        print("Second  End..")
    return wrapper


@timer
@timer2
def slow_function():
    time.sleep(5)
    print("Done..")

slow_function()





