import matplotlib.pyplot as plt
import numpy as np

n = np.array([1, 2, 3, 4, 5])

# create a 1x4 grid of subplots; keep figure size reasonable
fig, axs = plt.subplots(1, 4, figsize=(16, 5))

# Example: populate the first subplot with a scatter plot
axs[0].set_title('scatter plot')
axs[0].scatter(n, n + 0.25, color='red')

# Example: populate the second subplot with a step plot
axs[1].set_title('step plot')
axs[1].step(n, n ** 2, color='blue')

# Example: populate the third subplot with a bar plot
axs[2].set_title('bar plot')
axs[2].bar(n, n ** 2, color='green', align='center', alpha=0.7  )

# Example: populate the fourth subplot with a fill between plot
axs[3].set_title('fill between')
axs[3].fill_between(n, n, n**2, color='orange', alpha=0.5)

plt.tight_layout() #adjust subplots to fit into figure area.
plt.show() #view the plots