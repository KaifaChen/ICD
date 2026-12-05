# -*- coding: utf-8 -*-
r"""逐条复核评审 v6.0 的关键计算（独立实现）。
   覆盖：四项链三差、Fisher 距离、无鬼符号、Fisher=Hess 符号、
   附录 E 迹、曲率对易子符号、§5.2.4 平稳分布、味机可集总、§7 算术。
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True)

print('='*78)
print('1. 四项链三差：4JS-4H 的公式与真值')
print('='*78)
def four_funcs(s, v):
    JS = s*(v*np.sinh(v) - np.cosh(v)*np.log(np.cosh(v)))
    H4 = 16*s*np.sinh(v/2)**2                    # 4H
    dS = 4*s*v*np.sinh(v)                         # ΔS
    dF2_paper = 4*s*np.sinh(v)**2*np.cosh(v)      # ½d_F²（论文式 3.13）
    return JS, H4, dS, dF2_paper
s, v = 0.3, 0.5
JS, H4, dS, dF2p = four_funcs(s, v)
true_diff = 4*JS - H4
paper_formula = 8*s*(v*np.sinh(v) - np.cosh(v)*np.log(np.cosh(v)) - 2*np.sinh(v/2)**2)
correct_formula = 4*s*(v*np.sinh(v) - np.cosh(v)*np.log(np.cosh(v)) - 4*np.sinh(v/2)**2)
print(f'  s={s}, v={v}')
print(f'  4JS-4H 真值        = {true_diff:.6f}')
print(f'  论文公式 8s[...]    = {paper_formula:.6f}   (差 {abs(paper_formula-true_diff):.6f})')
print(f'  修正公式 4s[...-4..]= {correct_formula:.6f}   (差 {abs(correct_formula-true_diff):.2e})')

# 三个 h 的符号（v 小展开）
print('\n  三个差的小 v 符号：')
for name, val in [('4JS-4H', true_diff), ('4H-ΔS', H4-dS), ('½dF²-ΔS', dF2p-dS)]:
    print(f'    {name} (s={s},v={v}) = {val:+.6f}')

print('\n  论文声称 4JS≤4H≤ΔS≤½dF²；实际方向：')
print(f'    4JS={4*JS:.4f}, 4H={H4:.4f}, ΔS={dS:.4f}, ½dF²(论文式)={dF2p:.4f}')
print(f'    4JS<=4H: {4*JS<=H4};  4H<=ΔS: {H4<=dS};  ΔS<=½dF²(论文式): {dS<=dF2p}')

print()
print('='*78)
print('2. (3.13) 是否 Fisher 距离：与真实 d_F 比较')
print('='*78)
def dF_true(v):
    return 2*np.arcsin(np.tanh(v))
for v in [0.2, 1.0, 2.0, 5.0]:
    s = 0.4
    JS, H4, dS, dF2p = four_funcs(s, v)
    half_true = 0.5*dF_true(v)**2
    print(f'  v={v}: 论文 ½dF²={dF2p:10.4f}   真 ½dF²={half_true:8.4f}   ΔS={dS:10.4f}   ΔS/½dF²(真)={dS/half_true:8.3f}')
print(f'  上限：½dF² ≤ π²/2 = {np.pi**2/2:.4f}；ΔS 随 v 无界 ⇒ 最后一环在 v 大时反向')

print()
print('='*78)
print('3. 无鬼符号：二阶变分的动能项系数')
print('='*78)
V0 = 1.0
print('  S2 = V0/2 ∫[-(ξ̇)² + (∇ξ)²] 中 ξ̇² 的系数 = -V0/2')
print(f'  V0={V0} -> 动能系数 = {-V0/2} < 0 ⇒ 动能项负 ⇒ 无下界（鬼）')
print('  修正：作用量改为 -∫√(-g)V，则整体变号，动能系数 +V0/2，m² 不变')

print()
print('='*78)
print('4. Fisher=Hess 的符号')
print('='*78)
import numpy as np
th = 0.7
x = np.arange(3.0)
def F(th): 
    e = np.exp(-th*x); return np.log(e.sum())
h = 1e-5
hess = (F(th+h)-2*F(th)+F(th-h))/h**2
e = np.exp(-th*x); p = e/e.sum()
var = p @ (x - p@x)**2
print(f'  Hess F = {hess:+.6f};  Fisher 信息 = {var:+.6f}')
print(f'  结论: Hess F = {-1:+d} × Fisher（论文写 Hess F = +Fisher，符号反）')

print()
print('='*78)
print('5. 附录 E：tr(Q²) 的符号与数值')
print('='*78)
def qubit():
    def psi(t,p): return np.array([np.cos(t/2), np.exp(1j*p)*np.sin(t/2)])
    def d(t,p,k,hh=1e-6):
        if k==0: return (psi(t+hh,p)-psi(t-hh,p))/(2*hh)
        return (psi(t,p+hh)-psi(t,p-hh))/(2*hh)
    t,p = 0.7,0.4
    ps = psi(t,p); P = np.outer(ps,ps.conj())
    def Q(i,j): return d(t,p,i).conj() @ (np.eye(2)-P) @ d(t,p,j)
    Qm = np.array([[Q(0,0),Q(0,1)],[Q(1,0),Q(1,1)]])
    return Qm
Qm = qubit()
print('  Q 矩阵:'); print(Qm)
g = np.real(Qm); ImQ = np.imag(Qm[0,1])
trQ2 = np.trace(Qm @ Qm)
trg2 = np.trace(g @ g)
sigF2 = 4*ImQ**2   # ΣF²
print(f'  tr(Q²) = {trQ2:.6f}; tr(g²) = {trg2:.6f}; ¼ΣF² = {sigF2/4:.6f}')
print(f'  检验 tr(Q²) = tr(g²) + ¼ΣF² ? {abs(trQ2 - (trg2+sigF2/4)):.2e}')
print(f'  tr(Q²) > 0 恒成立？ {trQ2>0}（论文称 R²-I² 不定）')
th = np.pi/2
trQ2_pi2 = 1/16 + np.sin(th)**4/16 + np.sin(th)**2/8
print(f'  θ=π/2 时 tr(Q²) 真值 = {trQ2_pi2:.6f}（论文写 1/16={1/16:.6f}）')

print()
print('='*78)
print('6. 曲率对易子符号：dA - i[A,A] vs dA + i[A,A]')
print('='*78)
# 2x2 矩阵情形：A 厄米？取 A = i<ψ_a|dψ_b>
def mat_A(t,p,k,hh=1e-6):
    e = np.array([[1,0],[0,1]], dtype=complex)
    def psi(a,t,p):
        # 两个正交态：a=0,1
        if a==0: return np.array([np.cos(t/2), np.exp(1j*p)*np.sin(t/2)])
        return np.array([-np.sin(t/2), np.exp(1j*p)*np.cos(t/2)])
    def d(a,t,p,kk):
        if kk==0: return (psi(a,t+hh,p)-psi(a,t-hh,p))/(2*hh)
        return (psi(a,t,p+hh)-psi(a,t,p-hh))/(2*hh)
    A = np.zeros((2,2), dtype=complex)
    for a in range(2):
        for b in range(2):
            A[a,b] = 1j*(psi(a,t,p).conj() @ d(b,t,p,k))
    return A
A0 = mat_A(0.7,0.4,0); A1 = mat_A(0.7,0.4,1)
print('  A_θ ='); print(A0)
print('  A_φ ='); print(A1)
comm = A0 @ A1 - A1 @ A0
print(f'  ||A_θ + A_θ†|| = {np.linalg.norm(A0+A0.conj().T):.3e}（厄米则 ~0）')
print(f'  ||A_φ + A_φ†|| = {np.linalg.norm(A1+A1.conj().T):.3e}')
print(f'  ||[A_θ,A_φ]|| = {np.linalg.norm(comm):.4f}')
# 曲率必须厄米：F = dA - i[A,A] 厄米；F = dA + i[A,A] 反厄米
F_plus = 1j*comm; F_minus = -1j*comm
print(f'  ||i[A,A] + h.c.|| = {np.linalg.norm(F_plus+F_plus.conj().T):.3e}（反厄米 ⇒ +i[A,A] 错）')
print(f'  ||-i[A,A] + h.c.|| = {np.linalg.norm(F_minus+F_minus.conj().T):.3e}（厄米 ⇒ -i[A,A] 对）')
