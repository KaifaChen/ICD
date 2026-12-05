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
r"""把附录 D–H 并入论文（放在附录 C 之后、参考文献之前），并在正文加"完整推导见附录"的指引。"""
import os
base = _BASE
p = os.path.join(base, '信息约束动力学初探_论文_v6.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)
app = open(os.path.join(base, '附录D-H_支撑推导_v1.0.md'), encoding='utf-8').read()
# 去掉文档自己的 H1 标题行
app = app.replace('# 附录 D–H：支撑推导（据内部文档 [2]–[6]）\n', '')
app = app.strip()

# 插到参考文献之前
i = t.find('# 参考文献')
print('参考文献锚点:', i)
if i > 0:
    t = t[:i] + app + '\n\n' + t[i:]
else:
    print('未找到参考文献'); raise SystemExit

# 正文加指引
pairs = [
 ('给定复化后，五维复空间上的量子几何张量为',
  '给定复化后，五维复空间上的量子几何张量为（完整推导见附录 D）'),
 ('此式正是 Fisher 信息矩阵的定义。',
  '此式正是 Fisher 信息矩阵的定义（推导见附录 D.2）。'),
 ('核由 MSR 作用量给出。MSR 作用量为',
  '核由 MSR 作用量给出（分解见附录 F）。MSR 作用量为'),
 ('这一结论是结构化结论：它依赖于 $Q > 0$，而 $Q > 0$ 是 Gaussian 积分收敛的条件。',
  '这一结论是结构化结论：它依赖于 $Q > 0$，而 $Q > 0$ 是 Gaussian 积分收敛的条件。矩匹配的完整推导见附录 G。'),
 ('Lovelock 定理说：在四维流形上',
  'Lovelock 定理（文献 [9]）说：在四维流形上'),
]
for a, b in pairs:
    if a in t:
        t = t.replace(a, b, 1)
        print('指引已加:', a[:20])
    else:
        print('  warn 未找到:', a[:24])

open(p, 'w', encoding='utf-8').write(t)
print('并入完成;', n0, '->', len(t))
