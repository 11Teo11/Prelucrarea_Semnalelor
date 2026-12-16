import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent
np.random.seed(0)

## a)
N = 1000
x = np.arange(N)

def trend(x):
    return 2*1e-4*x**2 + 0.05*x + 10
f1 = 0.005
f2 = 0.05
def sezon(x):
    return 30 * np.sin(2* np.pi * f1 * x) + 12 * np.sin(2* np.pi * f2 * x + 1)

def zgomot(sigma):
    return np.random.normal(0,sigma,N)

sigma = 5
y = trend(x) + sezon(x) + zgomot(sigma)

fig, axs = plt.subplots(4, 1, figsize=(10, 10), sharex=True)
fig.suptitle('Seria de timp si componentele ei')

axs[0].plot(x, y, color='black')
axs[0].set_title('seria de timp y[n] = trend + sezon + zgomot')
axs[0].set_ylabel('y[n]')

axs[1].plot(x, trend(x), color='C1')
axs[1].set_title('trend (gradul 2)')
axs[1].set_ylabel('trend')

axs[2].plot(x, sezon(x), color='C2')
axs[2].set_title(f'sezon (f1 = {f1}, f2 = {f2} cicluri/esantion)')
axs[2].set_ylabel('sezon')

axs[3].plot(x, y - trend(x) - sezon(x), color='C3')
axs[3].set_title(f'zgomot alb gaussian (sigma = {sigma})')
axs[3].set_ylabel('zgomot')

for ax in axs:
    ax.grid(True, alpha=0.4)

axs[-1].set_xlabel('n')
fig.tight_layout()
fig.savefig(BASE / 'fig_1_a.pdf')
plt.show()

## b)
def autocorelatie(v):
    r = np.correlate(v, v, mode = 'full')[len(v)-1:]
    r /= len(v)
    r = r / r[0] ## normalizare
    return r 

def autocorelatie_manual(v):
    r = np.array([np.dot(v[:len(v) - k], v[k:]) for k in range(len(v))])
    r /= r[0]
    return r

r = autocorelatie(y)
r_manual = autocorelatie_manual(y)

print(np.allclose(r, r_manual))

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(np.arange(N), r, color='C0')
ax.set_title('Vectorul de autocorelatie al seriei y[n]')
ax.set_xlabel('lag k')
ax.set_ylabel('r[k]')
ax.grid(True, alpha=0.4)
fig.tight_layout()
fig.savefig(BASE / 'fig_1_b.pdf')
plt.show()

## c) 
p = 30
Y = [y[i-p:i] for i in range(p,len(y))]


x_star = np.linalg.lstsq(Y,y[p:], rcond=None)[0]
y_pred = Y @ x_star

print(x_star)
print("real:     ", y[-5:])
print("predictie:", y_pred[-5:])
print("MSE: ", np.mean((y[p:] - y_pred)**2))

fig, axs = plt.subplots(2, 1, figsize=(10, 7))

## toata seria
axs[0].plot(x, y, color="#00aaaa", linewidth=1.5, label='serie reală')
axs[0].plot(x[p:], y_pred, color="#f53c00", linewidth=1.5, alpha=0.6, label=f'predictie AR({p})')
axs[0].set_title(f'Model AR(p = {p}) vs intreaga serie')

## zoom pe ultimele 100 de puncte
z = 100
axs[1].plot(x[-z:], y[-z:], color='#00aaaa', linewidth=1.8, label='serie reală')
axs[1].plot(x[-z:], y_pred[-z:], color='#f53c00', linewidth=1.8, alpha=0.6, label=f'predictie AR({p})')
axs[1].set_title(f'Zoom pe ultimele {z} de esantioane')

for ax in axs:
    ax.set_xlabel('n')
    ax.grid(True, alpha=0.4)
    ax.legend()

fig.tight_layout()
fig.savefig(BASE / 'fig_1_c.pdf')
plt.show()

## d)

def mse_un_pas(y, p, m, start):
    predictii = []
    for i in range(start,len(y)):
        y_m = y[i-m:i]
        Y_m = [y_m[j-p:j] for j in range(p,len(y_m))]
        x_m_star = np.linalg.lstsq(Y_m, y_m[p:], rcond=None)[0]
        y_m_pred = x_m_star @ y_m[-p:]
        predictii.append(y_m_pred)
    return np.mean((y[start:] - predictii)**2)

rez = {}
for p in range(1,120):
    for m in [50,120,200, 350, 500, 750]:
        if m >= 2*p:
            rez[(p,m)] = mse_un_pas(y,p,m,750)

p_optim, m_optim = min(rez, key = rez.get)
y_m = y[-m_optim:]
Y_m = np.array([y_m[j-p_optim:j] for j in range(p_optim, len(y_m))])

print(f'p optim = {p_optim}, m optim = {m_optim}, MSE = {rez[(p_optim, m_optim)]:.3f}')
# rezultate: p optim = 63, m optim = 750, MSE = 27.314

p_vals = [p for (p, m) in rez if m == m_optim]
mse_vals = [rez[(p, m_optim)] for p in p_vals]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(p_vals, mse_vals, color='C0')
ax.axvline(p_optim, color='C1', ls='--', label=f'p optim = {p_optim}')
ax.set_xlabel('p')
ax.set_ylabel(f'MSE (m = {m_optim})')
ax.grid(True, alpha=0.4)
ax.legend()
fig.tight_layout()
fig.savefig(BASE / 'fig_1_d.pdf')
plt.show()