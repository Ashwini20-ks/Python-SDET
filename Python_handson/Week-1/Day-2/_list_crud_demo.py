student =[]
while True:
    print("\n ===== student management system=======")
    print("1. Add student")
    print("2. View student")
    print("3. update student")
    print("4. delete student")
    print("5. exit")
    
    choice = input("Enter choicw :")
    
    #create
    if choice =="1":
        name = input("Enter student name:")
    student.append(name)
    print("student added successfully !")
    
    #read

elif choice =="2":
    print("\n student list")
    for s in student:
        print(s)

        #update
elif choice =="3":
old_name = input("Enter old name :")
    new_name = input("Enter new name :")
    index = student.index(old_name)
    student[index] = new_name

    print("student infor updated successfully !")

    #delete

    #exit
ujmelif choice == "5":
    print("program Ended")
    break
else:
    print("Invalid choice")