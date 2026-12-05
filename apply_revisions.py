# -*- coding: utf-8 -*-
import re, os

# --- 路径解析（可移植）---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_PAPER_NAME = '信息约束动力学初探_论文_v6.0.md'
def _locate():
    for _d in (_os.getcwd(), _HERE, _os.path.dirname(_HERE), _os.path.dirname(_os.path.dirname(_HERE))):
        _p = _os.path.join(_d, _PAPER_NAME)
        if _os.path.exists(_p):
            return _p
    return _os.path.join(_os.path.dirname(_HERE), _PAPER_NAME)
_PAPER = _locate()
_BASE = _os.path.dirname(_PAPER)
# --- 路径解析结束 ---
base = _BASE
paper = os.path.join(base, '信息约束动力学_从HF到引力与规范场的形式_v3.0.md')
tree2 = open(os.path.join(base, '全景逻辑树_Master_Logic_Tree_v2.0.md'), encoding='utf-8').read()

# 提取 v2.0 的图（代码块）与图注
s = tree2.find('```'); e = tree2.find('```', s+3)+3
fig = tree2[s:e]
cap_s = tree2.find('## 图注'); cap_e = tree2.find('---', cap_s)
cap = tree2[cap_s:cap_e].replace('## 图注（论文正文用）', '').strip()

t = open(paper, encoding='utf-8').read()
# 替换旧 §0 的整段（从 '# 0 全景逻辑树' 到 '# 1 引言' 之前）
i0 = t.find('# 0 全景逻辑树')
i1 = t.find('# 1 引言')
if i0 > 0 and i1 > i0:
    new_sec = '# 0 全景逻辑树（The Master Logic Tree）\n\n' + fig + '\n\n' + cap + '\n\n'
    t = t[:i0] + new_sec + t[i1:]
    open(paper, 'w', encoding='utf-8').write(t)
    print('paper §0 replaced with v2.0')
else:
    print('marker not found', i0, i1)

# 术语正式化：常见口语替换（论文与理论）
repl = [
    ('算透了', '已推证'),
    ('锁死', '结构化约束'),
    ('搬走', '转移'),
    ('搬进', '转移至'),
    ('翻车', '失效'),
    ('攻下', '确立'),
    ('攻', '研究'),
    ('收口', '确立'),
    ('一张地图', '结构索引'),
    ('读者看完它，就知道每一节在链条的哪一位', '据此可定位每一节在推导链条中的位置'),
    ('无解', '无解'),
]
for fn in ['信息约束动力学_从HF到引力与规范场的形式_v3.0.md',
           '理论_v1.0_第1部分_底座与运动学.md',
           '理论_v1.0_第2部分_pi动力学景观与两支.md',
           '推导提纲_v1.0.md']:
    p = os.path.join(base, fn)
    if not os.path.exists(p):
        continue
    x = open(p, encoding='utf-8').read()
    for a, b in repl:
        x = x.replace(a, b)
    open(p, 'w', encoding='utf-8').write(x)
    print('formalized:', fn)

# 理论第 1 部分：L2 更名 + 六件套标注
p1 = os.path.join(base, '理论_v1.0_第1部分_底座与运动学.md')
x = open(p1, encoding='utf-8').read()
x = x.replace('## 6 六件套', '## 6 动力学结构条件（六件套）')
x = x.replace('# 第 1 部分　底座与运动学', '# 第 1 部分　底座与结构运动学（描述层）')
open(p1, 'w', encoding='utf-8').write(x)
print('Part1 updated')

# 提纲：L2 更名
p2 = os.path.join(base, '推导提纲_v1.0.md')
x = open(p2, encoding='utf-8').read()
x = x.replace('## L2　运动学', '## L2　结构运动学（描述层）')
x = x.replace('L2 运动学', 'L2 结构运动学')
x = x.replace('| **L2.5** | **$\\Delta S=\\sum J_ef_{h,e}$** | 平稳性 + Hodge | 耗散全在调和部 | **`[定理]`** |',
              '| **L2.5** | **$\\Delta S=\\sum J_ef_{h,e}$** | 平稳性 + Hodge | 稳态恒等式（耗散全在调和部） | **`[定理]`** |')
open(p2, 'w', encoding='utf-8').write(x)
print('outline updated')
print('DONE')
