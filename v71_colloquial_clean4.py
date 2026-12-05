# -*- coding: utf-8 -*-
r"""剩余口语清理：实测→数值计算；吃掉→吸收；非常→检查。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)
import re
def rep(old, new, label, expect=1):
    global t
    c = t.count(old)
    if c != expect:
        print(f'[SKIP] {label}: count={c}')
        return
    t = t.replace(old, new)
    print(f'[OK] {label} ({c})')

rep('（真环面实测）', '（环面的数值计算值）', '真环面实测')
rep('与实测值不同', '与数值计算值不同', '实测值')
rep('的实测 RMS 为', '的数值 RMS 为', '实测 RMS', expect=2)
rep('由其动力学直接测得', '由其动力学直接计算得', '直接测得')
rep('被 $X,Y$ 吃掉', '被 $X,Y$ 吸收', 'Goldstone 吃掉')

open(p, 'w', encoding='utf-8', newline='').write(t)
print()
for s in ['实测','吃掉','收口','缺口','钉死','好看','跑到']:
    print(f'剩余 {s}: {t.count(s)}')
print('chars', n0, '->', len(t))
# 非常 上下文
for m in re.finditer('非常', t):
    k = m.start(); print('非常 ...', t[max(0,k-60):k+60])
