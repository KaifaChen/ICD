# -*- coding: utf-8 -*-
r"""更新参考文献：去掉分节标题；[1] 改为英文标题。"""
p = _PAPER
t = open(p, encoding='utf-8').read()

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
# 1) 去掉分节标题
t = t.replace('## 本工作内部文档\n\n', '')
t = t.replace('## 外部文献\n\n', '')
t = t.replace('## 本工作内部文档\n', '')
t = t.replace('## 外部文献\n', '')

# 2) [1] 改英文标题
old1 = '[1] 信息约束的物理系统：有条件形成（v3.1 详细版）。Zenodo 存档：https://zenodo.org/records/24564363'
new1 = '[1] Information-Constrained Physical Systems: Conditional Formation (v3.1 详细版). Zenodo 存档：https://zenodo.org/records/24564363'
if old1 in t:
    t = t.replace(old1, new1)
    print('[1] 标题已改为英文')
else:
    print('warn: [1] 行未找到，尝试模糊匹配')
    import re
    t = re.sub(r'\[1\][^\n]*', new1, t, count=1)

open(p, 'w', encoding='utf-8').write(t)
# 显示参考文献节
i = t.find('# 参考文献')
print(t[i:i+1400])
