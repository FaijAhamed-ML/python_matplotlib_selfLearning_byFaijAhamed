import matplotlib.pyplot as plt
import pandas as pd

cyclones = pd.read_csv('ChennaiCyclones.csv')
print(cyclones)

# basic line plot
plot1 =plt.plot(cyclones['year'], cyclones['fatalities'], color='red', marker='o', linestyle='dashed', linewidth=2, markersize=5)
plt.grid(True) # add grid lines
plt.xlabel('Year') # named x axis
plt.ylabel('Fatalities') # named y axis
plt.title('Cyclone Fatalities in Chennai over Years') # title of the plot
plt.show() # show the plot