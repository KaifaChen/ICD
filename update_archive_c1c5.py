# -*- coding: utf-8 -*-
r"""归档记录更新（C1/C2/C4/C5/C7）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\归档\定稿归档记录_v7.0_20261205.md'
t = open(p, encoding='utf-8').read()
def rep(a,b):
    global t
    if a in t:
        t=t.replace(a,b,1); print('  [OK]',a[:24])
    else:
        print('  [MISS]',a[:24])
rep('| 字符数 | **107,020**（含 CRLF 行尾；按 LF 折算 **103,180**） |',
    '| 字符数 | **107,447**（含 CRLF 行尾；按 LF 折算 **103,607**） |')
rep('| 字节数 | 191,317 |', '| 字节数 | 192,124 |')
rep('| SHA256 | `0072e89a31df2ebb437effd7098f1e456eab34cf670eb03e64c71b57ba897675` |',
    '| SHA256 | `01f0a27f0a346c1449afb1fe2f913f167103803b97ca4f4a622a76d5a14cddfc` |')
rep('| 24 | **C6 质量谱**（`C6报告_24势质量谱_v1.0.md`）：§5.5.3 新增式 5.12b——$m_X^2=\\tfrac56g^2v^2$、$m^2(8,1)=\\tfrac16bv^2$、$m^2(1,3)=\\tfrac23bv^2$、$m^2(1,1)=av^2+\\tfrac7{15}bv^2$；12 个 Goldstone；标准 GG，条件推导 | 完成 |',
    '| 24 | **C6 质量谱**（`C6报告_24势质量谱_v1.0.md`）：§5.5.3 新增式 5.12b——$m_X^2=\\tfrac56g^2v^2$、$m^2(8,1)=\\tfrac16bv^2$、$m^2(1,3)=\\tfrac23bv^2$、$m^2(1,1)=av^2+\\tfrac7{15}bv^2$；12 个 Goldstone；标准 GG，条件推导 | 完成 |\n| 25 | **C1/C2/C4/C5/C7**（`C1C2C4C5C7执行报告_v1.0.md`）：C4 相似变换 = Walsh–Hadamard $L=H(2N)H$（§7.1a）；C5 Witten 指数 $=(1-e^{-2t})^5\\to1$（§7.1a）；C7 横模 6 = dim Λ²（§4.7）；C1 井→AdS、势垒→可正、"用哪个核"是物理选择（报告）；C2 矩阵层 $F=-2\\mathrm{Im}Q$ 已立、$\\nabla^{(e)}$ 开放（报告） | 完成（三项入论文、两项报告） |')
open(p,'w',encoding='utf-8').write(t)
print('完成;',len(t))
