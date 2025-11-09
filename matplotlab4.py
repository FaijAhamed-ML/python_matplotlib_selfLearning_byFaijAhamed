import matplotlib.pyplot as plt
import pandas as pd

cyclones = pd.read_csv('ChennaiCyclones.csv')
print(cyclones['Damage'])
damage_converted = [800000000.0, 1500000000.0, 500000000.0, 1200000000.0, 3000000000.0, 2500000000.0, 4000000000.0, 1000000000.0, 600000000.0, 700000000.0, 2000000000.0]
cyclones['Damage_converted'] = damage_converted
print(cyclones)

# histogram plot
plt.hist(cyclones['year'], bins=5, color='black', edgecolor='white') # histogram with 5 bins
plt.xlabel('Year')
plt.ylabel('Frequency')
plt.title('Histogram of Cyclone Damages in Chennai')

plt.show()