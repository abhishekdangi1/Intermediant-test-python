#student report system


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
try:
    f = open("report.txt", "w")
    f.write("Rahul-85\nPriya-90\nRohan-78\nSneha-92\nAmit-65")
    f.close()

    f = open("report.txt", "r")
    for i in f:
        name, marks = i.strip().split("-")
        if int(marks) > 80:
            print(name, marks)
    f.close()

except FileNotFoundError:
    print("File not found")

finally:
    print("Completed")


