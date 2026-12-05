# -*- coding: utf-8 -*-
import os
roots = [r"E:\LOGIC AI\_集成推导", r"E:\LOGIC AI\逻辑理论的三维形式体系\逻辑与物理四部曲"]
pats = ["三阶","三点","cubic","3-point","三点函数","内涨落","inner fluctuation","Yukawa 顶点","三次耦合","三次项",
        "第六模","第 6 模","Higgs 模","Fock","非线性 MSR","三阶核","epsilon 收缩","收缩"]
out = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\corpus_cubic_search.txt"
lines=[]
for root in roots:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ('.git','__pycache__')]
        for fn in filenames:
            if not fn.endswith(('.md','.txt')): continue
            if fn == 'session_transcript.txt': continue
            p=os.path.join(dirpath,fn)
            try: t=open(p,encoding='utf-8',errors='ignore').read()
            except Exception: continue
            for i,line in enumerate(t.split('\n'),1):
                for pat in pats:
                    if pat in line:
                        lines.append(f"{p}:{i}: [{pat}] {line.strip()[:260]}")
                        break
with open(out,'w',encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('matches',len(lines),'->',out)
