# compositon -> strong 'has a' relationship, tight coupling
class Engine:
    def start(self):
        return "Engine starting.."
    

class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        return f"Car staring : {self.engine.start()}"
    


# Aggregation
class Department:
    def __init__(self, name):
        self.name = name

    
class University:
    def __init__(self, name):
        self.name = name
        self.departments = []

    def add_department(self, department):
        self.departments.append(department)