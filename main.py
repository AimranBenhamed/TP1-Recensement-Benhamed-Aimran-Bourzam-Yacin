import csv
import matplotlib.pyplot as plt
'''
table_08=[]
with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        table_08.append(row)
#print(table_08)

t_08=[]
for i in range(len(table_08)):
    if table_08[i][2] == '89':
        t_08.append(table_08[i])
print(t_08)
'''


table_16=[]
with open('donnees_2016.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        table_16.append(row)

t_16=[]
for i in range(len(table_16)):
    if table_16[i][2] == '89':
        t_16.append(table_16[i])
print(t_16)
