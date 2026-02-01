from abc import ABC

class Shape(ABC):
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        print(f"The area of rectangle is {self.length * self.breadth}.")


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        print(f"The area of square is {self.side * self.side}.")



class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print(f"The area of circle is {3.14 * self.radius * self.radius}.")

obj1 = Rectangle(10,20)
obj2 = Square(10)
obj3 = Circle(10)

for shape in (obj1, obj2, obj3):
    shape.area()
