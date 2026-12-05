# -*- coding: utf-8 -*-
r"""补齐重建中遗漏的补丁，并按验证结果修正。"""
import os, subprocess, sys

BASE = r"E:\LOGIC AI\_集成推导\信息约束动力学"
DST = os.path.join(BASE, "信息约束动力学初探_论文_v7.0.md")
py = sys.executable

def run(s):
    path = os.path.join(BASE, "ICD", s)
    r = subprocess.run([py, path], capture_output=True, text=True, encoding='utf-8')
    out = (r.stdout or "") + (r.stderr or "")
    print(f"== {s}: OK={out.count('[OK]')} MISS={out.count('[MISS]')}")
    for l in out.splitlines():
        if "[OK]" in l or "[MISS]" in l: print("   ", l.strip()[:100])

for s in ["restore_46.py", "fill_landscape_content.py", "fill_564.py",
          "fix_sec7_corpus.py", "fix_verification_findings.py"]:
    run(s)

t = open(DST, encoding='utf-8').read()
print("\n最终字符数:", len(t))
for k in ['定理 4.6','命题 4.6','命题 5.1','自相似亚稳层级','7.2534','精确可集总的三块划分','θ=ln 3']:
    print(f"  {k}: {t.count(k)}")
