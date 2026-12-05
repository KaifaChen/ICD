# -*- coding: utf-8 -*-
import numpy as np
print('v     g1          g2          g3          g1pp        m(v)')
for v in [0.1, 0.3, 0.5, 1, 2, 3, 5, 8]:
    g1 = 4*np.sinh(v/2)**2 + np.cosh(v)*np.log(np.cosh(v)) - v*np.sinh(v)
    g2 = v*np.sinh(v) - 4*np.sinh(v/2)**2
    g3 = np.sinh(v)**2*np.cosh(v) - v*np.sinh(v)
    m = 1 + np.log(np.cosh(v)) - v*np.tanh(v)
    g1pp = np.cosh(v)*m + np.sinh(v)**2/np.cosh(v)
    print(f'{v:4.1f} {g1:11.4e} {g2:11.4e} {g3:11.4e} {g1pp:11.4e} {m:.6f}')

print('g2 prime check:')
for v in [0.1, 1, 5, 10]:
    print(f'  v={v}: {v*np.cosh(v)-np.sinh(v):.6e}')
print('g3 prime check:')
for v in [0.1, 0.5, 1, 2, 5]:
    print(f'  v={v}: {np.sinh(v)*(1+3*np.sinh(v)**2)-v*np.cosh(v):.6e}')
