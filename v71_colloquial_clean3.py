# -*- coding: utf-8 -*-
r"""最后 3 处 缺口：用实际字符串（对/引号形式）。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(old, new, label, expect=1):
    global t
    c = t.count(old)
    if c != expect:
        print(f'[SKIP] {label}: count={c}')
        return
    t = t.replace(old, new)
    print(f'[OK] {label} ({c})')

rep('三个缺口对 $v\\ge0$ 非负', '三个非负差对 $v\\ge0$ 非负', '3.5.3 三个缺口对')
rep('不是技术缺口', '不是技术性的不足', '技术缺口(2处)', expect=2)
rep('语料的判词原文是', '语料的判词是', '判词原文→判词')

open(p, 'w', encoding='utf-8', newline='').write(t)
print()
for s in ['收口','缺口','钉死','好看','跑到']:
    print(f'剩余 {s}: {t.count(s)}')
print('chars', n0, '->', len(t))
