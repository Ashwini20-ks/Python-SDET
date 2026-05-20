#create dict
# using dict method
contact = dict(id=101 , name="xyz")
print(contact)

student ={ "name" : "Rahul" ,"age" : "20" , "mail" : "rahul123@gamil.com" ,"sunject" :"science"}
print(student["name"])
#update
student["age"] = 22
print(student)

#delete
del student["age"]
print(student)

print(student.keys())
print(student.items())
print(student.get("name"))
student.update({"name" :"ashu"})
print(student.pop("name"))

#nested dict
