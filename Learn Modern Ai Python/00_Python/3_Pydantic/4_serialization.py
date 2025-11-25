from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    is_active: bool = True

user = User(name="Bob", age=30)

# Model → JSON
user_json = user.model_dump_json()
print(user_json)
# Output: '{"name":"Bob","age":30,"is_active":true}'

# JSON → Model
new_user = User.model_validate_json('{"name":"Charlie","age":40}')
print(new_user.name)  # Output: "Charlie"
print(type(new_user))  # Output: <class 'int'>