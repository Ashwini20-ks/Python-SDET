import json

with open("user.json" ,"r") as file:
    data =json.load(file)

for user in data:
    if user["version"]>5.1:
        print("Name:" ,user["name"])
        print("Id:" ,user["id"])
        print("language:",user["language"])
        print("version:",user["version"])
