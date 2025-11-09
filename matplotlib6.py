import matplotlib.pyplot as plt
import pandas as pd

cyclones = pd.read_csv('ChennaiCyclones.csv')
print(cyclones['Damage'])
damage_converted = [800000000.0, 1500000000.0, 500000000.0, 1200000000.0, 3000000000.0, 2500000000.0, 4000000000.0, 1000000000.0, 600000000.0, 700000000.0, 2000000000.0]
cyclones['Damage_converted'] = damage_converted
cyclones['cyclone_birth_month'] = cyclones['formed'].apply(lambda x: x.split()[0])# extract month from 'formed' column

# Calculate death percentage
cyclones['deaths persentage'] = (cyclones['fatalities'] / cyclones['fatalities'].sum()) * 100 # calculate death percentage
print(cyclones)

#pie chart
plt.pie(cyclones['deaths persentage'], labels=cyclones['Cycline Name'], )

plt.show()