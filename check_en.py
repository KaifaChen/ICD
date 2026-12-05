# -*- coding: utf-8 -*-
r"""英文版检查：CJK 残留、关键修订点、术语一致性。"""
import re
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\EN_v71\Information_Constrained_Dynamics_v7.1_EN.md"
t = open(p, encoding='utf-8').read()
cjk = re.findall(r'[\u4e00-\u9fff]', t)
print('CJK chars:', len(cjk))
# 连续 CJK 块（>20 字）说明可能未翻译
blocks = [m.group(0) for m in re.finditer(r'[\u4e00-\u9fff，。；：、（）《》]{20,}', t)]
print('CJK blocks >=20:', len(blocks))
for b in blocks[:10]: print('  >', b[:120])
print()
# 关键修订点
must = {
 'per-edge': 'per-edge', 'four-chain': 'four-chain', 'conditionally established': 'conditionally established',
 'Hellinger': 'Hellinger', 'discrepancy': 'discrepancy', 'cross-coupling': 'cross-coupl',
 'spectral action': 'spectral action', 'cutoff': 'cutoff', 'Lambda': '\\Lambda',
 'non-abelian curvature': 'non-abelian curvature', 'complexification': 'complexification',
 'exactly lumpable': 'exactly lumpable', 'hypercharge embedding': 'hypercharge embedding',
 'no-go': 'no-go', 'lumpable': 'lumpable',
}
for k, s in must.items():
    print(f'{k}: {t.count(s)}')
print()
print('=== 摘要开头 ===')
i = t.find('This paper')
print(t[i:i+900] if i>=0 else 'NOT FOUND')
