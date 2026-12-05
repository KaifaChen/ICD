# -*- coding: utf-8 -*-
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
import re
for m in re.finditer(r'\*\*[^*\n]{1,80}\*\*', t):
    ln = t[:m.start()].count('\n')+1
    print(ln, ':', repr(m.group(0)))
t = t.replace('**', '')
open(p, 'w', encoding='utf-8').write(t)
print('已去粗体:', t.count('**'), '字符:', len(t))
