import matplotlib.pyplot as plt
import numpy as np


# Create a proper figure and a polar axes
fig = plt.figure(figsize=(6, 6))
ax = fig.add_axes([0.0, 0.0, 0.6, 0.6], polar=True)  # left, bottom, width, height

# Example polar data
theta = np.linspace(0, 2 * np.pi, 100)
r = 1 + 0.5 * np.sin(6 * theta)

ax.plot(theta, r, color='tab:blue')
ax.set_title('Example polar plot', va='bottom')

# Always save an image so you have output even on headless systems
outname = 'matplotlib8.png'
plt.savefig(outname, dpi=150)
print(f'Saved plot to {outname}')

# Try to show interactively (will open a window on desktop systems)
try:
	plt.show()
except Exception as e:
	print('Could not display interactive window:', e)
 