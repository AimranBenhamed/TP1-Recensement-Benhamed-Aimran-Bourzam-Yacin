import csv
import matplotlib.pyplot as plt

communes_2008=[]
with open('donnees_2008.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2008.append(row)


repartition_2008=[]
for i in range(len(communes_2008)):
    if communes_2008[i][2] == '89':
        repartition_2008.append(communes_2008[i])

repartition_2008.sort(key=lambda x: int(x[9]))





communes_2016=[]
with open('donnees_2016.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=',')
    for row in reader:
        communes_2016.append(row)

repartition_2016=[]
for i in range(len(communes_2016)):
    if communes_2016[i][2] == '89':
        repartition_2016.append(communes_2016[i])

repartition_2016.sort(key=lambda x: int(x[9]))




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



villes_top15_2008= repartition_2008[-15:]
villes_2008_fin = [ ville[6] for ville in villes_top15_2008]
population_2008_fin = [ ville[-1] for ville in villes_top15_2008]
population_2008_fin = [ int(x) for x in population_2008_fin ]
fig , axes = plt.subplots(1,2,figsize=(16,8))
axes[0].pie(population_2008_fin, labels = villes_2008_fin , autopct = '%1.1f%%')
axes[0].set_title("Population des 15 villes les plus peuples du 89 en 2008")
plt.tight_layout()
plt.show()


villes_top15_2016= repartition_2016[-15:]
villes_2016_fin = [ ville[6] for ville in villes_top15_2016]
population_2016_fin = [ ville[-1] for ville in villes_top15_2016]
population_2016_fin = [ int(x) for x in population_2016_fin ]
fig , axes = plt.subplots(1,2,figsize=(16,8))
axes[1].pie(population_2016_fin, labels = villes_2016_fin , autopct = '%1.1f%%')
axes[1].set_title("Population des 15 villes les plus peuples du 89 en 2016")
plt.tight_layout()
plt.show()


villes_top15_2021 = repartition_2021[-15:]
villes_2021_fin = [ville[4] for ville in villes_top15_2021]
population_2021_fin = [ville[-1] for ville in villes_top15_2021]
population_2021_fin = [int(x) for x in population_2021_fin]
fig, axes = plt.subplots(1, 2, figsize=(16, 8))
axes[0].pie(population_2021_fin, labels=villes_2021_fin, autopct='%1.1f%%')
axes[0].set_title("Population des 15 villes les plus peuplées du 89 en 2021")
plt.tight_layout()
plt.show()

villes_top15_2023 = repartition_2023[-15:]
villes_2023_fin = [ville[4] for ville in villes_top15_2023]
population_2023_fin = [ville[-1] for ville in villes_top15_2023]
population_2023_fin = [int(x) for x in population_2023_fin]
fig, axes = plt.subplots(1, 2, figsize=(16, 8))
axes[1].pie(population_2023_fin, labels=villes_2023_fin, autopct='%1.1f%%')
axes[1].set_title("Population des 15 villes les plus peuplées du 89 en 2023")
plt.tight_layout()
plt.show()


population_totaux = [sum(population_2008_fin), sum(population_2016_fin), sum(population_2021_fin), sum(population_2023_fin)]
annees = ['2008', '2016', '2021', '2023']
plt.plot(annees, population_totaux, marker='o')
plt.title("Évolution de la population totale des 15 villes les plus peuplées du 89")
plt.xlabel("Années")
plt.ylabel("Population")
plt.show()
