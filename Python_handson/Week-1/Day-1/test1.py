#memory management
A = [1, 2]
B=A
#list 1,2 is having two reference
del A
#garbage collection
X=100
del X
#this is the process of garbage collection
P=200
print(id(P))