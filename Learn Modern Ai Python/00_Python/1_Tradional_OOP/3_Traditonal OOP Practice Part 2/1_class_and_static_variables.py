class Bakery:
    type = "cake"

    def __init__(self, flavor, price):
        self.flavor = flavor
        self.price = price

    def update_cake_count(cls, count):
        cls.cake_count = count

    

# Accessing class varaibles
print(Bakery.type)

cake1 = Bakery("Chocolate", 23.00)
cake2 = Bakery("Vanilla", 22.00)

print(cake1.flavor)
print(cake2.flavor)

# Modifying
Bakery.type = "pastry"
print(cake1.type)


cake1.type = "cookie"
print(cake1.type)
print(cake2.type)


