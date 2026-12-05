# -*- coding: utf-8 -*-
r"""批次 3 补充：修 §10.2 表格与 D.11。"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) 替换 §10.2 表格
i = t.find('| 全局编号 | 章节编号 | 内容 |')
j = t.find('此外，正文还有四项基础定理', i)
if i > 0 and j > i:
    new_tab = '''| 全局编号 | 章节编号 | 内容 | 本版状态 |
| :---: | :---: | :--- | :---: |
| 一 | 定理 2.5 | 因果态数等于慢模数加一 | 保留 |
| 二 | 定理 3.1 | 三项链（原四项链的末环撤回） | 修正 |
| 三 | 定理 3.3 | 稳态熵产生恒等式 | 保留（独立复算通过） |
| 四 | 定理 4.1 | 统计标架与洛伦兹号差 | 保留 |
| 五 | 定理 4.2 | 六个横模无鬼 | 修正（作用量取负号后成立） |
| 六 | 定理 4.3 | 场方程 | 保留 |
| 七 | 定理 4.4 | 质量谱 | 保留 |
| 八 | 定理 4.5 | 非阿贝尔曲率（给定复化） | 修正（对易子符号） |
| 九 | 定理 4.6 | 复结构 | 降级（推理不完整） |
| 十 | 定理 5.1 | 景观即环境梯度的恰当部分 | 保留（数值重算） |
| 十一 | 定理 6.1 | Hess 等于负 Fisher | 修正（符号） |
| 十二 | 定理 6.2 | 爱因斯坦-希尔伯特形式 | 降级（引用 Lovelock） |

'''
    t = t[:i] + new_tab + t[j:]
    print('§10.2 表格已替换')
else:
    print('未找到表格:', i, j)

# 2) D.11：搜所有含 partial_mu A_nu 的公式
for m in re.finditer(r'F_\{?\\mu\\nu\}? = ', t):
    seg = t[m.start():m.start()+120]
    print('D.11 候选:', repr(seg[:100]))

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
