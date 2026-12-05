# -*- coding: utf-8 -*-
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
r"""列出第四至第六章各小节标题，检查定理陈述位置。"""
import re
p = _PAPER
lines = open(p, encoding='utf-8').read().split('\n')
in_ch = None
for i, l in enumerate(lines):
    s = l.strip()
    m = re.match(r'^#\s+(第[一二三四五六七八九十]+章.*)$', s)
    if m:
        in_ch = m.group(1)
        print('\n==', in_ch)
        continue
    if in_ch and in_ch.startswith('第') and re.match(r'^#{2,3}\s', s):
        if any(in_ch.startswith(x) for x in ['第四章', '第五章', '第六章']):
            print('  ', i+1, s[:60])
# 检查第四、五、六章是否有"定理"字样
t = '\n'.join(lines)
for ch in ['第四章', '第五章', '第六章']:
    i = t.find('# ' + ch)
    j = t.find('# ', i+5)
    seg = t[i:j if j > 0 else len(t)]
    cnt = seg.count('定理')
    print(f'\n{ch} "定理" 出现次数: {cnt}')
    for m in re.finditer(r'定理[^\n。]{0,40}', seg):
        print('   ', m.group(0)[:60])
