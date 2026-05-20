class Employee:
    def __init__(self ,name ,salary):
        self.name = name
        self.salary = salary
    def high_sal(self ,other_emp):
        if self.salary > other_emp.salary:
            return self
        else:
            return other_emp

class Manager(Employee):
    def __init__(self , name ,salary ,department):  
        super().__init__(name,salary)    #call the parent class constructor to initialize name and salary
        self.department=department

# emp1 = Employee("Alice" , 50000)
mgr1 = Manager("Bob" ,85000 ,"Eng")
# high = emp1.high_sal(mgr1)
print(f"mgr1 sal is {mgr1.salary} , earned by {mgr1.name}")


        
        
        

