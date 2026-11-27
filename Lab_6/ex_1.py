import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent


def esantioneaza(B, Fs):
    Ts = 1 / Fs

    # n = 0 este inclus mereu -> t = 0 este esantionat
    nmax = int(np.ceil(3 / Ts))
    n = np.arange(-nmax, nmax + 1)

    tn = n * Ts
    tn = tn[(tn >= -3) & (tn <= 3)]

    xn = np.sinc(B * tn) ** 2

    return Ts, tn, xn


def reconstruieste(t, tn, xn, Ts):
    xr = np.zeros_like(t)

    for i in range(len(tn)):
        xr += xn[i] * np.sinc((t - tn[i]) / Ts)

    return xr


## 1)
# x(t) = sinc^2(Bt), B = 1, t in [-3, 3]

B = 1
Fs_list = [1, 1.5, 2, 4]

t = np.linspace(-3, 3, 2001)
x = np.sinc(B * t) ** 2

fig, axs = plt.subplots(2, 2, figsize=(10, 11), sharex=True)
fig.suptitle(f'x(t) = sinc^2(Bt), B = {B}')

for i in range(len(Fs_list)):
    Ts, tn, xn = esantioneaza(B, Fs_list[i])
    xr = reconstruieste(t, tn, xn, Ts)

    axs[i//2][i%2].plot(t, x, color='black', label='x(t)')
    axs[i//2][i%2].vlines(tn, 0, xn, color='C1', lw=1)
    axs[i//2][i%2].plot(tn, xn, 'o', color='C1', label='x[n]')
    axs[i//2][i%2].plot(t, xr, 'C2--', lw=1.5, label='x reconstruit')

    axs[i//2][i%2].set_title(f'Fs = {Fs_list[i]} Hz, Ts = {Ts:.3f} s')
    axs[i//2][i%2].set_ylabel('amplitudine')
    axs[i//2][i%2].grid(True, alpha=0.4)
    axs[i//2][i%2].legend(loc='upper right')

axs[1][-1].set_xlabel('t [s]')

fig.tight_layout()
fig.savefig(BASE / 'fig_1.pdf')
plt.show()


## 2)

B_list = [0.5, 1, 2, 4]
Fs = 2

t = np.linspace(-3, 3, 2001)

fig, axs = plt.subplots(2, 2, figsize=(10, 11), sharex=True)
fig.suptitle(f'x(t) = sinc^2(Bt), Fs = {Fs} Hz')

for i in range(len(B_list)):
    x = np.sinc(B_list[i] * t) ** 2

    Ts, tn, xn = esantioneaza(B_list[i], Fs)
    xr = reconstruieste(t, tn, xn, Ts)

    axs[i//2][i%2].plot(t, x, color='black', label='x(t)')
    axs[i//2][i%2].vlines(tn, 0, xn, color='C1', lw=1)
    axs[i//2][i%2].plot(tn, xn, 'o', color='C1', label='x[n]')
    axs[i//2][i%2].plot(t, xr, 'C2--', lw=1.5, label='x reconstruit')

    axs[i//2][i%2].set_title(f'B = {B_list[i]}')
    axs[i//2][i%2].set_ylabel('amplitudine')
    axs[i//2][i%2].grid(True, alpha=0.4)
    axs[i//2][i%2].legend(loc='upper right')

axs[1][-1].set_xlabel('t [s]')

fig.tight_layout()
fig.savefig(BASE / 'fig_1_b.pdf')
plt.show()
