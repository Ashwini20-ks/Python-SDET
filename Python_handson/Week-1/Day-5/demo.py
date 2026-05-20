#file demo


with open("credentials.txt" ,"r") as file:
    for line in file:
        username ,password = line.strip().split(",")
        print("executing login test")
        print("username :" , username)
        print("password:" , password)
        print("-------------")
