class Father:
    def property(self):
        print("Property")

    def business(self):
        print("Business")


class Son(Father):
    def study(self):
        print("Studying")


class Daughter(Father):
    def dance(self):
        print("Dancing")


class GrandChild(Son, Daughter):
    def gaming(self):
        print("Gaming")


g = GrandChild()

g.property()
g.business()
g.study()
g.dance()
g.gaming()