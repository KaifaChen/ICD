# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
# 1) 修双反斜杠：文件里是 \\approx（两个反斜杠），应为 \approx（一个）
bad = '\\\\approx'
good = '\\approx'
print('双反斜杠处数:', t.count(bad))
t = t.replace(bad, good)
# 2) 读法注明
old = '上（$0.43\\%$ 内）'
print('锚:', old in t)
if old in t:
    t = t.replace(old, '上（取饱和读法的 $0.8075$ 时差 $0.43\\%$；取 FR 读法的 $0.8003$ 时差 $1.3\\%$）', 1)
open(p, 'w', encoding='utf-8').write(t)
print(n0, '->', len(t))
