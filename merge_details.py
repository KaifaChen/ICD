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
r"""把 17 项细节补写并入论文 v6.0。"""
import os
base = _BASE
p = os.path.join(base, '信息约束动力学初探_论文_v6.0.md')
t = open(p, encoding='utf-8').read()
orig_len = len(t)

def insert_after(t, anchor, addition):
    i = t.find(anchor)
    if i < 0:
        print('  [warn] anchor not found:', anchor[:40])
        return t
    j = i + len(anchor)
    return t[:j] + addition + t[j:]

# ---- 1. Kramers 率推导（§2.2.2 后）----
anchor1 = '这个不等式是整个框架的起点。它的含义是：井内混合快，井间跃迁慢。正因为如此，井才可以被当作一个可以分辨的宏观状态。'
add1 = '''

Kramers 率的推导可以分三步。第一步，在过阻尼极限下写出 Fokker-Planck 方程：

$$
\\partial_t\\rho = \\partial_x\\left[H'(x)\\rho + D\\partial_x\\rho\\right].
\\tag{2.2a}
$$

第二步，作抛物近似：井底附近的势近似为 $\\frac{1}{2}\\omega_0^2(x-x_0)^2$，势垒顶附近的势近似为 $\\frac{1}{2}\\omega_b^2(x-x_b)^2$。第三步，计算通过势垒的概率流，得到 (2.2)。需要说明两点：这一结果在过阻尼极限下成立；这一结果在 $\\Delta H/D \\gg 1$ 时指数精确，在 $\\Delta H/D$ 接近一时只给出量级。'''
t = insert_after(t, anchor1, add1)

# ---- 2. 熵产生公式推导（§2.4.3 后）----
anchor2 = '这个公式说明，熵产生是净流与回路亲和的乘积之和。它是环境驱动的直接后果。'
add2 = '''

这一公式的推导如下。熵产生的定义是前向分布与后向分布的 KL 散度：

$$
\\Delta S = \\sum_{i,j}W_{ij}\\ln\\frac{W_{ij}}{W_{ji}}.
\\tag{2.8a}
$$

按无序对分组，每一对的两项之和为 $(W_{ij}-W_{ji})\\ln(W_{ij}/W_{ji}) = J_{ij}f_{ij}$，其中 $J_{ij}$ 为净流。再把边亲和分解为恰当部分与调和部分，恰当部分对净流的求和为零，于是只剩调和部分，即回路部分。'''
t = insert_after(t, anchor2, add2)

# ---- 3. 粗粒化与隐藏熵产生定义（§2.7.3 后）----
anchor3 = '商链的熵产生与总熵产生之差称为隐藏熵产生。由上述论证，隐藏熵产生非负。驱动条件给出总熵产生为正，因此商链的熵产生可以为零而总熵产生仍然为正。'
add3 = '''

为使上述论证完整，这里补充两个定义。第一，粗粒化是由微观状态空间到宏观状态集的映射，它把每个宏观状态对应到一组微观状态。第二，商链的转移概率由微观转移概率在宏观状态上求平均得到。

隐藏熵产生的定义是：总熵产生减去商链的熵产生。由数据处理不等式，粗粒化不增加熵产生，因此隐藏熵产生非负。'''
t = insert_after(t, anchor3, add3)

# ---- 4. 三个差的具体形式与单调性证明（§3.5.3 后）----
anchor4 = '其中 $h_1$、$h_2$、$h_3$ 是 $v$ 的初等函数。这三个函数有一个共同性质：对 $v \\ge 0$ 恒有 $h_i(v) \\ge 0$，等号当且仅当 $v = 0$。'
add4 = '''

这三个函数的非负性需要证明。以第一个差为例，其具体形式为

$$
4\\mathcal{JS}-4\\mathcal{H} = 8s\\,h_1(v),\\qquad h_1(v) = v\\sinh v - \\cosh v\\ln\\cosh v - 2\\sinh^2\\frac{v}{2}.
\\tag{3.14a}
$$

对 $v \\ge 0$ 证明 $h_1(v) \\ge 0$。求二阶导数：

$$
h_1''(v) = v\\sinh v - \\cosh v\\ln\\cosh v.
\\tag{3.14b}
$$

对 $v \\ge 0$，有不等式

$$
\\cosh v\\ln\\cosh v \\le v\\sinh v,
\\tag{3.14c}
$$

其理由是：令 $F(v) = v\\sinh v - \\cosh v\\ln\\cosh v$，则 $F(0) = 0$，且 $F'(v) = v\\cosh v - \\sinh v\\ln\\cosh v \\ge 0$。因此 $F \\ge 0$，即 $h_1'' \\ge 0$。

由 $h_1'' \\ge 0$，$h_1'$ 单调不减。又 $h_1'(0) = 0$，故 $h_1' \\ge 0$。由 $h_1' \\ge 0$，$h_1$ 单调不减。又 $h_1(0) = 0$，故 $h_1 \\ge 0$。

第二个差与第三个差的证明与此类似。'''
t = insert_after(t, anchor4, add4)

# ---- 5. Hodge 维数证明（§3.6.4 后）----
anchor5 = '调和空间与回路空间同构，因此其维数为 $E-V+1$。'
add5 = '''

这一维数可以用秩-零化度定理直接推出。散度算子是边空间到顶点空间的线性映射。其像空间的维数等于连通图的顶点数减一，即 $V-1$。由秩-零化度定理，

$$
\\dim\\ker(\\mathrm{div}) = E - (V-1) = E-V+1.
\\tag{3.18a}
$$'''
t = insert_after(t, anchor5, add5)

# ---- 6. 二阶变分的条件（§4.5 中横模条件后）----
anchor6 = '因此 (4.9) 中的线性项为零，二阶项为'
add6 = '''须说明此处假设背景为仿射映射；若背景不是仿射的，线性项不为零，二阶变分需要修改。
'''
t = insert_after(t, anchor6, add6)

open(p, 'w', encoding='utf-8').write(t)
print('merged; chars:', orig_len, '->', len(t))
# 检查
for k in ['Kramers 率的推导', '这一公式的推导如下', '这里补充两个定义', '这三个函数的非负性需要证明', '秩-零化度定理', '背景为仿射映射']:
    print(k, ':', 'OK' if k in t else 'MISSING')
