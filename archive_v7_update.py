# -*- coding: utf-8 -*-
"""把工作版收入归档并生成新记录（含 SHA、字符数、新增内容与可复算脚本）。"""
import hashlib, shutil, os
src=r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md"
dst=r"E:\LOGIC AI\_集成推导\信息约束动力学\归档\信息约束动力学初探_论文_v7.0_更新_20261205.md"
shutil.copy2(src,dst)
raw=open(dst,'rb').read()
sha=hashlib.sha256(raw).hexdigest().upper()
t=open(dst,encoding='utf-8').read()
chars=len(t); lines=t.count('\n')+1
rec=r"E:\LOGIC AI\_集成推导\信息约束动力学\归档\更新归档记录_v7.0_20261205.md"
body=f"""# 更新归档记录（v7.0，2026-12-05 20:00）

| 项 | 值 |
|:--|:--|
| 文件 | `信息约束动力学初探_论文_v7.0_更新_20261205.md` |
| 字符数（LF 折算） | {chars:,} |
| 行数 | {lines:,} |
| SHA256 | `{sha}` |
| 依据 | 工作版 §9.4.7/§9.5 的新增内容（积几何、质量比与相位边界、16×16×5_H 重叠、J_CP 修正） |

## 新增/修正内容（相对旧定稿 0ff5…，104,620 字符）

1. §9.4.7 新增：积几何 (9.4a)、KO-dim 记账、质量比与相位边界、$16\\times16\\times5_H$ 重叠结果（$b$–$\\tau$ 统一、$y_b/y_t$）；
2. §9.5 补：质量比/相位的不可声称事项；
3. **修正**：$J_{{CP}}$ 稳健性表述（旧版"±52% 不稳健"为脚本错误；修正为夸克 $J_{{CP}}$ 稳健 ≤0.72%、轻子 $J_{{\\rm lep}}$ 不稳健但非独立观测量）；
4. **补注**：$m=7$ 旧说法的算术不自洽；容器图 $E=38$ 的构造说明（井内 10 + 相邻井完全二部 28）；
5. 新增 §9.4.9「费米子动力学：收口」（六层状态 + 最终账 + 四项稳健输出）；
6. 新增 §9.4.10「紫外标度的地位：字典与谱维度」（$k_{{\\rm UV}}\\ell_P$ 字典、$Q=2D$ 归一化、谱维度 UV 平凡 4 维、UV 线收口）；
7. §9.5 补：不声称有 UV 完成；
8. **P1 路线更新**：§6.5.4 新增谱作用量路线（6.16f–h）——两耦合是同一 trace 的 $a_2$/$a_4$，比值 $(f_2/f_4)\\Lambda^2 N_F/(4T)$，$\\Lambda\\sim6\\times10^{17}$ GeV；§1.3 的 no-go 表同步更新；
9. P1 白纸复核（`P1_白纸复核_v1.0.md`）§7：图/核路线作废、谱作用量路线结构性通过。

## 可复算脚本（`ICD/`）

- `T0_baseline.py`（12 质量输入/8 观测目标/31 分解）
- `A3_nogo.py`（谱机制跨度 no-go）
- `B1_phase_recheck.py`（$J_{{CP}}$/$J_{{\\rm lep}}$/$\delta$ 敏感性，修正版）
- `overlap_16_5H.py`（$16\\times16\\times5_H$ 内空间重叠）
- `A1_quick.py`、`A1_remain.py`（质量比机制四类 no-go）
- `paper_check.py`（格式收口：粗体/标签/配平）

## 状态

- 本文档为**更新归档**，不替代旧定稿记录（0ff5…，104,620 字符）；
- 引用本版时用上表 SHA256，勿混用旧记录。
"""
open(rec,'w',encoding='utf-8').write(body)
print('archived to',dst)
print('chars',chars,'lines',lines)
print('sha',sha)
print('record',rec)
