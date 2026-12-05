# -*- coding: utf-8 -*-
r"""重建 v7.0：从 v6.0 拷贝，按顺序重跑本会话的全部补丁脚本。
   1) 先把截断的 v7.0 备份为 v7.0_truncated.md；
   2) v6.0 → v7.0；
   3) 顺序执行补丁脚本；
   4) 报告每步 OK/MISS 数。
"""
import os, shutil, subprocess, sys

BASE = r"E:\LOGIC AI\_集成推导\信息约束动力学"
SRC = os.path.join(BASE, "信息约束动力学初探_论文_v6.0.md")
DST = os.path.join(BASE, "信息约束动力学初探_论文_v7.0.md")
TRUNC = os.path.join(BASE, "信息约束动力学初探_论文_v7.0_truncated.md")

# 1) 备份截断文件
if os.path.exists(DST) and not os.path.exists(TRUNC):
    shutil.copy2(DST, TRUNC)
    print("截断文件已备份:", TRUNC)

# 2) v6.0 → v7.0
shutil.copy2(SRC, DST)
print("已从 v6.0 拷贝; 起始字符数:", len(open(DST, encoding='utf-8').read()))

# 3) 补丁顺序
scripts = [
    "fix_batch1.py", "fix_batch2.py", "fix_batch3.py", "fix_batch3b.py", "fix_batch3c.py",
    "fix_batch4.py", "fix_batch5.py", "fix_batch6.py", "fix_batch7.py",
    "restore_necklace.py", "restore_bridges.py", "fill_missing.py", "fix_E13.py",
    "fix_selfcheck.py", "clean_old_language.py", "fix_tree_line.py",
    "restore_Aprime.py", "fill_flavor_formal.py", "fix_fisher_residue.py",
    "fix_652.py", "fix_sec7_corpus.py", "fix_flavor_corpus.py", "unify_flavor.py",
    "add_baizhi_appendix.py", "move_appendixJ.py", "rewrite_E3.py",
    "fix_six_links.py", "fill_scale_law.py", "fix_count.py",
]
py = sys.executable
for s in scripts:
    path = os.path.join(BASE, "ICD", s)
    if not os.path.exists(path):
        print(f"[SKIP] {s} 不存在"); continue
    r = subprocess.run([py, path], capture_output=True, text=True, encoding='utf-8')
    out = (r.stdout or "") + (r.stderr or "")
    ok = out.count("[OK]"); miss = out.count("[MISS]")
    detail = ""
    if miss:
        detail = " | " + "; ".join(l.strip() for l in out.splitlines() if "[MISS]" in l)[:200]
    print(f"{s:32s} OK={ok:2d} MISS={miss}{detail}")
print("完成。最终字符数:", len(open(DST, encoding='utf-8').read()))
