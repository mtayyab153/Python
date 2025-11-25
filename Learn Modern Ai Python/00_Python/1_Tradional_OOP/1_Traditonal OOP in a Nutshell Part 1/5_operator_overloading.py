class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)
    
    def __str__(self):
        return f"Point({self.x}, {self.y})"
        

point_1 = Point(1,3)
point_2 = Point(3, 5)
point_3 = point_1 + point_2
print(point_3)