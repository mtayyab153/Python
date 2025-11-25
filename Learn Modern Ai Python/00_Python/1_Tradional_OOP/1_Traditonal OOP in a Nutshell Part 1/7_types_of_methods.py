class Human:
    specie = "Homo Sapiens"

    @classmethod
    def get_specie(cls):
        return cls.specie
    

print(Human.get_specie())
Human.specie = "Test"

print(Human.get_specie())

human = Human()
print(human.get_specie())
human.specie = "Test2"
print(human.__dir__())
print(Human.__dir__)



class Human:
    @staticmethod
    def breathe():
        print("Breathing...")

Human.breathe()