# -*- coding: utf-8 -*-
r"""v7.1 最终复核 v2（Witten 修正后）。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
print('chars', len(t))
must = {
 '逐边求和并不给出全局链': 1, '逐边量按这一顺序排列': 1,
 'Hellinger 型，不是条件熵的逐边分解': 1, '定理 2.5（条件陈述）': 1,
 '谱聚类只给近似簇': 1, '有限差分复算给': 1,
 '群结构已完成核验': 1, '超荷嵌入待核': 1, 'verify_cj3_container_fix.py': 1,
 '整体复结构': 1, '含识别步骤': 1, '条件输入清单': 1,
 '构造性的：它核对': 1, 'diag}(a,a,-a,-a,0)': 1, '0.2500': 1,
 '15.35': 1, '69.6': 1, '四个逐边量': 3,
 '逐边量与 §3.3 的四个泛函不是同一组对象': 1,
 '§3.3 的四个泛函（条件熵、互信息、熵产生、锚定）不是同一组对象': 1,
 # Witten 修正后
 'Walsh 分级': 1, 'H(-1)^NH': 2, '本文不主张非零的 Witten 指数': 1,
 '只是相似，不是相等': 1,
}
stale = ['0.2404','4.4\\times10^{-15}','逐边求和，得 (3.6)','四个泛函按这一顺序','定理级分解',
         '复结构出现。','Witten 指数（基态简并度）','这是谱聚类的一般结论','四个泛函的逐边表达式',
         '四个泛函都可以写成','(1-e^{-2t})^5','Fock 数 $N=']
ok = True
print('\n=== 应存在 ===')
for k, need in must.items():
    c = t.count(k)
    if c < need: ok = False
    print(f'  [{"OK" if c>=need else "MISS"}] {c}x  {k[:50]}')
print('\n=== 应消失 ===')
for s in stale:
    c = t.count(s)
    if c != 0: ok = False
    print(f'  [{"OK" if c==0 else "STALE"}] {c}x  {s}')
import re
tags = re.findall(r'tag\{([0-9A-Za-z.]+)\}', t)
fmt = (t.count('**') == 0) and (len(tags)==len(set(tags))) and (t.count('$')%2==0) and (t.count('$$')%2==0)
print(f'\n=== 格式 === bold {t.count("**")} | tags {len(tags)} dups {len(tags)-len(set(tags))} | $ {t.count("$")%2==0} | $$ {t.count("$$")%2==0}')
print('\nALL OK' if (ok and fmt) else '\nISSUES FOUND')
