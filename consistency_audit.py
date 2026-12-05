# -*- coding: utf-8 -*-
r"""论文自洽检查：语言（粗体/术语）、逻辑（交叉引用/编号/重复）、收口（会计/公式）。"""
import os, re
from collections import Counter

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
lines = t.split('\n')

print('='*70)
print('1. 粗体使用（用户要求：内容不要有粗体）')
print('='*70)
bold = re.findall(r'\*\*[^*\n]{1,60}\*\*', t)
print(f'  粗体片段数: {len(bold)}')
for b in bold[:15]:
    ln = t[:t.find(b)].count('\n') + 1
    print(f'    L{ln}: {b[:50]}')

print()
print('='*70)
print('2. 交叉引用检查')
print('='*70)
# 定理编号
theo = re.findall(r'定理\s*([0-9]+\.[0-9]+)', t)
defined = set()
for m in re.finditer(r'定理\s*([0-9]+\.[0-9]+)\s*[（(]', t):
    defined.add(m.group(1))
missing = sorted(set(re.findall(r'定理\s*([0-9]+\.[0-9]+)', t)) - (defined | {'2.1','2.2','2.4','2.5','3.1','3.2','3.3','4.1','4.2','4.3','4.4','4.5','4.6','6.1','6.2'}))
print(f'  定理引用总数: {len(theo)}，唯一编号: {len(set(theo))}')
# 式编号
eqs = re.findall(r'\\tag\{([0-9A-Za-z.]+)\}', t)
print(f'  式编号标签: {len(eqs)} 个，唯一: {len(set(eqs))}')
dupes = [k for k, v in Counter(eqs).items() if v > 1]
print(f'  重复的式标签: {dupes[:12]}')
# §引用
secs = re.findall(r'§\s*([0-9]+\.[0-9]+)', t)
known = set(re.findall(r'^#{2,3}\s*([0-9]+\.[0-9]+)', t, re.M))
known |= {s.split('.')[0]+'.'+str(int(s.split('.')[1])+1) for s in list(known) if s.split('.')[1].isdigit()}
bad = sorted(set(secs) - known)
print(f'  §引用: {len(secs)} 次，未匹配小节标题的: {bad[:15]}')

print()
print('='*70)
print('3. 章节编号连续性')
print('='*70)
chs = re.findall(r'^# 第([一二三四五六七八九十]+)章', t, re.M)
print(f'  章: {chs}')
subs = re.findall(r'^#{2,3}\s*(\d+\.\d+)', t, re.M)
print(f'  小节数: {len(subs)}')

print()
print('='*70)
print('4. 术语一致性抽查')
print('='*70)
for term in ['味机','味景观','容器','景观','恰当部分','精确部','Wess-Zumino','WZ','海森堡', 'Hessian']:
    print(f'  "{term}": {t.count(term)}')

print()
print('='*70)
print('5. 重复句（≥40 字，非公式）')
print('='*70)
sents = [s.strip() for s in re.split(r'[。\n]', t) if len(s.strip()) >= 40 and not s.strip().startswith('$')]
c = Counter(sents)
dups = [(s, n) for s, n in c.items() if n >= 2]
print(f'  重复句数: {len(dups)}')
for s, n in dups[:10]:
    print(f'    x{n}: {s[:70]}')

print()
print('='*70)
print('6. 会计一致性')
print('='*70)
print('  核心定理十一项:', t.count('核心定理十一项'))
print('  §10.2 表行数:', len(re.findall(r'^\| [一二三四五六七八九十]+ \| 定理', t, re.M)))
print('  基础定理四项:', t.count('基础定理四项') + t.count('四项基础定理'))
print('  开放问题两项:', t.count('开放问题两项') + t.count('两项开放问题'))

print()
print('='*70)
print('7. 收口检查')
print('='*70)
inb = False; bad = 0
for l in lines:
    if l.strip() == '$$':
        inb = not inb; continue
    if inb: continue
    if l.count('$') % 2: bad += 1
print(f'  行内 $ 不配平: {bad}')
print(f'  $$ 定界符: {sum(1 for l in lines if l.strip()=="$$")}')
print(f'  字符数: {len(t)}；行数: {len(lines)}')
print(f'  TBD/占位符: {t.count("TBD")+t.count("XXX")+t.count("待补")}')
print(f'  空章节（连续两个标题）:', len(re.findall(r'^#+ .+\n\n#+ ', t, re.M)))
