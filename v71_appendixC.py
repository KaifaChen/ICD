# -*- coding: utf-8 -*-
r"""附录 C 扩展：加入 v7.1 新增验证/审计脚本（C.10–C.15）；代码可用性加一句指针。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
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

# 1) 附录 C：在 C.9 后追加 v7.1 条目
old_c9 = 'C.9 宇宙学常数符号的历史实现，含已知缺陷。'
new_c9 = old_c9 + '''

C.10 谱作用量同源（P1，§6.5.6）：$\\mathrm{Tr}\\,f(D^2/\\Lambda^2)$ 的 $a_2/a_4$ 系数给出两耦合，比值 $(f_2/f_4)\\Lambda^2N_F/(2T_g)$；脚本 `P1_spectral_action.py`、`P1_normalization.py`。

C.11 UV 边界与截断（§9.4.10）：$1/g_i^2\\propto T_i$ 的边界加 SM 一阶 RG，由 SU(2)/SU(3) 解出 $\\Lambda\\approx9.7\\times10^{16}$ GeV；U(1) 预测 100.9（GUT 归一化）与 69.6（等边界）两口径；截断可控性（高阶项 $\\sim10^{-31}$）。脚本 `UV_boundary_rg.py`、`UV_truncation_control.py`。

C.12 24 势 → $\\mathcal A_F$（§9.4.7）：$(3,2)$ 真空小群维数 12（$SU(3)\\times SU(2)\\times U(1)$），$\\mathcal A_F$ 规范群维数 12，候选代数中 $\\mathbb C\\oplus\\mathbb H\\oplus M_3$ 最小；超荷嵌入未核。脚本 `R2_24_Af.py`。

C.13 cj3 的对称/非对称构造（§8.1.6）：对称环存在精确三块划分（0.000），论文的非对称构造不存在（0.08）。脚本 `verify_cj3_container_fix.py`。

C.14 证明级审计（第一批）：四项链 $4s\\,g_i$ 恒等式与 $g_i\\ge0$、定理 4.6 环本征值、定理 6.1 Hess=$-$Fisher、细致平衡 $\\varphi=\\ln\\pi$、谱作用量系数、24 势谱。脚本 `proof_audit1.py`、`proof_audit2.py`。

C.15 v7.1 自洽审计：跨节一致性、关键数值、引用、格式。脚本 `v71_selfaudit.py`、`v71_verify_final.py`。
'''
rep(old_c9, new_c9, '附录C 追加')

# 2) 代码可用性：一句指针
rep('本文的数值验证脚本、论文组装脚本与核对脚本全部公开，地址为：\n\nhttps://github.com/KaifaChen/ICD',
    '本文的数值验证脚本、论文组装脚本与核对脚本全部公开，地址为：\n\nhttps://github.com/KaifaChen/ICD\n\nv7.1 新增的验证与审计脚本列于附录 C.10–C.15，仓库 README 有对应条目与运行命令。',
    '代码可用性指针')

open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
