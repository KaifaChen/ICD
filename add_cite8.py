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
r"""补 [8] 引用（有限因子条件处）。"""
import os
p = _PAPER
t = open(p, encoding='utf-8').read()
# 找有限因子节中不含 $ 的锚点
anchor = '满足这个条件的粗粒化称为有限马尔可夫因子。'
i = t.find(anchor)
if i >= 0:
    j = i + len(anchor)
    t = t[:j] + '本条件在具体容器上的核对见文献 [8]。' + t[j:]
    open(p, 'w', encoding='utf-8').write(t)
    print('已补 [8] 引用')
else:
    print('锚点未找到')
# 复检
import re
m = re.search(r'^#+\s*参考文献.*$', t, re.M)
body = t[:m.start()] if m else t
for n in range(1, 11):
    print('[%d] 正文引用:' % n, len(re.findall(r'\[%d\]' % n, body)))
