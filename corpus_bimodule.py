# -*- coding: utf-8 -*-
import os
roots=[r"E:\LOGIC AI\_集成推导", r"E:\LOGIC AI\逻辑理论的三维形式体系"]
pats=["M_6","M_2","A_LR","bimodule","双模","2_L","3^0","E = ","mathcal E"]
out=r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\corpus_bimodule.txt"
lines=[]
for root in roots:
    for dp,dn,fn in os.walk(root):
        dn[:]=[d for d in dn if d not in ('.git','__pycache__')]
        for f in fn:
            if not f.endswith(('.md','.txt')): continue
            if 'session_transcript' in f or 'corpus_' in f: continue
            p=os.path.join(dp,f)
            try: t=open(p,encoding='utf-8',errors='ignore').read()
            except: continue
            for i,line in enumerate(t.split('\n'),1):
                for pat in pats:
                    if pat in line:
                        lines.append(f"{p}:{i}: [{pat}] {line.strip()[:240]}")
                        break
open(out,'w',encoding='utf-8').write('\n'.join(lines))
print('matches',len(lines),'->',out)
