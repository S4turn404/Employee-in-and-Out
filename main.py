# Write a program to create a class with the named employee and create a constructor and destructor. 
# Then, write a function to create an object for that class and delete the object.
#  Make sure you call the function to get everything implemented!

class Employee:
    def __init__(self, employee):
        self.employee = employee
    def name(self):
        print(f"{self.employee} is present today.")

a = Employee("Codingal")

a.name()

del a

# print(a)