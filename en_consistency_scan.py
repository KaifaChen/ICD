# -*- coding: utf-8 -*-
r"""英文版一致性诊断（第一遍）：人称、术语变体、横线/大小写、章节引用。"""
import re
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\Information_Constrained_Dynamics_v7.1_EN.md"
t = open(p, encoding='utf-8').read()
def cnt(pat):
    return len(re.findall(pat, t))
print('=== 第一人称/主体 ===')
for pat in [r'\bwe\b', r'\bour\b', r'\bus\b', r'\bthis paper\b', r'\bthe present (paper|work)\b',
            r'\bthis work\b', r'\bthe paper\b', r'\bin this paper\b']:
    print(f'  {pat}: {cnt(pat)}')
print()
print('=== 术语变体 ===')
for pat in [r'non-Abelian', r'non-abelian', r'Yang[-–]Mills', r'Einstein[-–]Hilbert',
            r'per-edge', r'per edge', r'four-chain', r'four-term', r'lumpab',
            r'causal state', r'quantum geometric tensor', r'QGT',
            r'spectral action', r'scale law', r'flavor machine', r'flavour']:
    print(f'  {pat}: {cnt(pat)}')
print()
print('=== 横线/连字符 ===')
for pat in [r'Yang-Mills', r'Yang–Mills', r'Einstein-Hilbert', r'Einstein–Hilbert',
            r'non-Abelian', r'non-abelian', r'Fisher-Hessian', r'Fisher–Hessian',
            r'Wess-Zumino', r'Wess–Zumino', r'Martin–Siggia–Rose', r'Hodge']:
    print(f'  {pat}: {cnt(pat)}')
print()
print('=== 章节引用风格 ===')
for pat in [r'§\s*\d', r'\bSection \d', r'\bsection \d', r'\bAppendix [A-I]\b', r'\bappendix [A-I]\b', r'Eq\.', r'\beq\.']:
    print(f'  {pat}: {cnt(pat)}')
print()
print('=== 术语：两耦合 ===')
for pat in [r'two couplings', r'two coupling constants', r'the couplings']:
    print(f'  {pat}: {cnt(pat)}')
