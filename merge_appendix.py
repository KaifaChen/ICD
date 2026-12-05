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
r"""用补写的附录 A/B 替换论文中的空附录，并扩充第八章。"""
import os
base = _BASE
p = os.path.join(base, '信息约束动力学初探_论文_v6.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)
app = open(os.path.join(base, '附录AB_补写_v1.0.md'), encoding='utf-8').read()

# 附录 A/B 从 '## 附录 A 证明细节' 到 '## 附录 C 脚本说明' 之前
i0 = t.find('## 附录 A 证明细节')
i1 = t.find('## 附录 C 脚本说明')
print('appendix anchors:', i0, i1)
if i0 > 0 and i1 > i0:
    t = t[:i0] + app.strip() + '\n\n' + t[i1:]
    open(p, 'w', encoding='utf-8').write(t)
    print('附录 A/B 已替换;', n0, '->', len(t))
else:
    print('未找到附录锚点')
