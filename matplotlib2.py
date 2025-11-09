import matplotlib.pyplot as plt
import pandas as pd

cyclones = pd.read_csv('ChennaiCyclones.csv')
print(cyclones)

fig = plt.figure(figsize=(10, 6))  # create a figure object

ax1 = fig.add_subplot(2, 2, 1)  # add a subplot to the figure

ax1.plot(cyclones['year'], cyclones['fatalities'], color='red', marker='o', linestyle='dashed', linewidth=2, markersize=5)
ax1.grid(True) 
ax1.set_xlabel('Year') 
ax1.set_ylabel('Death rates') 
ax1.set_title('chennai cyclone fatalities') 

ax2 = fig.add_subplot(2, 2, 2)  # add another subplot to the figure
ax2.plot(cyclones['Cycline Name'], cyclones['fatalities'], color='blue', marker='x', linestyle='solid', linewidth=2, markersize=5)
ax2.grid(True) 
ax2.set_xlabel('Cycline Name') 
ax2.set_ylabel('fatalities') 

ax3 = fig.add_subplot(2, 2, 3)  # add another subplot to the figure
ax3.plot(cyclones['year'], cyclones['Damage'], color='green', marker='s', linestyle='dotted', linewidth=2, markersize=5)
ax3.grid(True)
ax3.set_xlabel('Year')
ax3.set_ylabel('Damage (in billions)')

ax4= fig.add_subplot(2, 2, 4)  # add another subplot to the figure
ax4.plot(cyclones['year'], cyclones['Cycline Name'], color='purple', marker='d', linestyle='dashdot', linewidth=2, markersize=5)
ax4.grid(True)
ax4.set_xlabel('Cycline Name')
ax4.set_ylabel('Damage (in billions)')


plt.show()