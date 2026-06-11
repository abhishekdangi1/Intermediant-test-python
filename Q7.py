"""#. Create an Employee File System: (3 Marks) • Create 'employees.txt' with 3 employees • Read the file and print • Append 2 more employees • Read updated file • Delete the file and verify using os.path.exists() Section 4 — JSON and API 


class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary





    open("employees.txt", "w").close()

    with open("employees.txt", "w") as f:

        f.write("JV, Manager, 60000\n")
        f.write("Sarah Wilson, Developer, 50000\n")
        f.write("Emily Davis, Designer, 45000\n")
    with open("employees.txt", "r") as f:

E1 = Employee("JV", "Analyst", 55000)
E2 = Employee("Sarah Wilson", "Tester", 48000)
E3 = Employee("Emily Davis", "Designer", 45000)
print("Initial Employees:")
print(f.read())


except FileNotFoundError:
    print("File not found")

finally:
    print("Completed")
"""


import os

f = open("employees.txt", "w")
f.write("Rahul\nPriya\nRohan")
f.close()

f = open("employees.txt", "r")
print(f.read())
f.close()

f = open("employees.txt", "a")
f.write("\nSneha\nAmit")
f.close()

f = open("employees.txt", "r")
print(f.read())
f.close()

os.remove("employees.txt")

if not os.path.exists("employees.txt"):
    print("File Deleted")