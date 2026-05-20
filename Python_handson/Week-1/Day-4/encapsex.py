class Browserconfig:
    def __init__(self):
        self.__browser ="chrome"
        self.__timeout = 30

    def get_config(self):
        print("browser :" , self.__browser)

    def set_timeout(self ,time):
     if time>0:
       print("timeout update successfully")
       
     else:
        print("invalid timeout value")
config = Browserconfig()
config.get_config()
config.set_timeout(60)
config.get_config()
# print(config.__timeout)

              


