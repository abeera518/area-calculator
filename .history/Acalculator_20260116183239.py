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
    