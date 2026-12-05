# -*- coding: utf-8 -*-
import numpy as np
from math import pi, comb
ai = np.array([59.0, 29.58, 8.47], float)
bb = np.array([41.0/10.0, -19.0/6.0, -7.0], float)
MZ = 91.1876
slope = (bb[1]-bb[2])/(2*pi)
t = (ai[1]-ai[2])/slope
print('slope', slope, 't', t)
Lam = MZ*np.exp(t)
print('Lambda = %.4e GeV  (paper 9.7e16)' % Lam)
aiL = ai - (bb/(2*pi))*t
print('1/alpha_i(Lambda) =', np.round(aiL,3))
aG = 0.5*(aiL[1]+aiL[2])
print('common boundary = %.3f' % aG)
pred = aG + (bb/(2*pi))*t
print('predicted 1/alpha_i(MZ) =', np.round(pred,2), ' observed', ai)
print('paper says U(1) prediction 100.9')
t12 = (ai[0]-ai[1])/((bb[0]-bb[1])/(2*pi))
print('alpha1=alpha2 at ln=%.3f Lambda=%.3e' % (t12, MZ*np.exp(t12)),
      np.round(ai-(bb/(2*pi))*t12,3))
# 2-loop quick check of 1/alpha1 at 1e17 (SM, approximate)
# 1/alpha1(MZ)=59.0, b1=41/10, t=ln(1e17/91.19)=34.6
print('1/alpha1 at 1e17 (1-loop) =', 59.0-(41/10)/(2*pi)*np.log(1e17/MZ))
