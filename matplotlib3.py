import matplotlib.pyplot as plt
import pandas as pd

cyclones = pd.read_csv('ChennaiCyclones.csv')
print(cyclones['Damage'])
damage_converted = [800000000.0, 1500000000.0, 500000000.0, 1200000000.0, 3000000000.0, 2500000000.0, 4000000000.0, 1000000000.0, 600000000.0, 700000000.0, 2000000000.0]
cyclones['Damage_converted'] = damage_converted
print(cyclones)
# bar plot

plt.bar(cyclones['Cycline Name'], cyclones['Damage_converted'], color='blue')
plt.xlabel('Cycline Name') # named x axis
plt.ylabel('Damage (in billions)') # named y axis
plt.xticks(rotation=45)# rotate x axis labels for better readability
plt.title('Cyclone Damages in Chennai') # title of the plot

plt.show()