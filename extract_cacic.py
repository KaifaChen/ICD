# -*- coding: utf-8 -*-
import re, html, os
p = r"C:\Users\yahzs\Downloads\[0902.2068] Moduli Spaces of Dirac Operators for Finite Spectral Triples.html"
print('exists', os.path.exists(p), 'size', os.path.getsize(p) if os.path.exists(p) else 0)
raw = open(p, encoding='utf-8', errors='ignore').read()
print('raw chars', len(raw))
# 去 script/style，再去标签
raw2 = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', raw)
txt = re.sub(r'(?s)<[^>]+>', ' ', raw2)
txt = html.unescape(txt)
txt = re.sub(r'[ \t]+', ' ', txt)
txt = re.sub(r'\n\s*\n+', '\n\n', txt)
out = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\cacic_fulltext.txt"
open(out, 'w', encoding='utf-8').write(txt)
print('text chars', len(txt), '->', out)
for kw in ['Chamseddine','bimodule','2_L','3^0','order one','M_F','Yukawa','multiplicity']:
    print(kw, txt.count(kw))
