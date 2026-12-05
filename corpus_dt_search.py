# -*- coding: utf-8 -*-
import os, re
roots = [r"E:\LOGIC AI\_集成推导", r"E:\LOGIC AI\逻辑理论的三维形式体系\逻辑与物理四部曲"]
pats = ["三重态","双重态","双态","doublet","triplet","45_H","45H","Georgi","Jarlskog","质子衰变","彩色三重态","色三重态","DT分裂","双-三","2+3","3+2"]
out = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\corpus_dt_search.txt"
lines=[]
for root in roots:
    for dirpath, dirnames, filenames in os.walk(root):
        # 跳过 .git / __pycache__
        dirnames[:] = [d for d in dirnames if d not in ('.git','__pycache__')]
        for fn in filenames:
            if not fn.endswith(('.md','.txt')): continue
            p=os.path.join(dirpath,fn)
            try:
                t=open(p,encoding='utf-8',errors='ignore').read()
            except Exception:
                continue
            for i,line in enumerate(t.split('\n'),1):
                for pat in pats:
                    if pat in line:
                        lines.append(f"{p}:{i}: [{pat}] {line.strip()[:200]}")
                        break
with open(out,'w',encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('matches',len(lines),'->',out)
