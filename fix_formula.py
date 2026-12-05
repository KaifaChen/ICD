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
r"""修复 (5.1a) 公式块定界符，并检查行内公式 $ 配平。"""
p = _PAPER
text = open(p, encoding='utf-8').read()
lines = text.split('\n')

# 定位 (5.1a) 的孤立块
fixed = False
for i, l in enumerate(lines):
    if l.strip().startswith('\\tag{5.1a}'):
        # 公式内容在上一行
        if lines[i-1].strip().startswith('m^2 = '):
            lines[i-1:i+1] = ['$$', lines[i-1], lines[i], '$$']
            fixed = True
        break
if fixed:
    text = '\n'.join(lines)
    open(p, 'w', encoding='utf-8').write(text)
    print('已修复 (5.1a) 公式块')
else:
    print('未找到 (5.1a) 模式')

# 检查行内 $ 配平（排除 $$ 块）
lines = text.split('\n')
inblock = False
bad = []
for i, l in enumerate(lines):
    if l.strip() == '$$':
        inblock = not inblock
        continue
    if inblock:
        continue
    if l.count('$') % 2 != 0:
        bad.append((i+1, l[:90]))
print('行内 $ 不配平行数 =', len(bad))
for b in bad[:20]:
    print(' ', b[0], ':', repr(b[1]))
