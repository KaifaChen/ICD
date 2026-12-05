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
r"""去掉 [2]–[8]（已入附录），[1] 精简，外部文献重编号，正文引用改为附录指针。"""
import os, re
p = _PAPER
t = open(p, encoding='utf-8').read()
n0 = len(t)

# ---------- 1) 正文引用改为附录指针 ----------
subs = [
 ('（完整推导见附录 D）', '（完整推导见附录 D）'),  # 保持
 ('这一不等式称为四项链。 [3]', '这一不等式称为四项链。其证明见附录 A。'),
 ('，[2]给定复化后', '，给定复化后'),
 ('给定复化后，五维复空间上的量子几何张量为（完整推导见附录 D）', '给定复化后，五维复空间上的量子几何张量为（完整推导见附录 D）'),
 ('[6]载体取反对称部分', '载体取反对称部分'),
 ('容器是一个具有十二个微观状态的马尔可夫链。 [7]', '容器是一个具有十二个微观状态的马尔可夫链。'),
 ('核由 MSR 作用量给出（分解见附录 F）。MSR 作用量为 [4][5]', '核由 MSR 作用量给出（分解见附录 F）。MSR 作用量为'),
 ('核由 MSR 作用量给出（分解见附录 F） [4][5]', '核由 MSR 作用量给出（分解见附录 F）'),
 ('本条件在具体容器上的核对见文献 [8]。', '本条件在具体容器上的核对见附录 B。'),
 ('（推导见附录 D.2）', '（推导见附录 D.2）'),
]
for a, b in subs:
    if a in t:
        t = t.replace(a, b)
        print('替换:', a[:26])

# 兜底：清理残留的 [2]–[8]
for n in range(2, 9):
    for pat in [f' [{n}]', f'[{n}]', f' [ {n} ]']:
        # 只处理正文（参考文献节之前）
        i = t.find('# 参考文献')
        body, refs = t[:i], t[i:]
        body = body.replace(pat, '')
        t = body + refs
print('正文残留检查:')
i = t.find('# 参考文献'); body = t[:i]
for n in range(1, 11):
    print(f'  [{n}]:', len(re.findall(r'\[%d\]' % n, body)))

# ---------- 2) 重写参考文献 ----------
i = t.find('# 参考文献')
j = t.find('# 人工智能使用声明')
newrefs = '''# 参考文献

[1] Information-Constrained Physical Systems: Conditional Formation. https://zenodo.org/records/24564363

[2] Lovelock, D. The Einstein tensor and its generalizations. Journal of Mathematical Physics 12(3), 498–501 (1971). DOI: 10.1063/1.1665613.

[3] Provost, J. P., Vallée, G. Riemannian structure on manifolds of quantum states. Communications in Mathematical Physics 76(3), 289–301 (1980). DOI: 10.1007/BF02193559.

'''
t = t[:i] + newrefs + (t[j:] if j > i else '')

# ---------- 3) 正文中 [9][10] 重编号为 [2][3] ----------
i = t.find('# 参考文献'); body, refs = t[:i], t[i:]
body = body.replace('[9]', '[2]').replace('[10]', '[3]')
t = body + refs

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
i = t.find('# 参考文献')
print(t[i:i+700])
