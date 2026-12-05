# -*- coding: utf-8 -*-
r"""README 收尾：v7.0 残留、新陷阱、映射、核心脚本条目。"""
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\ICD\README.md"
t = open(p, encoding='utf-8').read()
import re
print('=== v7.0 残留 ===')
for m in re.finditer('v7.0', t):
    k = m.start(); print(repr(t[max(0,k-90):k+60]))
print()
print('=== 陷阱三 段末 ===')
i = t.find('陷阱三：PowerShell 转义')
print(repr(t[i:i+300]))
print()
print('=== 映射表尾 ===')
i = t.find('| 第九章（讨论）')
print(repr(t[i:i+160]))
