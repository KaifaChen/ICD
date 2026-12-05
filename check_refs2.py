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
r"""核对参考文献：位置、标题一致性、正文引用情况。"""
import re, os
p = _PAPER
t = open(p, encoding='utf-8').read()

# 1) 找参考文献节
m = re.search(r'^#+\s*参考文献.*$', t, re.M)
if m:
    print('参考文献节标题:', repr(m.group(0)), '位置', m.start())
    print(t[m.start():m.start()+900])
else:
    print('未找到参考文献节标题')

# 2) 正文引用统计（去掉参考文献节之后的部分）
if m:
    body = t[:m.start()]
    for n in range(1, 11):
        hits = len(re.findall(r'\[\s*%d\s*\]' % n, body))
        print(f'[{n}] 正文引用: {hits}')
    # 3) 检查"文献"字样
    print('正文出现"文献"次数:', body.count('文献'))
