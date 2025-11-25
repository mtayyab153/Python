# Define the classes
class A:
    def greet(self):
        return "Hello from A"

class B(A):
    def greet(self):
        return "Hello from B"

class C(A):
    def greet(self):
        return "Hello from C"

class D(C, B):
    pass

# Create an instance of D
d = D()

# Check the MRO of class D
print(D.mro())  # Output: [<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>]

# Call the greet method
print(d.greet())  # Output: Hello from B



# Example with Diamond Inheritance
# Define the classes
class X:
    def greet(self):
        return "Hello from X"

class Y(X):
    def greet(self):
        return "Hello from Y"

class Z(X):
    def greet(self):
        return "Hello from Z"

class W(Y, Z):
    pass

# Create an instance of W
w = W()

# Check the MRO of class W
print(W.mro())  # Output: [<class '__main__.W'>, <class '__main__.Y'>, <class '__main__.Z'>, <class '__main__.X'>, <class 'object'>]

# Call the greet method
print(w.greet())  # Output: Hello from Y