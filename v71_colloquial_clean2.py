# -*- coding: utf-8 -*-
r"""清除最后 3 处 缺口。"""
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
    print(f'[OK] {label}')

rep('三个缺口在', '三个非负差在', '3.5.3 三个缺口在')
rep("并明确'不是技术缺口'", '并明确指出它不是技术性的不足', '并明确指出')
rep("语料的判词原文是：'R7 = no-go（量纲层；不是技术缺口）", '语料的判词是：R7 = no-go（量纲层；不是技术性的不足）', '判词原文')

open(p, 'w', encoding='utf-8', newline='').write(t)
print()
for s in ['收口','缺口','钉死','好看','跑到','痕迹']:
    print(f'剩余 {s}: {t.count(s)}')
print('chars', n0, '->', len(t))
