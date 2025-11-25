from pydantic import BaseModel

class Address(BaseModel):
    city: str
    country: str


class UserProfile(BaseModel):
    name: str
    address: Address


profile = UserProfile(
    name="Alice",
    address={"city":"New York", "country":"USA"}
)
print(profile.name)
print(profile.address.city)
print(profile.address.country)



