# -*- coding: utf-8 -*-
r"""英文一致性修复：non-Abelian、this work→this paper、Section→§、eq.→Eq.、(9.4e)、QGT 首次定义。"""
import re
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\Information_Constrained_Dynamics_v7.1_EN.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) 大小写：non-abelian → non-Abelian；abelian → Abelian
c1 = t.count('non-abelian'); t = t.replace('non-abelian', 'non-Abelian')
c2 = t.count('abelian');     t = t.replace('abelian', 'Abelian')
print(f'non-abelian: {c1} | abelian: {c2}')

# 2) this work → this paper
c3 = t.count('this work'); t = t.replace('this work', 'this paper')
print('this work:', c3)

# 3) Section X.Y → §X.Y
c4 = len(re.findall(r'\bSection (\d+(?:\.\d+)*)', t))
t = re.sub(r'\bSection (\d+(?:\.\d+)*)', r'§\1', t)
print('Section refs:', c4)

# 4) eq. → Eq.；Eq. 9.4e → Eq. (9.4e)
c5 = len(re.findall(r'\beq\.', t)); t = re.sub(r'\beq\.', 'Eq.', t)
c6 = len(re.findall(r'Eq\. (\d+\.\d+[a-z])', t))
t = re.sub(r'Eq\. (\d+\.\d+[a-z])', r'Eq. (\1)', t)
print('eq.:', c5, '| Eq. 9.4e:', c6)

# 5) QGT 首次定义
i = t.find('QGT')
if i >= 0:
    seg = t[max(0, i-160):i+3]
    print('first QGT context:', repr(seg[-90:]))
    if 'quantum geometric tensor (QGT)' not in t[:i]:
        # 把首次出现的 "the Abelian QGT" 改为定义式
        t = t.replace('the Abelian QGT', 'the Abelian quantum geometric tensor (QGT)', 1)
        print('[OK] QGT 首次定义已补')

open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
print('remaining non-abelian:', t.count('non-abelian'), '| this work:', t.count('this work'), '| Section:', len(re.findall(r'\bSection ', t)))
