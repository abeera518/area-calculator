from abc import ABC, abstractmethod, 

class polygon(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass 
    def sides(self):
        pass

class Rectangle(polygon):
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width
    def perimeter(self):
        return 2 * (self.__length + self.__width)

    def sides(self):
        return 4
class Square(polygon):
    def __init__(self, side):
        self.__side = side

    def area(self):
        return self.__side ** 2

    def perimeter(self):
        return 4 * self.__side

    def sides(self):
        return 4
class Triangle(polygon):
    def __init__(self, side1, side2, side3, height):
        self.__side1 = side1
        self.__side2 = side2
        self.__side3 = side3
        self.__height = height

    def area(self):
        # Assuming side1 is the base
        return 0.5 * self.__side1 * self.__height

    def perimeter(self):
        return self.__side1 + self.__side2 + self.__side3

    def sides(self):
        return 3
Shapes=[Rectangle(4, 5), Square(6), Triangle(3, 4, 5, 4)]

for shape in Shapes:
    print(f"Area: {shape.area()}")
    print(f"Perimeter: {shape.perimeter()}")
    print(f"Sides: {shape.sides()}")
    print()abstractmethod