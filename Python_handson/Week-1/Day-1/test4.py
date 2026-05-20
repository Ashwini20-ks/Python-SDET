
name = input("Enter student name:")
marks = int(input("enter marks:"))

#output
print("student name:",name)
print("student name:",marks)

#write into file
file =open("student.txt","w")
file.write("name:" +name)
file.write("\n")
file.write("marks:" +str(marks))
file.close()

#read from file
file = open("student.txt", "r")
data = file.read()

print("\n file data:")
print(data)
file.close()