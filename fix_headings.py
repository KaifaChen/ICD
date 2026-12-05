# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
t = t.replace('### 5.6 味结构与三代', '## 5.6 味结构与三代', 1)
t = t.replace('### 5.2.6 "景观从哪来"的地位', '### 5.2.6 景观来源的地位', 1)
open(p, 'w', encoding='utf-8').write(t)
print('字符:', len(t))
for l in t.split('\n'):
    if l.startswith('## 5.') or l.startswith('### 5.6') or l.startswith('### 5.2'):
        print(l)
