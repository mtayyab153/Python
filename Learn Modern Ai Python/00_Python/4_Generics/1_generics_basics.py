# from typing import TypeVar


# T = TypeVar("T", int, float)


# def double(value: T) -> T:
#     return value * 2

# print(double(3))
# print(double(3.3))
# print(double('hi'))


from typing import TypeVar, List


T = TypeVar('T', bound=int | str)  # Declare a generic type

def first_item(items: List[T]) -> T:  # Returns the correct type
    return items[0]

print(first_item([1, 2, 3]))       # Output: int
print(first_item(["a", "b"]))      # Output: str
# print(first_item([1.0, 2.0, 3.0])) # Uncomment to see error

