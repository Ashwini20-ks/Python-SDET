while True:
    try:
        username = input("Enter username:").strip().lower()
        password = input("Enter password:").strip()
        #validation using assert
        assert username == "admin"
        assert password == "Admin@123"
        print("Login Successful")
        break
    
    except AssertionError :
        print("Invalid username or password")
    