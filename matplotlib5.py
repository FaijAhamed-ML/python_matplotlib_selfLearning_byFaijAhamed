import matplotlib.pyplot as plt
import pandas as pd
cyclones = pd.read_csv('ChennaiCyclones.csv')
print(cyclones['Damage'])
damage_converted = [800000000.0, 1500000000.0, 500000000.0, 1200000000.0, 3000000000.0, 2500000000.0, 4000000000.0, 1000000000.0, 600000000.0, 700000000.0, 2000000000.0]
cyclones['Damage_converted'] = damage_converted
print(cyclones)
cyclones['cyclone_birth_month'] = cyclones['formed'].apply(lambda x: x.split()[0])# extract month from 'formed' column
print(cyclones)

#Scatter plot
plt.scatter(cyclones['Cycline Name'], cyclones['formed'], color='orange', marker='o')# scatter plot
plt.xticks(rotation=45)
# plt.set_ylim(0, 12)# set y-axis limits
plt.show()