users = [
    ["admin" , "admin123"],
    ["qa" ,"qa123"],
    ["automation_user" ,"auto12345"],
    ["ab" ,"123"],
    ["tester01" , "test@123"]
     
]
print("=====BULK USER VALIDATION =====")

for user in users:
    username = user[0]
    password = user[1]

    print("\n checking user:" ,username)

    if len(username) >=6:
        print("VALID USER")
        
    else:
        print("INVALID PASSWORD")

else:
    print("INVALID USERNAME")
