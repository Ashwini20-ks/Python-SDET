class login_automation:
    def __init__(self):
        self.__username = "admin" #private member variable
        self.__password = "admin123"

    def login(self):
        print("logging into application")
        print("username :" ,self.__username)
        print("password :" ,self.__password)

    def change_password(self ,new_password):
        if len(new_password)>=8:
            self._password = new_password
            print("password updated successfully")
        else:
            print("week password")

test = login_automation()
test.login()
test.change_password("securepass")

