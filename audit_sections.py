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
r"""全文检查：找出"只有描述"的章节/小节。
   判据：小节内公式数($...$ 或 $$...$$)为 0 且数字/数值为 0 或极少。
"""
import re
p = _PAPER
text = open(p, encoding='utf-8').read()

# 按标题切分
lines = text.split('\n')
sections = []
cur_title = None
cur_level = None
buf = []
for l in lines:
    m = re.match(r'^(#{1,3})\s+(.*)$', l)
    if m:
        if cur_title is not None:
            sections.append((cur_level, cur_title, '\n'.join(buf)))
        cur_level = len(m.group(1))
        cur_title = m.group(2).strip()
        buf = []
    else:
        buf.append(l)
if cur_title is not None:
    sections.append((cur_level, cur_title, '\n'.join(buf)))

print('%-4s %-46s %6s %5s %5s %s' % ('lv', 'section', 'chars', 'dsp', 'num', 'flag'))
for lv, title, body in sections:
    nchars = len(body)
    ndisp = len(re.findall(r'\$\$', body)) // 2
    ninline = len(re.findall(r'\$[^$]+\$', body))
    nnum = len(re.findall(r'\d+\.\d+', body)) + len(re.findall(r'10\^', body))
    flag = ''
    if lv >= 2 and nchars > 200 and ndisp == 0 and ninline == 0:
        flag = 'NO-FORMULA'
    elif lv >= 2 and nchars > 300 and nnum == 0 and ninline <= 2:
        flag = 'NO-DATA'
    print('%-4d %-46s %6d %5d %5d %s' % (lv, title[:44], nchars, ndisp + ninline, nnum, flag))
