class AccountLockedError(Exception): pass

class Login:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, p):
        try:
            if p == self.__password:
                print("Login Successful")
            else:
                self.__attempts -= 1
                print("Wrong Password,", self.__attempts, "attempts left")
                if self.__attempts == 0:
                    raise AccountLockedError("Account Locked")
        except Exception as e:
            print(e)

l = Login()
l.login("123")
l.login("abc")

l.login("python@123")
