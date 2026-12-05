# -*- coding: utf-8 -*-
r"""推导链审计的修正：§3.8 手递句（章节编号/四个泛函的作用）、§9.6 的"六项"计数。"""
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

rep('本章的结论交给第四章：恰当部分与调和部分将在第四章用于构造势函数与和乐；四个泛函的定义将用于构造作用量中的势。',
    '本章的结论交给后文：恰当部分在第五章给出景观与势函数；调和部分在第六章给出和乐标量；逐边参数在第七章的标度律中使用。四个泛函与逐边不等式是结构运动学的描述层，不直接进入后续构造。',
    '§3.8 手递句')
rep('六项不可声称事项已如实列出。',
    '不可声称事项已在 §9.5 逐条列出。',
    '§9.6 六项→逐条')

open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
