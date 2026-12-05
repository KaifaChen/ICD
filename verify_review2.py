# -*- coding: utf-8 -*-
r"""核对第二批：§4.2.4、§4.5.5/§4.9、§5.3、§5.6.5、§2.4.3、§3.3、旧句、定理 4.1 反例。"""
import os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
t = open(p, encoding='utf-8').read()

def show(pat, n=2, ctx=120):
    print(f'--- {pat}')
    ms = list(re.finditer(pat, t))
    print(f'    ({len(ms)} 处)')
    for m in ms[:n]:
        ln = t[:m.start()].count(chr(10)) + 1
        print(f'    L{ln}: {t[max(0,m.start()-ctx):m.start()+ctx]}'.replace('\n', ' '))

print('='*70); print('1. §4.2.4 反厄米断言'); print('='*70)
show('反厄米')
print()
print('='*70); print('2. §4.5.5 / §4.9 "二阶变分为正"'); print('='*70)
show('二阶变分为正'); show('二阶变分')
print()
print('='*70); print('3. §5.3 "检验给出五个井"'); print('='*70)
show('检验给出五个井'); show('五个井')
print()
print('='*70); print('4. §5.6.5 旧 no-go 残留'); print('='*70)
show('容器到味机的粗粒化不成立'); show('商机')
print()
print('='*70); print('5. §2.4.3 (2.8a) 与 §3.3 (3.3)'); print('='*70)
show(r'\\tag\{2\.8a\}'); show(r'\\tag\{3\.3\}')
print()
print('='*70); print('6. 旧句：不到百分之一 / 十二条定理 / 损坏句'); print('='*70)
show('不到百分之一'); show('十二条定理'); show('十二条')
print()
print('='*70); print('7. 定理 4.1 反例核对'); print('='*70)
i = t.find('定理 4.1')
print(t[i:i+260])
