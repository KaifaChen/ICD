# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
lines = t.split('\n')
keys = ['开放问题', '未解', '边界', '可检验', '可判定', '下一步', '不展开', '未构造', '未证明', '候选']
cnt = 0
for i, l in enumerate(lines):
    if any(k in l for k in keys) and len(l) > 40:
        print(f'L{i+1}:', l[:160])
        cnt += 1
        if cnt >= 50:
            break
