# -*- coding: utf-8 -*-
r"""核对语料中四项链的原始定义（M_Q_definition_v1.md L204-209）：
   4H = 8R(1-√(1-χ²)), 4JS = 8R[χ artanh χ + ½ln(1-χ²)], ½d_F² = 4I²R/(R²-I²), χ=I/R
   与论文的逐边参数 (s,v) 对照，并检验链条。
"""
import numpy as np
np.set_printoptions(precision=8, suppress=True)

def corpus_forms(a, b):
    """语料的逐边闭式（R,I,χ 参数化）"""
    R = 0.5*(a+b)
    I = 0.5*(a-b)
    chi = I/R
    H4 = 8*R*(1-np.sqrt(1-chi**2))
    dS = 4*R*chi*np.arctanh(chi)
    JS4 = 8*R*(chi*np.arctanh(chi) + 0.5*np.log(1-chi**2))
    dF2_half = 4*I**2*R/(R**2-I**2)
    return H4, dS, JS4, dF2_half, chi

def paper_forms(a, b):
    """论文的逐边闭式（s,v 参数化）"""
    s = np.sqrt(a*b); v = 0.5*np.log(a/b)
    H4 = 16*s*np.sinh(v/2)**2
    dS = 4*s*v*np.sinh(v)
    JS4 = 4*s*(v*np.sinh(v) - np.cosh(v)*np.log(np.cosh(v)))
    dF2_half = 4*s*np.sinh(v)**2*np.cosh(v)
    return H4, dS, JS4, dF2_half, v

print('='*76)
print('1. 论文式 vs 语料式（同一对 a,b）')
print('='*76)
for (a,b) in [(0.8,0.3),(0.95,0.1),(0.99,0.01),(0.6,0.2)]:
    H4c, dSc, JS4c, dF2c, chi = corpus_forms(a,b)
    H4p, dSp, JS4p, dF2p, v = paper_forms(a,b)
    print(f'a={a}, b={b}  chi={chi:.4f}  v={v:.4f}')
    print(f'  4H    : 论文 {H4p:.6f}   语料 {H4c:.6f}   差 {H4p-H4c:+.2e}')
    print(f'  ΔS    : 论文 {dSp:.6f}   语料 {dSc:.6f}   差 {dSp-dSc:+.2e}')
    print(f'  4JS   : 论文 {JS4p:.6f}   语料 {JS4c:.6f}   比 {JS4p/JS4c:.4f}')
    print(f'  ½d_F² : 论文 {dF2p:.6f}   语料 {dF2c:.6f}   差 {dF2p-dF2c:+.2e}')
    print()

print('='*76)
print('2. 语料闭式下四项链是否成立？（随机 5000 对）')
print('='*76)
rng = np.random.default_rng(1)
bad = 0; worst = 0
for _ in range(5000):
    a, b = rng.random(2)*0.9 + 0.05
    H4, dS, JS4, dF2, chi = corpus_forms(a,b)
    if not (JS4 <= H4+1e-12 and H4 <= dS+1e-12 and dS <= dF2+1e-12):
        bad += 1
        worst = max(worst, dS-dF2)
print(f'  反例 {bad}/5000')
print()

print('='*76)
print('3. 若把第四项换成 Rao 测地距离 4R arcsin²χ（有界），链条是否成立？')
print('='*76)
bad2 = 0
for _ in range(5000):
    a, b = rng.random(2)*0.9 + 0.05
    H4, dS, JS4, dF2h, chi = corpus_forms(a,b)
    dF2_rao = 4*0.5*(a+b)*np.arcsin(chi)**2
    if not (JS4 <= H4+1e-12 and H4 <= dS+1e-12 and dS <= dF2_rao+1e-12):
        bad2 += 1
print(f'  Rao 形式下反例 {bad2}/5000（语料 G2/KLF 已标注"方向相反，需改"）')

print()
print('='*76)
print('4. 语料自己怎么说的（关键引用）')
print('='*76)
print('  G2_整体自洽审计 L55: "四珠链 ΔS≤½d_F² | 精确形式方向相反（差 χ^6/45） | 需改"')
print('  ICD_论文提纲_v1.1 L76: "½d_F² 的闭式与精确 4R arcsin²χ 不符（χ=0.5 差 22%，χ=0.9 差 240%）；四珠链末环方向相反 → R1 表需修 v1.1"')
print('  KLF_KL与FR关联 L101: "精确形式给 arcsin² < χ artanh ⇒ ½d_F² < ΔS，而 R1 的四珠链写 ΔS ≤ ½d_F²——方向相反，需核对"')
print('  ICD_装配稿 L71: "Rao 与 Hessian 是同一度规的两个泛函：d_F^(R)=arcsin χ（测地）、d_F^(H)=χ/√(1-χ²)（弦/局域）"')
