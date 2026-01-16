from abc import ABC, abstractmethod, 

class polygon(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass abstractmethod
    def sides(self):
        pass

class Rectangle(polygon):