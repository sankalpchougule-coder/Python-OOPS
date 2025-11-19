#Example 1: Basic Encapsulation with Private Variable

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.__marks = marks #Private varialbe

    def get_marks(self):
        return self.__marks 
