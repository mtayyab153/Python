# python doesn't enforce access modifiers but we use naming conventions for readibility.

class Father:
    def __init__(self):
        self._secret_location = "Under the old oak tree"  # Protected attribute

    def _where_i_hide_the_gold(self):
        return f"The gold is hidden at: {self._secret_location}"
    

class Son(Father): #  Inheritance
  pass


son = Son()
print(son._where_i_hide_the_gold()) # Accessing protected method from parent


# 🧑‍🦳 The Curious Relative Living in Paris France
class Relatives:
    def __init__(self):
        self.father = Father()

    def try_access_secret(self):
            print(self.father._secret_location)  # ⚠️ Not recommended, still accessible
            print(self.father._where_i_hide_the_gold())  # ⚠️ Technically works, but discouraged


print("\n---- RELATIVE'S ACCESS ----")
relative = Relatives()
relative.try_access_secret()
