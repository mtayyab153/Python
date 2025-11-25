from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str
    price: float = Field(..., gt=0)
    category: str = Field(..., min_length=3, max_length=50)


# ok
product1 = Product(name='Laptop', price=99.99, category='Electronics')
print(product1.name)
print(product1.price)
print(product1.category)


# not work
product2 = Product(name='Laptop', price=0, category='Electronics')
print(product1.name)
print(product1.price)
print(product1.category)