# -*- coding: utf-8 -*-
r"""v7.1 自洽审计第三层：§ 交叉引用与式引用存在性。"""
import re
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
# 现有节标题集合（## 或 ### 开头，形如 "## 3.1 xxx" / "### 4.8.2 xxx"）
heads = set()
for m in re.finditer(r'^#{2,4}\s+(\d+(?:\.\d+)*)\s', t, re.M):
    heads.add(m.group(1))
# 正文引用的 §X.Y
refs = sorted(set(re.findall(r'§\s*(\d+(?:\.\d+)+)', t)))
missing = [r for r in refs if r not in heads]
print('节标题数:', len(heads))
print('§ 引用数:', len(refs), '| 悬空:', missing if missing else '无')
# 式标签与引用
tags = set(re.findall(r'tag\{([0-9A-Za-z.]+)\}', t))
print('式标签数:', len(tags), '| 重复:', len(re.findall(r'tag\{([0-9A-Za-z.]+)\}', t)) - len(tags))
# § 引用里指向子节的（如 §3.5.1），检查其父节是否存在
bad_parent = []
for r in refs:
    parts = r.split('.')
    for k in range(1, len(parts)):
        parent = '.'.join(parts[:k])
        if parent not in heads and k > 1:
            bad_parent.append((r, parent))
print('父节缺失:', bad_parent if bad_parent else '无')
