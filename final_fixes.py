# -*- coding: utf-8 -*-
r"""收尾修正：§8.1.6 与 §5.6.5 的 no-go 数值、公式不配平（\rVert 行拆）。"""
import os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

fixes = [
 ('精确枚举全部状态级三块划分：有向读法下最小偏差为零点零九零九，双向读法下为零点零二零二，精确可集总的三块划分个数均为零。此前版本给出的零点一二未复现。',
  '精确枚举全部状态级三块划分（$S(12,3)=86\\,526$ 个）：有向环读法下最小偏差为 $0.2$，不存在精确划分；双向环读法下**存在精确可集总的三块划分** $\\{w_0\\},\\{w_1,w_4\\},\\{w_2,w_3\\}$（各 4 态）。此前的 $0.0909$ 与 $0.0202$ 未复现，本版以独立枚举为准。'),
 ('对后一种容器精确枚举全部状态级三块划分：有向读法下最小偏差为零点零九零九，双向读法下为零点零二零二，精确可集总的划分个数均为零。',
  '对后一种容器精确枚举全部状态级三块划分（$86\\,526$ 个）：有向环读法下最小偏差为 $0.2$，不存在精确划分；双向环读法下存在精确可集总的三块划分 $\\{w_0\\},\\{w_1,w_4\\},\\{w_2,w_3\\}$（各 4 态）。'),
]
for a, b in fixes:
    if a in t:
        t = t.replace(a, b, 1); print('[OK]', a[:30])
    else:
        print('[MISS]', a[:30])

# 修 \rVert 拆行
lines = t.split('\n')
out = []
i = 0
while i < len(lines):
    if i+1 < len(lines) and lines[i].rstrip().endswith('$\\lVert F') and lines[i+1].lstrip().startswith('Vert='):
        out.append(lines[i].rstrip() + '\\rVert=' + lines[i+1].lstrip()[len('Vert='):])
        print('[OK] 合并 \\rVert 拆行')
        i += 2
        continue
    out.append(lines[i]); i += 1
t = '\n'.join(out)

open(p, 'w', encoding='utf-8').write(t)
print('完成; 总字符:', len(t))

# 最终检查
lines = t.split('\n'); inb = False; bad = 0
for l in lines:
    if l.strip() == '$$': inb = not inb; continue
    if inb: continue
    if l.count('$') % 2: bad += 1
print('行内 $ 不配平:', bad, '; $$ 行数:', sum(1 for l in lines if l.strip()=='$$'))
