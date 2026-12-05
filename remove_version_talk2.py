# -*- coding: utf-8 -*-
r"""清除最后几处版本比较：
   - §7.4.3 整节（v6.0 错误对照）；
   - §8.1.3 的"此前的版本用..."；
   - §8.2.3 的"此前的版本用比值的平方根..."；
   - 附录 E.3 的"此前的版本写..."；
   - 摘要的"（其中五项在本版中修正，见 §10.2）"。
"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) §7.4.3 整节删除
i = t.find('### 7.4.3')
j = t.find('### 7.4.4')
if i > 0 and j > i:
    t = t[:i] + t[j:]; print('  [OK] §7.4.3 已删')
else:
    print('  [MISS] §7.4.3')

# 2) §8.1.3
a = '此前的版本用平面波二阶变分 $S_2$ 的符号作判据，该判据在洛伦兹号差下不成立。'
if a in t:
    t = t.replace(a, '', 1); print('  [OK] §8.1.3')
else:
    print('  [MISS] §8.1.3')

# 3) §8.2.3
a2 = '此前的版本用"比值的平方根"算出 $0.1863$，是错的（正确比值为 $e^{-31.16}$，平方根 $1.7\\times10^{-7}$），已更正。'
if a2 in t:
    t = t.replace(a2, '', 1); print('  [OK] §8.2.3')
else:
    # 可能措辞不同，用较短的锚
    i = t.find('此前的版本用"比值的平方根"')
    if i > 0:
        j2 = t.find('\n', t.find('已更正', i))
        t = t[:i] + t[j2+1:]
        print('  [OK] §8.2.3（短锚）')
    else:
        print('  [MISS] §8.2.3')

# 4) 附录 E.3
a3 = '此前的版本写 $\\frac14-\\frac{3}{16}\\sin^2\\theta$（$\\theta=\\pi/2$ 给 $1/16$），与数值不符，现已更正。'
if a3 in t:
    t = t.replace(a3, '', 1); print('  [OK] E.3')
else:
    i = t.find('此前的版本写')
    if i > 0:
        j3 = t.find('\n', t.find('现已更正', i))
        t = t[:i] + t[j3+1:]
        print('  [OK] E.3（短锚）')
    else:
        print('  [MISS] E.3')

# 5) 摘要括号
a4 = '（其中五项在本版中修正，见 §10.2）'
if a4 in t:
    t = t.replace(a4, '', 1); print('  [OK] 摘要')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
