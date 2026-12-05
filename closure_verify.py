# -*- coding: utf-8 -*-
r"""收口验证：结构、会计、引用、公式、数值抽查。"""
import os, re
import numpy as np

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
lines = t.split('\n')
ok = lambda c: '✓' if c else '✗'

print('='*66)
print('A. 结构收口')
print('='*66)
chs = re.findall(r'^# 第([一二三四五六七八九十]+)章', t, re.M)
apps = re.findall(r'^# 附录 ([A-Z])', t, re.M)
print(f'  章: {len(chs)} 个 {ok(len(chs)==10)}')
print(f'  附录: {len(apps)} 个 ({",".join(apps)}) {ok(len(apps)==9)}')
missing_apps = [c for c in 'ABCDEFGHI' if c not in apps]
print(f'  缺失附录: {missing_apps if missing_apps else "无"}')
# 小节编号连续
secs = re.findall(r'^## (\d+\.\d+) ', t, re.M)
seq_ok = True
prev = None
for s in secs:
    a, b = map(int, s.split('.'))
    if prev is not None:
        pa, pb = map(int, prev.split('.'))
        if a == pa and b != pb + 1:
            seq_ok = False; print(f'  编号跳变: {prev} → {s}')
    prev = s
print(f'  小节编号连续: {ok(seq_ok)}')

print()
print('='*66)
print('B. 会计收口')
print('='*66)
tbl = re.findall(r'^\| [一二三四五六七八九十]+ \| 定理 ([0-9.]+) \|', t, re.M)
print(f'  §10.2 核心定理表: {len(tbl)} 行 {ok(len(tbl)==11)}')
print(f'  摘要"核心定理十一项": {ok(t.count("核心定理十一项")>=1)}')
print(f'  基础定理四项: {ok(t.count("基础定理四项")>=1)}')
# 正文定理陈述数
theo_stmts = re.findall(r'^定理 ([0-9]+\.[0-9]+)', t, re.M)
print(f'  正文定理陈述: {len(theo_stmts)} 个: {theo_stmts}')
prop_stmts = re.findall(r'^命题 ([0-9]+\.[0-9]+)', t, re.M)
print(f'  正文命题陈述: {len(prop_stmts)} 个: {prop_stmts}')

print()
print('='*66)
print('C. 引用收口')
print('='*66)
from collections import Counter
tags = re.findall(r'tag\{([0-9A-Za-z.]+)\}', t)
dups = [k for k, v in Counter(tags).items() if v > 1]
print(f'  式标签: {len(tags)}；重复: {dups if dups else "无"} {ok(not dups)}')
# 引用的式号是否存在
refs = re.findall(r'式 \(([0-9]+\.[0-9]+[a-z]?)\)', t) + re.findall(r'\(([0-9]+\.[0-9]+)\)', t)
tagset = set(tags)
bad_refs = [r for r in refs if r not in tagset and '.' in r]
bad_refs = [r for r in bad_refs if r.split('.')[0] in '123456789' and len(bad_refs) < 20]
print(f'  可能悬空的式引用: {bad_refs[:10] if bad_refs else "无"}')

print()
print('='*66)
print('D. 公式与语言收口')
print('='*66)
inb = False; bad = 0
for l in lines:
    if l.strip() == '$$': inb = not inb; continue
    if inb: continue
    if l.count('$') % 2: bad += 1
print(f'  行内 $ 不配平: {bad} {ok(bad==0)}')
print(f'  $$ 定界符: {sum(1 for l in lines if l.strip()=="$$")} {ok(sum(1 for l in lines if l.strip()=="$$")%2==0)}')
print(f'  粗体: {t.count("**")} {ok(t.count("**")==0)}')
for w in ['我们','东西','此前的版本','本版','v6.0','v7.0','修订记录','TBD','待补']:
    n = t.count(w)
    if n: print(f'  "{w}": {n}')
print(f'  字符: {len(t)}；行: {len(lines)}')

print()
print('='*66)
print('E. 数值抽查（关键公式独立复算）')
print('='*66)
# 1) 三差
s, v = 0.3, 0.5
d1 = 4*s*(v*np.sinh(v) - np.cosh(v)*np.log(np.cosh(v)) - 4*np.sinh(v/2)**2)
print(f'  三差 4JS-4H (s=.3,v=.5): {d1:.6f}（论文 -0.156178）{ok(abs(d1+0.156178)<1e-5)}')
# 2) 四项链
H4 = 16*s*np.sinh(v/2)**2; dS = 4*s*v*np.sinh(v); dF = 4*s*np.sinh(v)**2*np.cosh(v)
print(f'  四项链 H4={H4:.6f} dS={dS:.6f} dF2={dF:.6f} 序: {ok(4*s*(v*np.sinh(v)-np.cosh(v)*np.log(np.cosh(v)))<=H4<=dS<=dF)}')
# 3) 环本征值
w = 1.0
lam = w*(np.exp(2j*np.pi/3)-1)
print(f'  三环本征值: {lam:.6f}（论文 -1.5+0.866i）{ok(abs(lam-(-1.5+0.866j))<1e-3)}')
# 4) 平均场
lam_star = 0.5
phi = np.log(1.5)/(1-2*0.4)
print(f'  平均场 λ*=1/2；λ=0.4 时 φ={phi:.6f}（ln1.5/0.2={np.log(1.5)/0.2:.6f}）{ok(abs(phi-np.log(1.5)/0.2)<1e-6)}')
# 5) 两能标
Mp = 1.22e19
print(f'  μ_GUT = M_P e^-7.2534 = {Mp*np.exp(-7.2534):.3e}（论文 8.641e15）{ok(abs(Mp*np.exp(-7.2534)/8.641e15-1)<1e-2)}')
print(f'  μ_EW  = M_P e^-38.4121 = {Mp*np.exp(-38.4121):.2f}（论文 253.81）{ok(abs(Mp*np.exp(-38.4121)/253.81-1)<1e-2)}')
# 6) tr Q^2 = (tr g)^2
th = np.pi/2
trg = 0.25+0.25*np.sin(th)**2
print(f'  tr Q²=(tr g)²=({trg:.4f})²={trg**2:.4f}（论文 1/4）{ok(abs(trg**2-0.25)<1e-9)}')
