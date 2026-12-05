# -*- coding: utf-8 -*-
r"""归档记录更新（摘要升级 + no-go 记账 3）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\归档\定稿归档记录_v7.0_20261205.md'
t = open(p, encoding='utf-8').read()
def rep(a,b):
    global t
    if a in t:
        t=t.replace(a,b,1); print('  [OK]',a[:24])
    else:
        print('  [MISS]',a[:24])
rep('| 字符数 | **105,216**（含 CRLF 行尾；按 LF 折算 **101,398**） |',
    '| 字符数 | **105,475**（含 CRLF 行尾；按 LF 折算 **101,657**） |')
rep('| 字节数 | 187,820 |', '| 字节数 | 188,270 |')
rep('| SHA256 | `75cb4b0561fb1bd13de78fa98341fb876eab4982d66ac5a4d2d735c059ca0358` |',
    '| SHA256 | `cb62cfdb2a75972fda4bf2e84717e76df99e5396cfefe949b09c0233a9d0ceaf` |')
rep('| 20 | **νk 展开**（`线索执行报告_nuk_v1.0.md`）：单通道标量核 $X=-2v/Q$（实、混合）；多通道 $\\mathrm i\\nu k\\Omega_1$（反 Hermitian、响应）；无守恒流线性顶点 ⇒ 混合，非最小耦合；已写入 §6.5.5 | 完成 |',
    '| 20 | **νk 展开**（`线索执行报告_nuk_v1.0.md`）：单通道标量核 $X=-2v/Q$（实、混合）；多通道 $\\mathrm i\\nu k\\Omega_1$（反 Hermitian、响应）；无守恒流线性顶点 ⇒ 混合，非最小耦合；已写入 §6.5.5 | 完成 |\n| 21 | **摘要升级**：摘要中段改为 cQAC 两投影（度规 $=4\\mathrm{Re}Q$、$F=-2\\mathrm{Im}Q$）+ $Q_5$ 的 $E=80=5\\cdot2^4$ 与谱 $\\{2k\\}$（$L$ 与 $2N$ 谱相同）+ 两耦合独立；no-go 记账 2→3（摘要/§1.3/§10 三处同步） | 升级 |')
open(p,'w',encoding='utf-8').write(t)
print('完成;',len(t))
