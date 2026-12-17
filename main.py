import csv
import matplotlib.pyplot as plt

communes_2008=[]
with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2008.append(row)
#print(communes_2008)

repartition_2008=[]
for i in range(len(communes_2008)):
    if communes_2008[i][2] == '89':
        repartition_2008.append(communes_2008[i])
print(repartition_2008)



communes_2016=[]
with open('donnees_2016.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2016.append(row)

repartition_2016=[]
for i in range(len(communes_2016)):
    if communes_2016[i][2] == '89':
        repartition_2016.append(communes_2016[i])
print(repartition_2016)


communes_2021 = []

with open('donnees_2021.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        communes_2021.append(row)

repartition_2021 = []

for ville_2021 in communes_2021:
    if ville_2021[1] == '89':
        repartition_2021.append(ville_2021)

repartition_2021.sort(key=lambda x: int(x[5]))

print(repartition_2021)
print("separation ############################################")

communes_2023 = []

with open('donnees_2023.csv', newline='') as csvfile:
    reader = csv.reader(csvfile, delimiter=';')
    for row in reader:
        communes_2023.append(row)

repartition_2023 = []

for ville_2023 in communes_2023:
    if ville_2023[2] == '89':
        repartition_2023.append(ville_2023)

repartition_2023.sort(key=lambda x: int(x[10]))

print(repartition_2023)