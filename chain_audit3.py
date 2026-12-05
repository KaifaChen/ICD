# -*- coding: utf-8 -*-
r"""核对 §3.8 手递句、§5.8 手递句、§9.6 的"六项"计数。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
for key in ['## 5.8', '## 3.8']:
    i = t.find(key)
    print('=====', key, '=====')
    print(t[i:i+900].replace('\n',' ')[:850])
    print()
i = t.find('六项不可声称事项')
print('=== 六项不可声称 ===')
print(t[max(0,i-300):i+120].replace('\n',' '))
print()
print('§9.5 的条目（起首"本文不声称"的行数）:', t.count('本文不声称'))
