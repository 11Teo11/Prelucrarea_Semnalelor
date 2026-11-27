import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent

## a)

np.random.seed(0)

N = 100
x = np.random.rand(N)
nr = 3

rez = [x]
y = x
for _ in range(nr):
    y = np.convolve(y,y)
    rez.append(y)

fig, axs = plt.subplots(4, 1, figsize=(10, 10))

for i in range(len(rez)):
    axs[i].plot(rez[i], color='C0')
    axs[i].set_title(f'convolutie {i}, lungime = {len(rez[i])}')
    axs[i].set_ylabel('amplitudine')
    axs[i].grid(True, alpha=0.4)

axs[-1].set_xlabel('n')
fig.suptitle('Convolutia repetata a unui semnal aleator')

fig.tight_layout()
fig.savefig(BASE / 'fig_2_a.pdf')
plt.show()


## b)
x = np.zeros(N)
x[40:50] = 1

rez = [x]
y = x
for _ in range(nr):
    y = np.convolve(y,y)
    rez.append(y)

fig, axs = plt.subplots(4, 1, figsize=(10, 10))

for i in range(len(rez)):
    axs[i].plot(rez[i], color='C0')
    axs[i].set_title(f'convolutie {i}, lungime = {len(rez[i])}')
    axs[i].set_ylabel('amplitudine')
    axs[i].grid(True, alpha=0.4)

axs[-1].set_xlabel('n')
fig.suptitle('Convolutia repetata a unui bloc rectangular')

fig.tight_layout()
fig.savefig(BASE / 'fig_2_b.pdf')
plt.show()

