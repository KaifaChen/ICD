# -*- coding: utf-8 -*-
import re, sys
p = sys.argv[1] if len(sys.argv) > 1 else r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v7.0.md"
t = open(p, encoding='utf-8').read()
tags = re.findall(r'tag\{([0-9A-Za-z.]+)\}', t)
print('file', p)
print('chars', len(t))
print('bold', t.count('**'))
print('tags', len(tags), 'dups', len(tags) - len(set(tags)))
print('inline_dollar_even', t.count('$') % 2 == 0)
print('display_dd_even', t.count('$$') % 2 == 0)
print('chapters', len(re.findall(r'^# 第[一二三四五六七八九十]+章', t, re.M)))
