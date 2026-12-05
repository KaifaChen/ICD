# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()

old = '四重 no-go（语料的完整判定）。 语料 `S1b_两台机器_重算_v1.0.md` 给出四条独立的否证，而不仅是"lumping 不行"：'
new = '否证的层次（语料的完整判定）。语料 `S1b_两台机器_重算_v1.0.md` 给出四组论证。按性质区分：两条是硬否证（① 与 ④），一条是观察（②），一条是待独立验证的断言（③）。'
print('四重锚:', old in t)
t = t.replace(old, new, 1)
t = t.replace('**两套读法不混用**', '两套读法不混用')
open(p, 'w', encoding='utf-8').write(t)
print('字符:', len(t), '; 粗体:', t.count('**'))
