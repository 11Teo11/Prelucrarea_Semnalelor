import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, cheby1, filtfilt, freqz
from pathlib import Path

BASE = Path(__file__).parent


x_all = np.genfromtxt(BASE / 'Train.csv', delimiter=',', skip_header=1, usecols=2)

fs = 1 / 3600  # 1 esantion pe ora


## a) 3 zile = 72 de ore, incepand de luni

start = 1056

x = x_all[start:start + 72]
t = np.arange(len(x))  # ore

fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(t, x, color='C0')
ax.set_xlabel('timp [ore]')
ax.set_ylabel('numar masini')
ax.set_title('Trafic pe 3 zile')
ax.grid(True, alpha=0.4)

fig.tight_layout()
fig.savefig(BASE / 'fig_6_a.pdf')
plt.show()


## b) medie alunecatoare

w_list = [5, 9, 13, 17]

fig, axs = plt.subplots(2, 2, figsize=(10, 7), sharex=True)

for i in range(len(w_list)):
    w = w_list[i]
    y = np.convolve(x, np.ones(w), 'valid') / w

    axs[i//2][i%2].plot(t, x, color='C0', alpha=0.4, label='brut')
    axs[i//2][i%2].plot(t[w-1:], y, color='C1', label=f'w = {w}')
    axs[i//2][i%2].set_title(f'w = {w}')
    axs[i//2][i%2].set_ylabel('numar masini')
    axs[i//2][i%2].grid(True, alpha=0.4)
    axs[i//2][i%2].legend()

axs[1][0].set_xlabel('timp [ore]')
axs[1][1].set_xlabel('timp [ore]')

fig.suptitle('Filtru medie alunecatoare')
fig.tight_layout()
fig.savefig(BASE / 'fig_6_b.pdf')
plt.show()


## c) frecventa de taiere

# ciclu zilnic: 1/24 cicluri/ora
# pastram ziua si primul harmonic (12 h) -> tai la 1/12 cicluri/ora
f_c = 1 / (12 * 3600)  # Hz
Wn = f_c / (fs / 2)

print('fs =', fs, 'Hz')
print('f Nyquist =', fs / 2, 'Hz')
print('f taiere =', f_c, 'Hz')
print('Wn =', Wn)


## d) proiectarea filtrelor

N = 5
rp = 5

b_butter, a_butter = butter(N, Wn, btype='low')
b_cheby, a_cheby = cheby1(N, rp, Wn, btype='low')

w, H_butter = freqz(b_butter, a_butter, worN=2048)
_, H_cheby = freqz(b_cheby, a_cheby, worN=2048)

fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(w / np.pi, 20 * np.log10(np.abs(H_butter)), label='Butterworth')
ax.plot(w / np.pi, 20 * np.log10(np.abs(H_cheby)), label=f'Chebyshev rp = {rp} dB')
ax.axvline(Wn, color='k', linestyle='--', label=f'Wn = {Wn:.3f}')

ax.set_xlabel('frecventa normalizata (1 = Nyquist)')
ax.set_ylabel('|H| [dB]')
ax.set_title('Raspunsurile in frecventa')
ax.grid(True, alpha=0.4)
ax.legend()

fig.tight_layout()
fig.savefig(BASE / 'fig_6_d.pdf')
plt.show()


## e) filtrarea semnalului

y_butter = filtfilt(b_butter, a_butter, x)
y_cheby = filtfilt(b_cheby, a_cheby, x)

fig, ax = plt.subplots(figsize=(10, 4))

ax.plot(t, x, color='black', alpha=0.4, label='brut')
ax.plot(t, y_butter, color='C0', label='Butterworth')
ax.plot(t, y_cheby, color='C1', label='Chebyshev')

ax.set_xlabel('timp [ore]')
ax.set_ylabel('numar masini')
ax.set_title('Trafic brut vs filtrat')
ax.grid(True, alpha=0.4)
ax.legend()

fig.tight_layout()
fig.savefig(BASE / 'fig_6_e.pdf')
plt.show()

## alegere: butterworth -> are banda de trecere plata, deci nu modifica amplitudinea ciclului zilnic
## chebyshev taie mai abrupt dar poate introduce ondulatii in banda de trecere

## f) ordine diferite pentru Butterworth

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(t, x, color='black', alpha=0.3, label='brut')

for N in [2, 3, 5, 8]:
    b, a = butter(N, Wn, btype='low')
    y = filtfilt(b, a, x)
    ax.plot(t, y, label=f'ordin {N}')

ax.set_xlabel('timp [ore]')
ax.set_ylabel('numar masini')
ax.set_title('Butterworth cu ordine diferite')
ax.grid(True, alpha=0.4)
ax.legend()

fig.tight_layout()
fig.savefig(BASE / 'fig_6_f_butter.pdf')
plt.show()


## f) valori diferite pentru rp la Chebyshev

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(t, x, color='black', alpha=0.3, label='brut')

for rp in [0.5, 1, 3, 5, 10]:
    b, a = cheby1(5, rp, Wn, btype='low')
    y = filtfilt(b, a, x)
    ax.plot(t, y, label=f'rp = {rp} dB')

ax.set_xlabel('timp [ore]')
ax.set_ylabel('numar masini')
ax.set_title('Chebyshev cu rp diferit')
ax.grid(True, alpha=0.4)
ax.legend()

fig.tight_layout()
fig.savefig(BASE / 'fig_6_f_cheby.pdf')
plt.show()

## valori:
## butterworth: ordin 4-5, Wn = 1/6
## chebyshev: ordin 4-5, rp intre 1 si 3 dB

## ordin prea mic -> netezeste prea putin 
## ordin prea mare -> tranzitie mai abrupta, dar pot aparea oscialtii si artefacte la margini
## rp mare -> ondulatii mai mari in banda de trecere
## rp mic -> banda mai plata, dar tranzitie mai lenta