# Before data classes
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __repr__(self):
#         return f"Person(name={self.name}, age={self.age})"
    
#     def __eq__(self, other):
#         if isinstance(other, Person):
#             return self.name == other.name and self.age == other.age
#         return False
    

# person: Person = Person("Alice", 30)
# print(person)


# with data classes
from dataclasses import dataclass

@dataclass(unsafe_hash=True)
class Person:
    name: str
    age: int


# Example usage
person1 = Person("Alice", 30)
person2 = Person("Bob", 25)
person3 = Person("Alice", 30)

print("person1               = ", person1)  # Output using __repr__
print("person1 == person2    = ", person1 == person2)  # Output using __eq__
print("person1 == person3    = ", person1 == person3)  # Output using __eq__

# Demonstrate hashing
person_set = {person1, person2}
print("person1 in person_set = ", person1 in person_set)  # True
print("person3 in person_set = ", person3 in person_set)  # True (because person1 and person3 are equal)

person_dict = {person1: "Alice's data"}
print("person_dict[person3]  = ", person_dict[person3]) # Access using person3 (equal to person1)

print(person1.__hash__())
person1.age = 40
print(person1.__hash__())
person1.age = 30
print(person1.__hash__())


