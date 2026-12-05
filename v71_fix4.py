# -*- coding: utf-8 -*-
r"""v7.1 复核后补丁：§3 的"四个泛函"与四项链的"四个逐边量"不是同一组对象。
   §3.3 的四个泛函 = 条件熵 H、互信息 I、熵产生 ΔS、锚定 A；
   四项链的四个逐边量 = JS_e、Hellinger_e、ΔS_e、F_H,e。
   关系：A 是 JS 的单调函数；ΔS 共有；H 与 I 不在项链中；F_H 不是 A。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(old, new, label):
    global t
    c = t.count(old)
    if c != 1:
        print(f'[SKIP] {label}: count={c}')
        return
    t = t.replace(old, new)
    print(f'[OK] {label}')

rep('### 3.5.2 四个泛函的逐边表达式', '### 3.5.2 四个逐边量的表达式', '3.5.2 标题')
rep('要证明 (3.6)，先把四个泛函写成逐边表达式。', '要证明 (3.6)，先把四个逐边量写成表达式。', '3.5.2 开头')
rep('四个泛函的逐边表达式到此完成。', '四个逐边量的表达式到此完成。', '3.5.2 结尾')
rep('采用这一参数化的目的是：四个泛函都可以写成 $s$ 与 $v$ 的函数，于是它们之间的关系可以逐边检验。',
    '采用这一参数化的目的是：这些量都可以写成 $s$ 与 $v$ 的函数，于是它们之间的关系可以逐边检验。注意：逐边量与 §3.3 的四个泛函不是同一组对象——逐边的 Hellinger 项不是条件熵，逐边的 Fisher–Hessian 不是锚定；二者的关系是：锚定是 JS 的单调函数（$A=1-\\sqrt{\\mathcal{JS}/\\ln2}$），熵产生 $\\Delta\\mathcal S$ 两组共有，条件熵与互信息不在项链中。',
    '3.4 声明')
rep('四项链给出了四个泛函之间的大小关系', '四项链给出了四个逐边量之间的大小关系', '3.6 开头')
rep('四个泛函按 Jensen-Shannon、条件熵、熵产生、Fisher–Hessian 的顺序排列，逐边满足不等式。',
    '四个逐边量按 Jensen-Shannon、Hellinger、熵产生、Fisher–Hessian 的顺序排列，逐边满足不等式；它们与 §3.3 的四个泛函（条件熵、互信息、熵产生、锚定）不是同一组对象。',
    '3.8 结论')

open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
