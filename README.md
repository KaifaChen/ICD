# ICD：信息约束动力学 — 计算与核对脚本

# Information-Constrained Dynamics (ICD): Computation and Verification Scripts

本仓库收录《信息约束动力学初探》（v7.1）的数值验证脚本、证明级审计脚本、论文格式检查脚本与核对脚本。

This repository contains the numerical verification scripts, formatting checks, and audit scripts for the paper *A Preliminary Study of Information-Constrained Dynamics* (v7.1).

---

## 快速开始 / Quick Start

依赖 / Requirements：

- Python 3.9 或更高（实测 3.12）
- numpy（唯一必需的第三方库）

```bash
pip install numpy
```

运行核心数值验证 / Run the core numerical verification：

```bash
python steady_identity_final.py     # 定理 3.3：稳态熵产生恒等式
python independent_verify.py        # 八项数值声称的独立重算
python proof_audit1.py              # 证明级审计（四项链/定理4.6/定理6.1/细致平衡/谱作用量系数）
python proof_audit2.py              # 证明级审计（细致平衡修正、24 势谱）
python v71_selfaudit.py             # v7.1 跨节一致性 + 数值 + 格式审计
python closure_verify.py            # 收口验证：结构、会计、公式、数值抽查
python consistency_audit.py         # 自洽检查：语言、引用、重复、会计
```

运行 H-Λ 标度律的检验 / Run the scale-law checks：

```bash
python hlambda_attack.py            # 第三容器 RMS 普适性、单参数拟合、K2
python error_compare.py             # 两参数 vs 单参数的误差比较
```

---

## 目录结构 / Repository Layout

脚本分五类。核心验证脚本可直接运行；修补脚本是一次性记录，不是独立工具。

```
ICD/
├── README.md                       本文件
├── LICENSE                         MIT
├── .gitignore
│
├── 一、核心数值验证
│   ├── steady_identity_final.py    稳态恒等式（定理 3.3）的最终独立验证
│   ├── independent_verify.py       九项数值声称的独立重算
│   ├── independent_verify_fix.py   其中两项的修正实现（平稳分布与无鬼判据）
│   ├── closure_verify.py           收口验证（结构/会计/引用/公式/数值）
│   ├── consistency_audit.py        自洽检查（粗体/交叉引用/重复/会计）
│   ├── strict_selfcheck.py         严格自检（编号、会计、数值口径）
│   ├── hlambda_attack.py           H-Λ 的第三容器检验、单参数拟合与 K2
│   ├── error_compare.py            两参数 vs 单参数的误差比较
│   ├── verify_cj3_container.py     C-J3 三态可分性与容器三块划分枚举
│   ├── corpus_necklace_check.py    四项链（Fisher–Hessian 型）与 Rao 反例
│   ├── verify_berry_4_6.py         定理 4.6 的环状族本征值与 Berry 曲率
│   ├── verify_berry_proj.py        Berry 曲率的投影子法（规范不变）
│   ├── check_gaps.py               四项链三个缺口（g1/g2/g3）的数值核验
│   ├── recompute_A7_A9.py          平稳分布与三块划分的精确重算
│   ├── review_check_1.py           评审意见的独立复核（第一批）
│   ├── review_check_2.py           评审意见的独立复核（第二批）
│   ├── verify_review1.py           评审意见的自核（两桥/附录 A/EW/定理 4.1）
│   ├── verify_review2.py           评审意见的自核（厄米性/二阶变分/旧句）
│   ├── verify_review_v701.py       v7.0-1 复核的三处错误的核对
│   ├── compute_ch5_numbers.py      第五章容器与三类驱动的数值
│   ├── compute_ch5_fix.py          同上（平稳分布求解修正版）
│   └── channel_capacity_*.py       通道容量检验
│
├── 二、格式与一致性检查
│   ├── check_inline.py             行内公式配平检查
│   ├── diagnose_formula.py         显示公式定界符检查
│   ├── audit_sections.py           全文小节公式/数值统计
│   ├── audit_step1_extract.py      全文可核对对象提取
│   ├── check_theorem_count.py      定理编号与核心定理清单核对
│   ├── four_questions.py           定理的"四问"核对
│   ├── check_citations.py          正文引用统计
│   ├── check_refs.py / check_refs2.py  参考文献与实际文档标题核对
│   ├── detect_corruption.py        反斜杠转义损坏检测
│   ├── final_check_v7.py           v7.0 终检（结构、公式、编号）
│   ├── status_snapshot.py          论文状态快照
│   └── scan_colloquial.py          口语/非正式表达扫描
│
├── 三、论文组装
│   ├── assemble_paper.py           论文组装（初版）
│   ├── assemble_v2.py              论文组装（v2）
│   ├── reassemble_final.py         论文组装（最终版）
│   ├── rebuild_v7.py               从 v6.0 重建 v7.0（补丁序列）
│   └── rebuild_finish.py           重建中遗漏补丁的补齐
│
├── 四、语料验证脚本（来自原始推导语料，保留原名）
│   ├── 核对_迹关系.py
│   ├── 验证_号差拉回_修正.py
│   ├── 三件重算_EOM4D_V0.py
│   ├── delta2S_判定_改正版.py
│   ├── 推导_三特征到m5_验证.py
│   ├── 核对_井数与holonomy通道.py
│   ├── F重做_v2_均匀驱动.py
│   ├── F_Berry曲率_正确构造.py
│   └── 攻两条_Lambda符号与F.py
│
├── 五、修补与更新脚本（一次性记录）
│   ├── fix_*.py                    格式/数值/正文修补（含评审两轮的修正）
│   ├── add_*.py                    定理陈述、AI 声明、文献、附录添加
│   ├── update_*.py                 参考文献与章节更新
│   ├── merge_*.py / fill_*.py      附录与章节并入
│   ├── restore_*.py                按语料恢复被误删的结论
│   ├── remove_*.py                 清除旧版本比较内容
│   ├── rewrite_*.py / apply_*.py   重写与裁决落实
│   └── formalize_language.py / language_polish.py  语言正式化
│
└── 六、味结构接口检验
    ├── icd_flavour_bridge_check.py  容器→味机桥的四重否证
    ├── icd_flavour_hodge_check.py   味结构 Hodge 分解核对
    ├── icd_v7_flavour_check.py      v7 味结构口径核对
    ├── T1_flavour_channel_audit.py  通道量锁定（T1）
    └── T2_flavour_holonomy_scan.py  和乐图案扫描（T2）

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
```

---

## 核心验证脚本 / Core Verification Scripts

### `steady_identity_final.py`

验证定理 3.3：$\Delta S=\sum_e J_e f_e=\sum_e J_e f_{h,e}$。

平稳分布取连续时间生成元 $Q=W-\mathrm{diag}(\text{行和})$ 的零空间解（$\pi Q=0$），而非转移矩阵 $P$ 的平稳向量。这是本仓库的关键约定，详见"已知陷阱"一节。

### `independent_verify.py`

对论文中的八项数值声称做独立重算（不复用任何既有实现）。v7.1 修正了两处实现：稳态恒等式（联合分布 W 而非原始速率）、六个横模（$k_0=0$ 静模态、PASS 条件严格 6/6）；现 8/8 PASS。

### `closure_verify.py`

收口验证：章节结构、会计（核心定理十一项、命题一项、基础四项）、式标签唯一性、公式配平、粗体计数，以及关键公式的数值抽查（三差、四项链序、三环本征值、临界耦合、两能标、$\mathrm{tr}\,Q^2$）。

### `hlambda_attack.py`

H-Λ 标度律的三项检验：① 固定驱动下 RMS 对容器尺寸的普适性（$N=16$ 到 $576$，漂移 $0.13\%$）；② 两能标所需的单参数 $\theta$；③ K2（加倍约定是否被排除）。

### `verify_cj3_container.py`

C-J3 自动机的 Myhill–Nerode 三态可分性；十二态容器三块划分的精确枚举。**注意**：原脚本只构造了对称环（其 0.000 是对称情形的正确结果；论文 §9.5 已注明对称情形存在精确三块 $\{w_0\}|\{w_1,w_4\}|\{w_2,w_3\}$）。论文构造是非对称环（$0.1\times(0.6/0.4)$），其下无精确三块；对称/非对称两种构造见 `verify_cj3_container_fix.py`（对称 0.000、非对称 0.08）。

### `P1_spectral_action.py`

P1 的谱作用量路线：$\mathrm{Tr}\,f(D^2/\Lambda^2)$ 的 $a_2/a_4$ 系数给出两耦合，比值 $(f_2/f_4)\Lambda^2N_F/(2T_g)$，观测要求 $\Lambda\approx4$–$7\times10^{17}$ GeV。

### `UV_boundary_rg.py`

UV 边界：$1/g_i^2\propto T_i$（$5/3:1:1$）的边界 + SM 一阶 RG，由 SU(2)/SU(3) 解出 $\Lambda\approx9.7\times10^{16}$ GeV；U(1) 预测 100.9（GUT 归一化）/ 69.6（等边界）。

### `R2_24_Af.py`

24 势 $(3,2)$ 真空的小群（12 维，$SU(3)\times SU(2)\times U(1)$）= $\mathcal A_F$ 规范群（12 维）；候选代数中 $\mathbb C\oplus\mathbb H\oplus M_3$ 最小。超荷嵌入未核。

### `proof_audit1.py` / `proof_audit2.py`

证明级审计（第一批）：四项链 $4s\,g_i$ 恒等式与 $g_i\ge0$、定理 4.6 环本征值、定理 6.1 Hess=−Fisher、细致平衡 $\varphi=\ln\pi$、谱作用量系数 $96\pi^2/48\pi^2$、24 势谱。

---

## 路径解析与移植 / Path Resolution

所有脚本已改为可移植的路径解析，不含硬编码的绝对路径。

每个脚本顶端有一段路径前导代码，它按以下顺序查找论文文件。论文文件有两个：v7.0 为冻结基线 `信息约束动力学初探_论文_v7.0.md`，v7.1 为收口版 `信息约束动力学初探v7.1.md`；旧脚本查前者，v7.1 审计脚本查后者：

1. 当前工作目录；
2. 脚本所在目录；
3. 脚本所在目录的父目录（论文与脚本的默认布局）；
4. 脚本所在目录的祖父目录。

找到论文后，以论文所在目录为基准目录解析其余文件。因此脚本在以下两种布局下都能运行：

```
布局一（默认）：                  布局二：
信息约束动力学/                    任意目录/
├── 信息约束动力学初探v7.1.md         ├── 信息约束动力学初探v7.1.md     
└── ICD/                              └── ICD/
    └── *.py                               └── *.py
```

若论文文件不在上述位置，可修改脚本前导代码中的 `_locate()` 函数。

`check_refs.py` 需要语料目录；若语料不存在，脚本会打印提示并跳过核对。可用环境变量 `ICD_CORPUS_ROOT` 指定语料根目录。

---

## 已知陷阱 / Known Pitfalls

核对过程中发现以下容易误判的实现陷阱，记录如下（陷阱一至三为早期发现，陷阱四至八为 v7.1 审计新增）。

### 陷阱一：平稳分布的口径

- 错误做法：取转移矩阵 $P=W/\text{行和}$ 的平稳向量；
- 正确做法：取连续时间生成元 $Q=W-\mathrm{diag}(\text{行和})$ 的零空间解，即 $\pi Q=0$。

用前者会使定理 3.3 的偏差虚增至 $0.28$，产生"定理失败"的误判。

### 陷阱二：无鬼判据的口径

- 错误做法：用平面波二阶变分 $S_2\propto\omega^2-k^2$ 的符号；
- 正确做法：用动能项系数，即横模的 $\eta$-模方 $-\frac{V_0}{2}\eta_{AB}\xi^A\xi^B$ 的符号。

无质量色散下平面波二阶变分为零或随模式变号，不能用作判据。

### 陷阱三：PowerShell 转义

Windows PowerShell 的双引号字符串会把 `$$`、`$变量`、`\v` 等展开，导致公式损坏。本仓库早期的部分脚本因此在论文中留下过损坏（已修复）。处理办法：所有含 LaTeX 的文本写入都用 Python 脚本文件完成，不用 PowerShell 内联字符串。

### 陷阱四：Berry 曲率与对易子范数

$\lVert FVert$ 与 $\lVert[A,A]Vert$ 是两个量：$m=5,k=2,arphi=0.4$ 时，$arepsilon=0$ 的 $\lVert FVert=15.35$ 而 $\lVert[A,A]Vert=3.6	imes10^{-7}$；$arepsilon=0.4$ 的 $\lVert FVert=0.295$ 而 $\lVert[A,A]Vert=1.59	imes10^{-2}$。误把 $\lVert[A,A]Vert$ 当作 $\lVert FVert$ 会得出"对易子项为主"的反向结论（实际是阿贝尔部分主导，对易子为 1–5% 小修正）。`verify_berry_4_6.py` 的 B 表把两列分开列出。

### 陷阱五：Witten 分级迹

$L_{Q_5}=H(2N)H$ 与 $2N$ **只是相似、不相等**。因此 $e^{-tL}=He^{-2tN}H$，分级迹
$$\mathrm{Tr}\,(-1)^N e^{-tL_{Q_5}}=\mathrm{Tr}\bigl(H(-1)^NH\,e^{-2tN}\bigr)=0$$
对一切 $t$ 为零（$H(-1)^NH=X^{\otimes5}$ 在 Fock 基下对角为零；等价地 $e^{-tL}$ 对角元为常数、顶点传递）。$(1-e^{-2t})^5=\sum_k\binom{5}{k}(-1)^ke^{-2tk}$ 是 $\mathrm{Tr}\,((-1)^Ne^{-2tN})$ 的展开，**不是**本迹。

### 陷阱六：24 势的 2+2+1 值

固定 $\mathrm{Tr}\,\Phi^2=1$：$(3,2)$ 给 $0.2333$，$(2,2,1)$ 给 $0.2500$（不是 $0.2404$），$(4,1)$ 给 $0.6500$。$0.2333<0.25<0.65$，$(3,2)$ 的全局最小性不受影响。

### 陷阱七：cj3 的对称/非对称构造

对称环（井间 $0.1/0.1$）**存在**精确三块划分 $\{w_0\}|\{w_1,w_4\}|\{w_2,w_3\}$（偏差 0.000）；论文的非对称构造（$0.1\times(0.6/0.4)$）**不存在**（最小偏差 0.08）。原 `verify_cj3_container.py` 只构造了对称环，其 0.000 是对称情形的正确结果、不是 bug；用 `verify_cj3_container_fix.py` 两种都测。另：原脚本的平稳分布有负分量，不可作为可信检验。

### 陷阱八：D.4 的解析值与差分值

$|-2\mathrm{Im}\,Q_{\theta\varphi}-F_{\theta\varphi}|$ 的解析值为 $5.6\times10^{-17}$；有限差分复算给 $6.2\times10^{-12}$，后者是步长误差，不是关系本身的偏差。

---

## 随机种子 / Random Seeds

为保证可复现，核心脚本使用固定随机种子：

| 脚本 | 种子 |
| :--- | :---: |
| `independent_verify.py` | 20261205 |
| `steady_identity_final.py` | 7 |
| `hlambda_attack.py` | 0 |
| `corpus_necklace_check.py` | 1 |

---

## 与论文的对应 / Mapping to the Paper

| 论文章节 | 相关脚本 |
| :--- | :--- |
| 第二章（形成定理） | `check_theorem_count.py`、`four_questions.py` |
| 第三章（结构运动学） | `independent_verify.py`、`steady_identity_final.py`、`corpus_necklace_check.py`、`check_gaps.py` |
| 第四章（场的动力学） | `验证_号差拉回_修正.py`、`三件重算_EOM4D_V0.py`、`delta2S_判定_改正版.py`、`verify_berry_4_6.py` |
| 第五章（景观与内容） | `compute_ch5_numbers.py`、`compute_ch5_fix.py`、`verify_cj3_container.py`、`icd_flavour_*.py` |
| 第六章（两支） | `F重做_v2_均匀驱动.py`、`verify_berry_proj.py` |
| 第七章（标度律） | `hlambda_attack.py`、`error_compare.py` |
| 第八章（验证） | `closure_verify.py`、`consistency_audit.py`、`final_check_v7.py` |
| 第九章（讨论） | `攻两条_Lambda符号与F.py`（历史实现，含已知缺陷） |
| §6.5.6（两耦合 P1） | `P1_spectral_action.py`、`P1_normalization.py` |
| §9.4.7（A_F） | `R2_24_Af.py` |
| §9.4.10（UV） | `UV_boundary_rg.py`、`UV_truncation_control.py` |
| §9.5（自查） | `v71_selfaudit.py`、`proof_audit1.py`、`proof_audit2.py` |

---

## 说明 / Notes

- 修补脚本（`fix_*.py`、`add_*.py`、`update_*.py`、`merge_*.py`、`restore_*.py`、`remove_*.py`、`rewrite_*.py`、`apply_*.py`、`fill_*.py`）记录了论文的修订过程，保留供审阅，不是独立工具。
- 文件名含中文的脚本来自原始推导语料，保留原名以便与语料对应。
- `F_Berry曲率_正确构造.py` 与 `攻两条_Lambda符号与F.py` 是历史实现，包含已记录的缺陷。复现结论时应使用 `F重做_v2_均匀驱动.py` 与 `independent_verify.py`。
- 论文 v7.1 已无"附录 B 修订记录"一节；修订过程记录在论文之外的独立文档中。

---

## 许可证 / License

本仓库采用 MIT 许可证，详见 [LICENSE](LICENSE)。

This repository is licensed under the MIT License. See [LICENSE](LICENSE).

## 版本控制配置 / Git Configuration

仓库包含 `.gitignore`，排除了 `__pycache__`、虚拟环境、编辑器配置与运行输出等文件。

## 引用 / Citation

本仓库是《信息约束动力学初探》（v7.1）的配套计算与核对脚本。

论文尚未上传到公开平台；上传后将在此补充引用信息。

当前可用的公开记录是论文参考文献 [1] 所列的基础文档：

> Information-Constrained Physical Systems: Conditional Formation. Zenodo: https://zenodo.org/records/24564363

注意：该 Zenodo 记录是基础文档（论文的参考文献 [1]），不是本仓库所配套的论文本身。
