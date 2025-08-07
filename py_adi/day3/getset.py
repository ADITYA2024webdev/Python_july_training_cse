# class Person:
#     def __init__(self, name):
#         self.name = name
#     def setName(self,name):
#         self.name=name
#     def getName(self):
#         return self.name
#     def getPreviousName(self):
#         return self.previous_name
# person =Person("soma")
# person.setName("John")
# person.getName()
# print(person.getName()) 

from abc import ABC, abstractmethod

class shape(ABC):
    @abstractmethod
    def area(self):
        pass
class circle(shape):
    def __init__(self,r):
        self.radius=radius
    def area(self):
        return 3.14*self.radius*self.radius
circle = circle(5)
print (circle area: { circle.area() } )  # Output: 78.5