# -*- coding: utf-8 -*-
r"""重写 §0 全景逻辑树，使其匹配 v7.1 论文；并修正树中的"味景"→"味机"。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
n0 = len(t)

head = '# 0 全景逻辑树（The Master Logic Tree）'
i = t.find(head)
assert i >= 0
b1 = t.find('```', i)          # 开代码块
b2 = t.find('```', b1 + 3)     # 关代码块
assert b1 > 0 and b2 > b1
old_block = t[b1:b2 + 3]

new_block = r'''```
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║           ICD 全景逻辑树  (The Master Logic Tree)                            ║
║           信息约束动力学：自上而下的建构逻辑                                  ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

  L0  原语 (Primitives)
      H (保守能量)    F (环境梯度)    T (温度刻度；D_0 = γk_BT 导出)

  L1  形成定理 (Formation Theorem)                  [定理 2.1 / 2.2 / 2.4]
      景观(+D_0=γk_BT) → 有限图 → 回路+EP → 慢模 → 有限因子
      → CI + 平稳 + 有限 + ΔS>0

  L2  结构运动学 (Structural Kinematics)            [定理 2.5 / 3.1]
      2.1 变量：四泛函 {H, I, ΔS, A}
      2.2 四项链（逐边）：4JS_e ≤ 4H_e ≤ ΔS_e ≤ ½F_{H,e}
      2.3 分解：Hodge  f = dφ + f_h
      2.4 稳态恒等式：ΔS = Σ J_e f_{h,e}
      2.5 六件套：A<1 / CI / NESS / 约束 / 亚稳态 / 慢模

  L2.5  景观 (Landscape)                            [命题 5.1]
      f = dφ + f_h  →  景观 = φ = V(W)  →  井 = φ 的局部极小

  L2.6  内容结构 (Content Structure)                [定理 4.6；条件 P1]
      容器 5 井 → 5 因果态（精确可集总 + 谱隙）→ ℂ⁵（定理 4.6）→ 16/24
      味机 3 状态 → 3 世代

  L3  π 场动力学 (π-Field Dynamics)                 [定理 4.1 / 4.2 / 4.3 / 4.4]
      反厄米生成元 → 载体 T^anti (dim = m(m−1)/2 = 10)
      S = ∫d⁴x √(−g) V(W) → 6 横模无鬼 → EOM → 质量谱 m² = ∂²V/V

  L3.5  MSR 路径积分 (Stochastic Map)
      S_MSR = ∫dt [ρ̂ᵀ(∂ₜρ − Lρ) − ½ρ̂ᵀQρ̂]
      K_eff = (Lᵀ+iν)Q⁻¹(L−iν)（Schur 消去，Q>0）

  L4  收敛与分岔 (Convergence and Bifurcation)
      EH 引力：Fisher = −Hess F → 度规；号差 (−,+,+,+)；Lovelock     [定理 4.1/6.1/6.2]
      YM 规范：X = ∮f_h → 16/24 (given ℂ⁵) → 非阿贝尔曲率 (given 复结构)
                                                                    [定理 4.5/4.6/6.2]

  L4.5  两耦合合流（P1）                             [§6.5.6；式 6.16f–i]
      两耦合是同一个 Tr f(D²/Λ²) 的 a₂ 与 a₄ 系数：
      1/(16πG) = f₂Λ²N_F/(96π²)，1/g² = f₄T_g/(48π²)
      比值 = (f₂/f₄)Λ²N_F/(2T_g)；观测要求 Λ ≈ 4–7×10¹⁷ GeV；f₂/f₄ 为输入
      （核矩/图路线 no-go；图核与连续核函数形式不匹配）

  L4.6  费米子动力学（CCM 对接）                     [§9.4.7；条件]
      积几何 D = D_M⊗1 + γ_M⊗D_F；16 内容 = 1+10+5̄；
      扇区 Yukawa（b–τ 统一、y_b/y_t 量级）；δ_CP≈π；
      三代质量比无框架内来源（输入）；Majorana 相位 no-go

  L5  定标 (Scale)                                  [假设：H-Λ 律]
      ln(M_P/μ) = √(Σ_e arcsin²χ_e)
      μ_GUT = 8.641×10¹⁵ GeV (−13.6%)，μ_EW = 253.81 GeV (+3.1%)

  L6  完整性核算 (Accounting)
      11 核心定理 + 4 基础定理 + 命题 5.1 + 1 假设
      真输入两项 + 条件输入清单（§10.2）；开放问题两项（Λ 符号/量级）
      不可声称事项：§9.5 逐条列出
      UV：Λ 已定位（§9.4.10；截断受控、谱维度 4）；非阿贝尔：条件链（式 9.4e）
```'''

t = t[:b1] + new_block + t[b2 + 3:]
# 树内"味景"修正
t = t.replace('味景：3 井 → 3 世代', '味机 3 状态 → 3 世代')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('tree replaced; chars', n0, '->', len(t))
print('味景 remaining:', t.count('味景'))
