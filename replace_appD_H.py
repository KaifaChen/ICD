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
r"""用详细版 D/E/F/G/H 替换论文中的压缩版附录 D–H。"""
import os
base = _BASE
p = os.path.join(base, '信息约束动力学初探_论文_v6.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

D = open(os.path.join(base, '附录D_详细重写_v2.0.md'), encoding='utf-8').read()
EH = open(os.path.join(base, '附录E-H_详细重写_v2.0.md'), encoding='utf-8').read()
# 去掉各自的首部标题行
D = D.replace('# 附录 D（详细重写）\n', '').strip()
EH = EH.replace('# 附录 E（详细重写）\n', '').strip()
# 去掉 EH 中的重复标题 '# 附录 F（详细重写）' 等（本文件里没有）
newblock = D + '\n\n' + EH

i0 = t.find('# 附录 D 量子几何张量与非阿贝尔曲率')
i1 = t.find('# 参考文献')
print('anchors:', i0, i1)
if i0 > 0 and i1 > i0:
    t = t[:i0] + newblock + '\n\n' + t[i1:]
    open(p, 'w', encoding='utf-8').write(t)
    print('附录 D–H 已替换为详细版;', n0, '->', len(t))
else:
    print('锚点未找到')
