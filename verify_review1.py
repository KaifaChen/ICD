# -*- coding: utf-8 -*-
r"""核对第一批：§8.2 与"给出"矛盾；附录 A 旧式；EW 二义；定理 4.1。"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

print('='*72)
print('A. §8.2 与"给出"表述')
print('='*72)
i = t.find('## 8.2')
j = t.find('## 8.3')
print(t[i:j][:1200] if i > 0 else '无 §8.2')
print()
print('--- 全文"给出"相关断言 ---')
for pat in ['由恰当部给出', '由调和部给出', '给出爱因斯坦', '给出杨-米尔斯', '不声称', '不是本文的推导', '没有推导链条']:
    for m in re.finditer(re.escape(pat), t):
        ln = t[:m.start()].count(chr(10)) + 1
        seg = t[max(0, m.start()-50):m.start()+90].replace('\n', ' ')
        print(f'  L{ln} [{pat}]: {seg}')

print()
print('='*72)
print('B. 附录 A：三差公式与 h_1')
print('='*72)
for pat in ['(3.14)', '3.14a', '3.14b', 'h_1', 'h_1\'\'', '4\\mathcal{JS}-4\\mathcal{H}', '8s']:
    ms = list(re.finditer(re.escape(pat) if pat != '(3.14)' else r'\\tag\{3\.14', t))
    print(f'--- {pat}: {len(ms)} 处')
    for m in ms[:4]:
        ln = t[:m.start()].count(chr(10)) + 1
        print(f'  L{ln}:', repr(t[max(0, m.start()-80):m.start()+120]))

print()
print('='*72)
print('C. EW 能标：179.37 vs 253.81')
print('='*72)
for pat in ['179.37', '253.81', '38.759', '38.412']:
    ms = list(re.finditer(re.escape(pat), t))
    print(f'--- {pat}: {len(ms)} 处')
    for m in ms[:4]:
        ln = t[:m.start()].count(chr(10)) + 1
        print(f'  L{ln}:', repr(t[max(0, m.start()-90):m.start()+100]))

print()
print('='*72)
print('D. 定理 4.1')
print('='*72)
i = t.find('定理 4.1')
print(t[i:i+900] if i > 0 else '未找到')
