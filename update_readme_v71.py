# -*- coding: utf-8 -*-
r"""更新 ICD/README.md 到 v7.1：版本、新增脚本、新陷阱、映射。"""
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

# A. 版本
rep('本仓库收录《信息约束动力学初探》（v7.0）的数值验证脚本、论文格式检查脚本与核对脚本。',
    '本仓库收录《信息约束动力学初探》（v7.1）的数值验证脚本、证明级审计脚本、论文格式检查脚本与核对脚本。', '版本(中)')
rep('for the paper *A Preliminary Study of Information-Constrained Dynamics* (v7.0).',
    'for the paper *A Preliminary Study of Information-Constrained Dynamics* (v7.1).', '版本(英)')
rep('本仓库是《信息约束动力学初探》（v7.0）的配套计算与核对脚本。',
    '本仓库是《信息约束动力学初探》（v7.1）的配套计算与核对脚本。', '版本(引用)')

# B. 快速开始：补 v7.1 审计脚本；修正“九项”
rep('python independent_verify.py        # 九项数值声称的独立重算',
    'python independent_verify.py        # 八项数值声称的独立重算\npython proof_audit1.py              # 证明级审计（四项链/定理4.6/定理6.1/细致平衡/谱作用量系数）\npython proof_audit2.py              # 证明级审计（细致平衡修正、24 势谱）\npython v71_selfaudit.py             # v7.1 跨节一致性 + 数值 + 格式审计',
    '快速开始')

# C. 目录：新增第七类
rep('    └── T2_flavour_holonomy_scan.py  和乐图案扫描（T2）\n```',
    '''    └── T2_flavour_holonomy_scan.py  和乐图案扫描（T2）

└── 七、v7.1 新增验证与审计（2026-12）
    ├── P1_spectral_action.py        P1：谱作用量同源（论文 §6.5.6，式 6.16f–h）
    ├── P1_normalization.py          P1：归一化口径（96π² / 48π²）核验
    ├── P1_cg_test.py                P1：c_g 测试（旧核矩路线，已作废留档）
    ├── P1_R1R2_*.py / P1_R5_*.py / P1_R7_*.py   P1：旧路线（已作废，留档）
    ├── P1_c0_psd_check.py           P1：核 PSD 与 c0 符号核对
    ├── UV_boundary_rg.py            UV：边界 RG 匹配（§9.4.10；100.9 / 69.6 两口径）
    ├── UV_truncation_control.py     UV：截断可控性（高阶项 ~1e-31）
    ├── A_uv_c4_scan.py / A_uv3_fdt.py / A_uv4_spectral_dim.py / uv_recheck.py   UV 早期检验
    ├── R2_24_Af.py                  24 势 → 未破缺群 → A_F（§9.4.7）
    ├── verify_cj3_container_fix.py  cj3：对称/非对称两种构造（对称 0.000，非对称 0.08）
    ├── proof_audit1.py / proof_audit2.py   证明级审计（第一批）
    ├── v71_selfaudit.py / v71_verify_final.py / v71_refcheck.py   v7.1 自洽审计
    ├── archive_v71.py               v7.1 归档
    └── v71_*.py                     v7.1 收口修补（一次性记录）
```''', '目录第七类')

# D. 核心脚本：补说明
rep('### `independent_verify.py`\n\n对论文中的九项数值声称做独立重算（不复用任何既有实现）。',
    '### `independent_verify.py`\n\n对论文中的八项数值声称做独立重算（不复用任何既有实现）。v7.1 修正了两处实现：稳态恒等式（联合分布 W 而非原始速率）、六个横模（$k_0=0$ 静模态、PASS 条件严格 6/6）；现 8/8 PASS。',
    'independent_verify 说明')
rep('### `verify_cj3_container.py`\n\nC-J3 自动机的 Myhill–Nerode 三态可分性；十二态容器三块划分的精确枚举（非对称环下 $0/86\\,526$）。',
    '### `verify_cj3_container.py`\n\nC-J3 自动机的 Myhill–Nerode 三态可分性；十二态容器三块划分的精确枚举。**注意**：原脚本只构造了对称环（其 0.000 是对称情形的正确结果；论文 §9.5 已注明对称情形存在精确三块 $\\{w_0\\}|\\{w_1,w_4\\}|\\{w_2,w_3\\}$）。论文构造是非对称环（$0.1\\times(0.6/0.4)$），其下无精确三块；对称/非对称两种构造见 `verify_cj3_container_fix.py`（对称 0.000、非对称 0.08）。',
    'cj3 说明')

# E. 路径：论文文件名
rep('文本文件 `信息约束动力学初探_论文_v7.0.md`', '文本文件 `信息约束动力学初探v7.1.md`', '路径(1)', )
t = t.replace('文本文件 `信息约束动力学初探_论文_v7.0.md`', '文本文件 `信息约束动力学初探v7.1.md`')
t = t.replace('信息约束动力学初探_论文_v7.0.md     ', '信息约束动力学初探v7.1.md         ')
t = t.replace('├── 信息约束动力学初探_论文_v7.0.md', '├── 信息约束动力学初探v7.1.md     ')
t = t.replace('└── 信息约束动力学初探_论文_v7.0.md', '└── 信息约束动力学初探v7.1.md     ')
t = t.replace('论文 v7.0 已无', '论文 v7.1 已无')
open(p, 'w', encoding='utf-8', newline='').write(t)
print('chars', n0, '->', len(t))
print('v7.0 remaining:', t.count('v7.0'))
