# -*- coding: utf-8 -*-
r"""英文版收尾：标题大小写统一、复制到主目录、最终检查。"""
import shutil, os, re
src = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\EN_v71\Information_Constrained_Dynamics_v7.1_EN.md"
t = open(src, encoding='utf-8').read()
for a, b in [('Dynamics of the field', 'Dynamics of the Field'),
             ('Proof details', 'Proof Details'),
             ('Numerical methods', 'Numerical Methods'),
             ('Script description', 'Script Description')]:
    if t.count(a) == 1:
        t = t.replace(a, b); print('[OK]', a, '->', b)
    else:
        print('[SKIP]', a, t.count(a))
open(src, 'w', encoding='utf-8', newline='').write(t)
# 复制到主目录
dst = r"E:\LOGIC AI\_集成推导\信息约束动力学\Information_Constrained_Dynamics_v7.1_EN.md"
shutil.copy2(src, dst)
print('copied to', dst)
tt = open(dst, encoding='utf-8').read()
print('chars', len(tt), '| lines', tt.count('\n') + 1)
print('title line:', repr(tt.split('\n')[0]))
print('two couplings:', tt.count('two couplings'))
print('Witten:', tt.count('Witten'))
print('Landau:', tt.count('Landauer'))
print('CJK blocks:', len(re.findall(r'[\u4e00-\u9fff]{20,}', tt)))
