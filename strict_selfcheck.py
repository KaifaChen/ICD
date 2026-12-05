# -*- coding: utf-8 -*-
r"""严格自检：全文一致性审计。
   1) 定理/命题/定义/假设的编号与引用
   2) 撤回/删除/降级的声明与实际内容是否一致
   3) 会计数字（定理数、输入数、开放问题数）
   4) 数值口径（应已按语料改正的数值是否还有旧值）
   5) 重复与矛盾短语
"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
lines = t.split('\n')

print('='*78)
print('1. 编号对象清单')
print('='*78)
for kind in ['定理', '命题', '定义', '推论', '假设']:
    nums = sorted(set(re.findall(kind + r'\s*([0-9]+\.[0-9]+)', t)))
    print(f'{kind}: {nums}')

print()
print('='*78)
print('2. 撤回/降级声明 vs 实际内容')
print('='*78)
checks = [
 ('三项链残留', '三项链'),
 ('四项链出现', '四项链'),
 ('Fisher 距离（旧名）', 'Fisher 距离'),
 ('Fisher–Hessian', 'Fisher–Hessian'),
 ('0.1863 旧值', '0.1863'),
 ('0.788 旧值', '0.788'),
 ('0.12 no-go 旧值出现', '零点一二'),
 ('0.0909 新值', '零点零九零九'),
 ('m^2=∂²φ/φ', 'partial^2\\varphi'),
 ('Hess 等于负 Fisher', 'Hess 等于负 Fisher'),
 ('作用量负号', 'S = -\\int'),
]
for name, key in checks:
    print(f'  {name}: {t.count(key)}')

print()
print('='*78)
print('3. 会计数字')
print('='*78)
for pat in ['十二项', '十项', '核心定理', '基础定理', '八项输入', '两项开放']:
    print(f'  "{pat}": {t.count(pat)}')

print()
print('='*78)
print('4. 重复段落检测（≥60 字的重复句子）')
print('='*78)
sents = [s.strip() for s in re.split(r'[。\n]', t) if len(s.strip()) >= 60]
from collections import Counter
c = Counter(sents)
dups = [(s, n) for s, n in c.items() if n >= 2]
print(f'  重复句数: {len(dups)}')
for s, n in dups[:12]:
    print(f'    x{n}: {s[:60]}...')

print()
print('='*78)
print('5. 数值口径核对（关键数字）')
print('='*78)
nums = {
 '8.641e15 / 8.64': t.count('8.641'),
 '253.81 / 254': t.count('253.81'),
 '7.2534': t.count('7.2534'),
 '38.4121': t.count('38.4121'),
 '0.4287（正确平稳分布）': t.count('0.4287'),
 '0.2757（旧错值）': t.count('0.2757'),
 '0.2481（混合正确值）': t.count('0.2481'),
 '0.1981（旧错值）': t.count('0.1981'),
 '1.7146e-7': t.count('1.7146'),
 '1/4（E.13 正确）': t.count('1/4'),
 '1/16（旧值）': t.count('1/16'),
}
for k, v in nums.items():
    print(f'  {k}: {v}')
