# -*- coding: utf-8 -*-
import os
roots=[r"E:\LOGIC AI\_集成推导"]
pats=["质量比","奇异值","CKM","PMNS","Majorana","相位","质量矩阵","Yukawa","三代","flavor","味"]
out=r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\corpus_mass_phase.txt"
lines=[]
for root in roots:
    for dp,dn,fn in os.walk(root):
        dn[:]=[d for d in dn if d not in ('.git','__pycache__','冻结','backup')]
        for f in fn:
            if not f.endswith(('.md','.txt')): continue
            if 'session_transcript' in f or 'corpus_' in f: continue
            p=os.path.join(dp,f)
            try: t=open(p,encoding='utf-8',errors='ignore').read()
            except: continue
            for i,line in enumerate(t.split('\n'),1):
                hits=[pat for pat in pats if pat in line]
                if len(hits)>=2:
                    lines.append(f"{p}:{i}: [{','.join(hits)}] {line.strip()[:260]}")
open(out,'w',encoding='utf-8').write('\n'.join(lines))
print('matches',len(lines),'->',out)
