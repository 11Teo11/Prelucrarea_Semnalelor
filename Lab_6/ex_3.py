import numpy as np

np.random.seed(0)

N = 5

p = np.random.randint(-5, 6, N+1)
q = np.random.randint(-5, 6, N+1)

print('p = ',p)
print('q = ',q)

## a)
r_convolutie = np.trim_zeros(np.convolve(p, q))
r_direct = np.polymul(p, q)

print('r convolutie =', r_convolutie)
print('r direct     =', r_direct)


## b) cu FFT

nfft = len(p) + len(q) - 1

r_fft = np.fft.ifft(np.fft.fft(p, nfft) * np.fft.fft(q, nfft))
r_fft = np.trim_zeros(np.round(r_fft.real).astype(int))

print('r fft        =', r_fft)

## verificare

print('convolutie == direct:', np.array_equal(r_convolutie, r_direct))
print('convolutie == fft:   ', np.array_equal(r_convolutie, r_fft))