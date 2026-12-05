# -*- coding: utf-8 -*-
r"""精简 AI 使用声明。"""
p = _PAPER
t = open(p, encoding='utf-8').read()

# --- 路径解析（可移植）---
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_PAPER_NAME = '信息约束动力学初探_论文_v6.0.md'
def _locate():
    for _d in (_os.getcwd(), _HERE, _os.path.dirname(_HERE), _os.path.dirname(_os.path.dirname(_HERE))):
        _p = _os.path.join(_d, _PAPER_NAME)
        if _os.path.exists(_p):
            return _p
    return _os.path.join(_os.path.dirname(_HERE), _PAPER_NAME)
_PAPER = _locate()
_BASE = _os.path.dirname(_PAPER)
# --- 路径解析结束 ---
old_start = t.find('# 人工智能使用声明')
if old_start < 0:
    print('未找到声明节')
    raise SystemExit
new = '''# AI 使用声明

本文的写作与推导过程中使用了人工智能助手。其用途包括：文字组织与排版，推导过程的记录与整理，数值验证脚本的编写与运行，以及全文的一致性检查与公式核对。
'''
t = t[:old_start] + new
open(p, 'w', encoding='utf-8').write(t)
print('已更新; 总字符:', len(t))
print(t[-320:])
