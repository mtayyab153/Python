from pydantic import BaseModel, EmailStr, field_validator

class User(BaseModel):
    name: str
    email: EmailStr

    @field_validator("name")
    def name_must_not_be_empty(cls, value):
        if not value.strip():
            raise ValueError("Name cannot be empty!")
        return value

# Valid user
user = User(name="David", email="david@example.com")
print(user)

# invlaid user
User(name=" ", email="invalid_email")