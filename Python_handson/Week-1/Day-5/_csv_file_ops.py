#csv read/write
import csv

data = [
    ['id' , 'name' ,'score'],
    ['1' ,'Alive', '85'],
    ['2' ,'Bob' ,'85'],
]
path ='data.csv'
with open(path, 'w' ,newline='' ,encoding='utf-8') as f:
    writer = csv.writer(f)
    for row in data:
        writer.writerow(row)
print('csv wrier to' ,path)

with open(path,'r' ,encoding='utf-8')as f:
    reader=csv.DictReader(f)
    for r in reader:
        print('row:' ,r)

