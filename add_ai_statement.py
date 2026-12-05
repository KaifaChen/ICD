# -*- coding: utf-8 -*-
r"""在论文末尾加 AI 使用声明。"""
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
decl = '''

# 人工智能使用声明

本文的写作与推导过程中使用了人工智能助手。其用途包括：文字组织与排版，推导过程的记录与整理，数值验证脚本的编写与运行，以及全文的一致性检查与公式核对。文中的人工智能生成内容均经作者审核。

本文的理论框架、物理判断与最终结论由作者确定。文中的数值结果可由附录 C 所列脚本复现。
'''

# 放在末尾
t = t.rstrip() + decl
open(p, 'w', encoding='utf-8').write(t)
print('已加 AI 使用声明；总字符:', len(t))
print(t[-500:])
