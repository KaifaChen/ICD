# -*- coding: utf-8 -*-
r"""TOE 清单：O2 降级、记分更新到 2.5/7。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\TOE问题清单与剩余机会_v1.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(a, b):
    global t
    if a in t:
        t = t.replace(a, b, 1); print('  [OK]', a[:30].replace('\n',' '))
    else:
        print('  [MISS]', a[:30].replace('\n',' '))

rep('| 2 | 费米子与手征 | **部分解决**（语料 `P2_P5_群与手征_判定`、`结果_NCG公理检验`、`R_no_go_ledger`）：内部 $\\mathbf{16}$ 复表示 ✓、群 $PU(5)$ 三源 ✓、表示层手征（4D Weyl$\\times\\mathbf{16}$）✓、手征剩余一个数（$U(1)$ 混合角）✓；NCG 机器封存（0/101 公理检验；型-A 定理） | ① 4D 自旋结构接口（两副本 $\\mathbb Z_2$，1–2 周）；② $U(1)$ 混合角已由味结构关系 C 给出（$\\theta_W=\\arctan(\\sin^2\\theta_{23})$，$0.099\\%$）；③ 前公理化 SO(10)（1 周） | 见右 | 低–中 | **有路线（部分解决）** |',
'| 2 | 费米子与手征 | **△ 分层**（语料 `P2_P5_群与手征_判定` 等）：**内容 ✓**（$\\mathbf{16}$ 复表示、超荷逐项、4D Weyl$\\times\\mathbf{16}\\Rightarrow$手征）；**群 ✓**（$PU(5)$ 三源；SM 子群仍需 $3+2$）；**缺动力学**（Dirac/质量/Yukawa）；**4D 自旋结构开放**；NCG 机器封存（0/101；型-A） | ① 4D 自旋结构接口（条件，不是导出；1–2 周）；② ~~$\\theta_W$ 关系~~**已判巧合**（三关：传递误差 $5.9\\%$、arctan 无推导）；③ 前公理化 SO(10)（1 天查同构） | 见右 | 低 | **△（内容✓、动力学/自旋结构开放）** |')

# TOE-adjacent 段更新
rep('| ① 单一原理 | **缺**（种子 B no-go） |',
    '| ① 单一原理 | **缺**（种子 B no-go） |\n| ② 一个非拟合预言 | 味结构 $\\delta_{CP}\\approx\\pi$（属味结构论文）；**O2 已判巧合，不计** |')

open(p, 'w', encoding='utf-8').write(t)
print('完成;', n0, '->', len(t))
