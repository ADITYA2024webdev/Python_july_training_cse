#class 
class Person:
    def __init__(self, name):
        self.name = name
    def printName (self):
        print(self.name)
person = Person("John")
person.printName()  # Output: John