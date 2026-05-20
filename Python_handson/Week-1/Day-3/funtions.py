def add(a,b):
    print(a+b) 

result = add(5,10)
print(result)

#function return multiple value
def student():
    return("ashu" ,21)
name ,age =student()
print(name)
print(age)

#type hint
def add(a:int , b:int) ->int:
    return a+b
x=add(6,7)
print(x)

#nested function 
def outer():
    def inner():
        print("Inner function")

    inner()
outer()

#function with default parameter
def greet(name ="Guest"):
    print("welcome" ,name)
greet()
greet("ankita")

def student(name,age):
    print(name,age)
student(name ="anu" ,age =22)

#*Args
def log_failures(*test_ids):
    for tid in test_ids:
        print(f"Test {tid} failed")
log_failures(101,102,103,104)

#**Kwargs
def run_tests( *tags, **filters):
    print(f" Tags : {tags}")
    print(f"fliters : {filters}")
run_tests(
          "smoke" ,
        "regration" ,
         env ='prod' ,
         priority = 'high'
) 
 #lambda Expression
logs =[
        { 'time' :12.3 ,'msg' :'ek'}
        {'time' :3.1 ,'msg' :'fail'}
          ]
sorted_log = sorted(
                    logs,
                    keys = lambda x : x['time']
                    )

#lambda funtion
add = lambda a ,  b:a+b
print(add(2,4))




    