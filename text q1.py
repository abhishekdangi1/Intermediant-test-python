class Employee:
    def __init__(self):
        self.__salary = 50000
    
    def increment(self):
        self.__salary = self.__salary + 10000

    def deduct(self):
        self.__salary = self.__salary - 5000


    def get_salary(self):
        print("Salary =", self.__salary)


e1 = Employee()
e2 = Employee()

print("Employee 1:")

e1.get_salary()
e1.increment()
e1.get_salary()
e1.deduct()
e1.get_salary()
print("\nEmployee 2:")
e2.get_salary()
e2.increment()
e2.get_salary()
e2.deduct()
e2.get_salary()
