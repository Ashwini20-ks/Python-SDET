c = lambda a,b :a^2+b^2+(2*a*b)

def a(name):
    return (name*name)
print(a(5))

def power(base ,exponent):
    return base ** exponent
result = power(2,3)
print("Result:" ,result)

#functinal programming
#map(fun,itr)
marks = [60,65,70,79]
percentage = list(map(lambda x : x/100 ,marks))
print(percentage)

#filter function
salary = [50000 , 67000 ,78000,45000,90000,55000]
hightes_sal = list(filter(lambda x :x >=70000 , salary))
print(hightes_sal)

