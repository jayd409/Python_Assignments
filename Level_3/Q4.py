class Shape:
    def area(self):
        return 0

class Square(Shape):
    def __init__(self, length):
        self.length = length
    def area(self):
        return self.length * self.length

generic_shape = Shape()
print("Shape area:", generic_shape.area())

my_square = Square(5)
print("Square area:", my_square.area())