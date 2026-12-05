# -*- coding: utf-8 -*-
r"""归档记录更新（归一化对接）。"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\归档\定稿归档记录_v7.0_20261205.md'
t = open(p, encoding='utf-8').read()
def rep(a,b):
    global t
    if a in t:
        t=t.replace(a,b,1); print('  [OK]',a[:24])
    else:
        print('  [MISS]',a[:24])
rep('| 字符数 | **104,709**（含 CRLF 行尾；按 LF 折算 **100,897**） |',
    '| 字符数 | **104,911**（含 CRLF 行尾；按 LF 折算 **101,097**） |')
rep('| 字节数 | 187,028 |', '| 字节数 | 187,392 |')
rep('| 行数 | 3,813 |', '| 行数 | 3,815 |')
rep('| SHA256 | `8a6f50c54ed28692a9e3751892f7bddbdf083daa34b740e5f6762818b1fb69a3` |',
    '| SHA256 | `bb02093dbb63c902f0c05e312b669f9849bbd9303454e56f4c7c51ce36127ffc` |')
rep('| 17 | **§6.5.5 MSR 核 ↔ cQAC 对接**（`对接报告_MSR核_cQAC_v1.0.md`）：绝热极限 $K(0)=Q$（式 6.16d/e）；对称部分↔$\\mathrm{Re}\\,Q$、反对称↔$F/2$；两能级数值 $10^{-11}$ 级 | 对象补全 |',
    '| 17 | **§6.5.5 MSR 核 ↔ cQAC 对接**（`对接报告_MSR核_cQAC_v1.0.md`）：绝热极限 $K(0)=Q$（式 6.16d/e）；对称部分↔$\\mathrm{Re}\\,Q$、反对称↔$F/2$；两能级数值 $10^{-11}$ 级 | 对象补全 |\n| 18 | **归一化对接**（`归一化对接报告_v1.0.md`）：因子四/因子二/核=QGT 三处一致；附录 E 补 $g=\\mathrm{Re}\\,Q$ 的符号说明；焊接约束仅给 $A^2/Q_{\\rm noise}=|Q|$，不固定 $c_2/\\sigma$ ⇒ **P1 no-go 维持** | 检查后维持 |')
open(p,'w',encoding='utf-8').write(t)
print('完成;',len(t))
