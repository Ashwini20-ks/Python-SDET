#create
student ={"a", "b" ,"c" ,"d"}
print(student)

#read
for s in student:
    print(s)

#add
student.add("X")
print(student)

#update
student.update(["m" ,"n" ,"p"])

#delete
student.remove("m")

student.pop()

#set operation
A= {'1' ,'2' ,'3'}
B ={'3' ,'4' ,'5'}
print(A | B) #combined all unique values
print(A&B)

#difference
print(A-B)
print(A^B)

S = {*A ,*B}
print(s)
