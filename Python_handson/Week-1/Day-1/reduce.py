from functools import reduce
salary =[10000 ,20000 ,450000 ,560000 ,15000]
total = reduce(lambda a,b : a+b ,salary)
print(total)

#list comprihensions
#basic program
number = [1,2,3,4,5]
square = []
for n in number:
    square.append(n*n)
print(square)

numbers = [1,2,3,4,5]
square =[n*n for n in numbers]
real_even =[x for x in number if x %2 == 0]
print("square" ,square)
print("real_even" , real_even)

#nested list comprihenssions
matrix = [ [1,2],
          [3,4] ,
          [5,6],
            [7,8]]
flate = [num for row in matrix for num in row]
print(flate)