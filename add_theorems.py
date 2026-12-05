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
r"""为论文补出缺失的定理编号陈述（12 定理中的 10 条），并修复推论 2.3 编号。
   12 核心定理编号：2.5, 3.1, 3.3, 4.1–4.6, 5.1, 6.1, 6.2。
   另有基础定理 2.1, 2.2, 2.4（引自文献 [1]）与 Hodge 命题 3.2。
"""
import os
p = _PAPER
t = open(p, encoding='utf-8').read()
n0 = len(t)
def ins_after(t, anchor, add):
    i = t.find(anchor)
    if i < 0:
        print('  [MISS]', anchor[:36]); return t
    j = i + len(anchor)
    print('  [OK]', anchor[:28])
    return t[:j] + add + t[j:]

# 0) 推论 2.3 编号
t = t.replace('推论。若链有限且不可约，则不变分布存在且唯一。',
              '推论 2.3。若链有限且不可约，则不变分布存在且唯一。')

# 1) 定理 2.5：井数 = 慢模数 + 1（§2.5）
t = ins_after(t, '慢模的数目与因果态的数目之间有一个确定的关系。',
'''定理 2.5。设慢模的数目为 $k$，则商过程的因果态数目为 $k+1$；等价地，井的数目等于慢模数加一。''')

# 2) 定理 4.1：统计标架度量的号差（§4.3）
t = ins_after(t, '诱导度规 (4.1) 自动为洛伦兹号差。',
'''

定理 4.1（统计标架与号差）。设目标度量为统计标架度量 $\\eta = \\delta - 2nn^{\\mathsf{T}}$，背景为仿射映射，则诱导度规的号差为 $(-,+,+,\\ldots,+)$。''')

# 3) 定理 4.2：六横模无鬼（§4.5）
t = ins_after(t, '取 $g^{(0)}_{\\mu\\nu} = \\mathrm{diag}(-1,+1,+1,+1)$，并取横模为类空的。',
'''

定理 4.2（横模无鬼）。设背景为仿射映射，$V_0 > 0$。则六个横模的二阶变分为正，即不存在动力学鬼。''')

# 4) 定理 4.3：场方程（§4.6）
t = ins_after(t, '代入 (4.17)，令变分为零，并用 $\\eta^{BC}$ 缩并，得',
'''

定理 4.3（场方程）。作用量 (4.8) 的变分给出场方程 (4.19)。''')

# 5) 定理 4.4：质量谱（§4.7）
t = ins_after(t, '将 (4.22) 写成',
'''

定理 4.4（质量谱）。设 $V_0 \\ne 0$，则线性化场方程给出质量矩阵 (4.23)。''')

# 6) 定理 4.5：非阿贝尔曲率（§4.8.1）
t = ins_after(t, '在简并子空间上，$F$ 含 Wess-Zumino 项，因此是非阿贝尔的。',
'''

定理 4.5（非阿贝尔曲率）。给定复化，矩阵量子几何张量的虚部给出非阿贝尔曲率，即 (4.25)。''')

# 7) 定理 4.6：复结构（§4.8.2）
t = ins_after(t, '慢子空间为复子空间，复结构出现。',
'''

定理 4.6（复结构）。设驱动强度小于一，即 $A < 1$，则慢子空间为复子空间。''')

# 8) 定理 5.1：景观等于恰当部分（§5.2.2）
t = ins_after(t, '定义（景观）。景观是上述分解中的顶点函数 $\\varphi$。',
'''

定理 5.1（景观即恰当部分）。在平稳态下，景观等于环境梯度的恰当部分：$f = \\mathrm{d}\\varphi + f_h$ 中的 $\\varphi$ 即景观。''')

# 9) 定理 6.1：Fisher 等于 Hess（§6.2.1）
t = ins_after(t, '此式正是 Fisher 信息矩阵的定义（推导见附录 D.2）。',
'''

定理 6.1（Fisher 等于 Hess）。对指数族分布，Fisher 信息矩阵等于自由能的 Hessian，即 (6.3)。''')

# 10) 定理 6.2：EH+Λ 形式（§6.3.1）
i = t.find('给出作用量的形式：')
if i >= 0:
    t = ins_after(t, '给出作用量的形式：',
'''

定理 6.2（爱因斯坦-希尔伯特形式）。在四维、度规独立且联络为 Levi-Civita、作用量局域、场方程阶数不超过二的条件下，引力作用量唯一为 (6.4)，其场方程为 (6.7)。''')
else:
    print('  [MISS] 定理 6.2 锚点，尝试备选')
    for alt in ['这一定理给出作用量的形式', 'Lovelock 定理']:
        if alt in t:
            t = ins_after(t, alt, '')
            print(' 备选:', alt)
            break

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))

import re
defs = re.findall(r'定理\s*([0-9]+\.[0-9]+)[。]', t)
print('定理编号:', sorted(set(defs), key=lambda x: [int(y) for y in x.split('.')]))
print('推论 2.3 存在:', '推论 2.3' in t)
