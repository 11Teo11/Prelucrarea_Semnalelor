import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent


def fereastra_dreptunghiulara(Nw):
    return np.ones(Nw)


def fereastra_hanning(Nw):
    n = np.arange(Nw)
    return 0.5 * (1 - np.cos(2 * np.pi * n / Nw))


## 5)

Nw = 200
fs = 8000

f = 100
A = 1
phi = 0

t = np.arange(Nw) / fs
x = A * np.sin(2 * np.pi * f * t + phi)

w_rect = fereastra_dreptunghiulara(Nw)
w_hann = fereastra_hanning(Nw)

x_rect = x * w_rect
x_hann = x * w_hann


fig, axs = plt.subplots(3, 1, figsize=(10, 7), sharex=True)

axs[0].plot(t, x, color='black')
axs[0].set_title('semnal original')
axs[0].set_ylabel('amplitudine')
axs[0].grid(True, alpha=0.4)

axs[1].plot(t, x_rect, color='C0')
axs[1].set_title('fereastra dreptunghiulara')
axs[1].set_ylabel('amplitudine')
axs[1].grid(True, alpha=0.4)

axs[2].plot(t, x_hann, color='C1')
axs[2].set_title('fereastra Hanning')
axs[2].set_ylabel('amplitudine')
axs[2].set_xlabel('t [s]')
axs[2].grid(True, alpha=0.4)

fig.suptitle(f'sin(f={f} Hz), Nw={Nw}, fs={fs} Hz')
fig.tight_layout()
fig.savefig(BASE / 'fig_5.pdf')
plt.show()