class Employees:
    def __init__(self,name,salary):
      self.name = name
      self.__salary = salary

    def set_salary(self,new_salary):
        if new_salary >= 5000:
          self.__salary = new_salary
        else:
           print("Salary cannot less than 5000")

    def get_salary(self):
       return self.__salary

   
e1 = Employees("Sankalp",50000)
print(e1.get_salary()) 

e1.set_salary(2000)
print(e1.get_salary())


