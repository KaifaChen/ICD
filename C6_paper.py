# -*- coding: utf-8 -*-
r"""C6：24 势质量谱写入 §5.5.3。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
old = '"$3+2$"这一劈裂与五井的关系是：五井的占据数 $\\mathbb C^5$ 按 $3+2$ 分解时，$3$ 为色、$2$ 为弱；破缺方向 $\\langle\\Phi\\rangle\\propto\\mathrm{diag}(2,2,2,-3,-3)$ 的稳定子恰是 $SU(3)\\times SU(2)\\times U(1)$，破缺的生成元数是 $24-12=12$（$X,Y$ 玻色子）。'
new = old + '''

质量谱（标准 GG 关系）。 在 $(3,2)$ 真空处展开势，给出规范玻色子与标量的质量（取 $\\mathrm{Tr}\\,\\Phi^2=v^2$ 的归一化）：

$$
m_X^2=\\frac56\\,g^2v^2\\quad(12\\ \\text{个}),\\qquad
m^2(8,1)=\\frac16 b v^2,\\qquad
m^2(1,3)=\\frac23 b v^2,\\qquad
m^2(1,1)=a v^2+\\frac{7}{15}b v^2.
\\tag{5.12b}
$$

另有 12 个 Goldstone 模被 $X,Y$ 吃掉。数值核验（$v=1$）：$m_X^2=5/6$（$g=1$）✓；$a=0.1,b=0.5$ 时标量谱为 $8\\times0.0833$、$3\\times0.3333$、$1\\times0.3333$，与上式一致。这些关系是 Georgi–Glashow 机制的标准结果；$m^2,a,b$ 仍是输入，因此本文把它标注为条件推导——它把"$3+2$ 劈裂"与规范玻色子质量联系起来，但不预言耦合或标量质量的具体数值。'''
print('锚:', old in t)
t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
