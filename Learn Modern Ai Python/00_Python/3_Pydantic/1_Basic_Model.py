from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    is_active: bool = True


# ok
user = User(name='joe', age=18) 
print(user.name)
print(user.age)
print(user.is_active)

# not work
user = User(name='doe', age='eighteen')
print(user.name)
print(user.age)
print(user.is_active)