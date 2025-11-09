import matplotlib.pyplot as plt

#data to plot
languages = ['Python','java','php', 'JavaScript', 'C#', 'C++']
popularity = [22.2, 17.6, 8.8, 8, 7.7, 6.7]
colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0','#ffb3e6']

#explode 1st slice
explode = (0.1, 0, 0, 0, 0, 0)
plt.pie(popularity, explode=explode, labels=languages, colors=colors,
autopct='%1.1f%%', shadow=True, startangle=140) # startangle rotates the start of the pie chart

#show plot
plt.axis('equal')# Equal aspect ratio ensures that pie is drawn as a circle.
plt.show()
