# -*- coding: utf-8 -*-
r"""README 收尾：路径说明、新陷阱（四-八）、映射行、核心脚本条目。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\README.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)
def rep(old, new, label):
    global t
    c = t.count(old)
    if c != 1:
        print(f'[SKIP] {label}: count={c}')
        return
    t = t.replace(old, new)
    print(f'[OK] {label}')

# 1) 路径说明：两个论文文件
rep('每个脚本顶端有一段路径前导代码，它按以下顺序查找论文文件 `信息约束动力学初探_论文_v7.0.md`：',
    '每个脚本顶端有一段路径前导代码，它按以下顺序查找论文文件。论文文件有两个：v7.0 为冻结基线 `信息约束动力学初探_论文_v7.0.md`，v7.1 为收口版 `信息约束动力学初探v7.1.md`；旧脚本查前者，v7.1 审计脚本查后者：',
    '路径说明')

# 2) 陷阱：改数量 + 追加四到八
rep('核对过程中发现三个容易误判的实现陷阱，记录如下。',
    '核对过程中发现以下容易误判的实现陷阱，记录如下（陷阱一至三为早期发现，陷阱四至八为 v7.1 审计新增）。',
    '陷阱数量')
old3 = '处理办法：所有含 LaTeX 的文本写入都用 Python 脚本文件完成，不用 PowerShell 内联字符串。'
new3 = old3 + '''

### 陷阱四：Berry 曲率与对易子范数

$\lVert F\rVert$ 与 $\lVert[A,A]\rVert$ 是两个量：$m=5,k=2,\varphi=0.4$ 时，$\varepsilon=0$ 的 $\lVert F\rVert=15.35$ 而 $\lVert[A,A]\rVert=3.6\times10^{-7}$；$\varepsilon=0.4$ 的 $\lVert F\rVert=0.295$ 而 $\lVert[A,A]\rVert=1.59\times10^{-2}$。误把 $\lVert[A,A]\rVert$ 当作 $\lVert F\rVert$ 会得出"对易子项为主"的反向结论（实际是阿贝尔部分主导，对易子为 1–5% 小修正）。`verify_berry_4_6.py` 的 B 表把两列分开列出。

### 陷阱五：Witten 分级迹

$L_{Q_5}=H(2N)H$ 与 $2N$ **只是相似、不相等**。因此 $e^{-tL}=He^{-2tN}H$，分级迹
$$\\mathrm{Tr}\\,(-1)^N e^{-tL_{Q_5}}=\\mathrm{Tr}\\bigl(H(-1)^NH\\,e^{-2tN}\\bigr)=0$$
对一切 $t$ 为零（$H(-1)^NH=X^{\\otimes5}$ 在 Fock 基下对角为零；等价地 $e^{-tL}$ 对角元为常数、顶点传递）。$(1-e^{-2t})^5=\\sum_k\\binom{5}{k}(-1)^ke^{-2tk}$ 是 $\\mathrm{Tr}\\,((-1)^Ne^{-2tN})$ 的展开，**不是**本迹。

### 陷阱六：24 势的 2+2+1 值

固定 $\\mathrm{Tr}\\,\\Phi^2=1$：$(3,2)$ 给 $0.2333$，$(2,2,1)$ 给 $0.2500$（不是 $0.2404$），$(4,1)$ 给 $0.6500$。$0.2333<0.25<0.65$，$(3,2)$ 的全局最小性不受影响。

### 陷阱七：cj3 的对称/非对称构造

对称环（井间 $0.1/0.1$）**存在**精确三块划分 $\\{w_0\\}|\\{w_1,w_4\\}|\\{w_2,w_3\\}$（偏差 0.000）；论文的非对称构造（$0.1\\times(0.6/0.4)$）**不存在**（最小偏差 0.08）。原 `verify_cj3_container.py` 只构造了对称环，其 0.000 是对称情形的正确结果、不是 bug；用 `verify_cj3_container_fix.py` 两种都测。另：原脚本的平稳分布有负分量，不可作为可信检验。

### 陷阱八：D.4 的解析值与差分值

$|-2\\mathrm{Im}\\,Q_{\\theta\\varphi}-F_{\\theta\\varphi}|$ 的解析值为 $5.6\\times10^{-17}$；有限差分复算给 $6.2\\times10^{-12}$，后者是步长误差，不是关系本身的偏差。'''
rep(old3, new3, '陷阱四-八')

# 3) 映射表：追加 v7.1 行
rep('| 第九章（讨论） | `攻两条_Lambda符号与F.py`（历史实现，含已知缺陷） |',
    '| 第九章（讨论） | `攻两条_Lambda符号与F.py`（历史实现，含已知缺陷） |\n| §6.5.6（两耦合 P1） | `P1_spectral_action.py`、`P1_normalization.py` |\n| §9.4.7（A_F） | `R2_24_Af.py` |\n| §9.4.10（UV） | `UV_boundary_rg.py`、`UV_truncation_control.py` |\n| §9.5（自查） | `v71_selfaudit.py`、`proof_audit1.py`、`proof_audit2.py` |',
    '映射追加')

# 4) 核心脚本条目：追加
rep('### `verify_cj3_container.py`\n\nC-J3 自动机的 Myhill–Nerode 三态可分性；十二态容器三块划分的精确枚举。**注意**：原脚本只构造了对称环（其 0.000 是对称情形的正确结果；论文 §9.5 已注明对称情形存在精确三块 $\\{w_0\\}|\\{w_1,w_4\\}|\\{w_2,w_3\\}$）。论文构造是非对称环（$0.1\\times(0.6/0.4)$），其下无精确三块；对称/非对称两种构造见 `verify_cj3_container_fix.py`（对称 0.000、非对称 0.08）。',
    '''### `verify_cj3_container.py`

C-J3 自动机的 Myhill–Nerode 三态可分性；十二态容器三块划分的精确枚举。**注意**：原脚本只构造了对称环（其 0.000 是对称情形的正确结果；论文 §9.5 已注明对称情形存在精确三块 $\\{w_0\\}|\\{w_1,w_4\\}|\\{w_2,w_3\\}$）。论文构造是非对称环（$0.1\\times(0.6/0.4)$），其下无精确三块；对称/非对称两种构造见 `verify_cj3_container_fix.py`（对称 0.000、非对称 0.08）。

### `P1_spectral_action.py`

P1 的谱作用量路线：$\\mathrm{Tr}\\,f(D^2/\\Lambda^2)$ 的 $a_2/a_4$ 系数给出两耦合，比值 $(f_2/f_4)\\Lambda^2N_F/(2T_g)$，观测要求 $\\Lambda\\approx4$–$7\\times10^{17}$ GeV。

### `UV_boundary_rg.py`

UV 边界：$1/g_i^2\\propto T_i$（$5/3:1:1$）的边界 + SM 一阶 RG，由 SU(2)/SU(3) 解出 $\\Lambda\\approx9.7\\times10^{16}$ GeV；U(1) 预测 100.9（GUT 归一化）/ 69.6（等边界）。

### `R2_24_Af.py`

24 势 $(3,2)$ 真空的小群（12 维，$SU(3)\\times SU(2)\\times U(1)$）= $\\mathcal A_F$ 规范群（12 维）；候选代数中 $\\mathbb C\\oplus\\mathbb H\\oplus M_3$ 最小。超荷嵌入未核。

### `proof_audit1.py` / `proof_audit2.py`

证明级审计（第一批）：四项链 $4s\\,g_i$ 恒等式与 $g_i\\ge0$、定理 4.6 环本征值、定理 6.1 Hess=−Fisher、细致平衡 $\\varphi=\\ln\\pi$、谱作用量系数 $96\\pi^2/48\\pi^2$、24 势谱。''',
    '核心脚本章节')

open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
