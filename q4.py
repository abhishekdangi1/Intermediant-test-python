class UnderAgeError(Exception): pass
class InvalidAgeError(Exception): pass

class AgeVerification:
    def set_age(self, age):
        try:
            if age < 0:
                raise ValueError("Negative Age")
            elif age < 18:
                raise UnderAgeError("Under Age")
            elif age > 100:
                raise InvalidAgeError("Invalid Age")
            else:
                print("Valid age!")
        except Exception as e:
            print(e)
        finally:
            print("Done")

a = AgeVerification()
a.set_age(20)
a.set_age(15)
a.set_age(-5)
a.set_age(150)
a.set_age(30)
