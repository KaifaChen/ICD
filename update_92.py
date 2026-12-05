# -*- coding: utf-8 -*-
r"""更新 §9.2：两层核（符号）与临界性猜想（量级）。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

i = t.find('## 9.2 宇宙学常数')
j = t.find('## 9.3')
if i < 0 or j < i:
    print('未找到 §9.2'); raise SystemExit

new = '''## 9.2 宇宙学常数

### 9.2.1 符号问题

宇宙学常数的符号由核矩给出：$\\Lambda=-c_0/(2c_2)$。符号取决于 $c_0$ 的符号，而 $c_0$ 的符号取决于"用哪个核"。

单通道核 $K_{\\rm eff}$ 给 $c_0=A^2/Q\\ge0$（$Q\\succ0$），因此 $\\Lambda\\le0$（AdS 锁）。全 MSR 静态核 $G$ 的号差为 $(2+,2-)$（不定），$c_0=L^{\\mathsf{T}}G^{-1}L$ 在约 42–46% 的随机源上为负，因此 $\\Lambda>0$（de Sitter）是可能的。

两个层次的差别在于"EH 的 $c_0$ 用哪个核"，语料对此**未定**：单通道投影（S5b）给 AdS，全核（Stage2_C2）给 $\\Lambda$ 可正；两者应是同一对象的不同投影，但投影关系未建立。因此本文不主张宇宙学常数的符号已被确定。

### 9.2.2 量级问题

宇宙学常数的量级与观测相差一百二十二个数量级。语料检验过三条压低路径：兰道尔标度、锚系数与临界性。

前两条路径未给出压低机制。第三条路径是语料提出的一个**猜想**：$\\Lambda$ 很小 $\\Longleftrightarrow$ 景观近临界（gapless）；若临界性在重整化群下是吸引子，则 CC 问题可能从"精调"变为"临界性是否自然"。这一猜想尚未证明，本文将其列为开放问题。

'''
t = t[:i] + new + t[j:]
open(p, 'w', encoding='utf-8').write(t)
print('§9.2 已更新;', n0, '->', len(t))
