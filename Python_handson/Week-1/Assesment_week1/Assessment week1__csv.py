import csv 

with open("employee.csv" ,"r") as file:
    readers = csv.reader(file)
    for r in readers:
        print("Row:" , r)
