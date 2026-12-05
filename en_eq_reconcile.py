# -*- coding: utf-8 -*-
r"""任务 2：英文版与中文版的式对账（264 个 tag 一一对应 + 公式体比对）。"""
import re
zh = open(r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md", encoding='utf-8').read()
en = open(r"E:\LOGIC AI\_集成推导\信息约束动力学\Information_Constrained_Dynamics_v7.1_EN.md", encoding='utf-8').read()

def tags(t): return re.findall(r'tag\{([0-9A-Za-z.]+)\}', t)
tz, te = tags(zh), tags(en)
print('zh tags', len(tz), '| en tags', len(te))
print('same sequence:', tz == te)
if tz != te:
    for i, (a, b) in enumerate(zip(tz, te)):
        if a != b: print('  first diff at', i, a, b); break
missing = set(tz) - set(te); extra = set(te) - set(tz)
print('missing in en:', sorted(missing)[:10], '| extra in en:', sorted(extra)[:10])

def eq_blocks(t):
    out = {}
    for m in re.finditer(r'\$\$(.*?)\$\$', t, re.S):
        body = m.group(1)
        mt = re.search(r'tag\{([0-9A-Za-z.]+)\}', body)
        if mt:
            out[mt.group(1)] = body
    return out
bz, be = eq_blocks(zh), eq_blocks(en)
print('zh display eq with tags:', len(bz), '| en:', len(be))

def norm(s):
    s = re.sub(r'\\tag\{[^}]*\}', '', s)
    s = re.sub(r'\\text\{[^}]*\}', r'\\text{}', s)   # \text 内容允许翻译
    s = re.sub(r'\s+', '', s)
    return s

mismatch = []
for k in bz:
    if k in be:
        if norm(bz[k]) != norm(be[k]):
            mismatch.append(k)
print('formula-body mismatches:', len(mismatch))
for k in mismatch[:15]:
    print('  ---', k)
    print('   zh:', norm(bz[k])[:160])
    print('   en:', norm(be[k])[:160])
