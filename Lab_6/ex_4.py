import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent

N = 20
n = np.arange(N)

# functie -> puls Gaussian esantionat
x = np.exp(-0.1 * (n - 10) ** 2)

d = 7
y = np.roll(x, d)

X = np.fft.fft(x)
Y = np.fft.fft(y)

## convolutie circulara / autocorelatie
corr = np.fft.ifft(X * Y).real
d1 = np.argmax(corr)

## deconvolutie
delta = np.fft.ifft(Y / X)
d2 = np.argmax(np.abs(delta))

print('d real       =', d)
print('d din corr   =', d1)
print('d din delta  =', d2)


fig, axs = plt.subplots(3, 1, figsize=(10, 8))

axs[0].stem(n, x, basefmt=' ', label='x[n]')
axs[0].stem(n, y, basefmt=' ', linefmt='C1-', markerfmt='C1o', label='y[n]')
axs[0].set_title('x[n] si y[n]')
axs[0].legend()
axs[0].grid(True, alpha=0.4)

axs[1].stem(n, corr, basefmt=' ')
axs[1].axvline(d1, color='r', linestyle='--')
axs[1].set_title('IFFT(FFT(x) * FFT(y))')
axs[1].grid(True, alpha=0.4)

axs[2].stem(n, np.abs(delta), basefmt=' ')
axs[2].axvline(d2, color='r', linestyle='--')
axs[2].set_title('IFFT(FFT(y) / FFT(x))')
axs[2].set_xlabel('n')
axs[2].grid(True, alpha=0.4)

fig.tight_layout()
fig.savefig(BASE / 'fig_4.pdf')
plt.show()