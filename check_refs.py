# -*- coding: utf-8 -*-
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
r"""核对参考文献 [1]-[8] 与实际文档的标题是否一致。"""
import os
# 语料根目录：默认取论文目录的上级；不存在时跳过核对
base = _os.environ.get('ICD_CORPUS_ROOT', _os.path.dirname(_BASE))
files = {
 '[1]': r'从信息约束到物理世界\信息约束的物理系统_有条件形成_v3.1_详细版.md',
 '[2]': r'_集成推导\F_YM_Q_v1.md',
 '[3]': r'_集成推导\M_Q_definition_v1.md',
 '[4]': r'_集成推导\Stage1_分解定理_证明与数值_v1.0.md',
 '[5]': r'_集成推导\Stage2_C3_8piG_Lambda_signature_v1.0.md',
 '[6]': r'_集成推导\Stage3_D2_群与omega自同构_v1.0.md',
 '[7]': r'_集成推导\容器因果态_结果_v1.0.md',
 '[8]': r'_集成推导\V22A_finitefactor_v1.md',
}
for k, f in files.items():
    p = os.path.join(base, f)
    if not os.path.exists(p):
        print(k, 'MISSING', f); continue
    lines = open(p, encoding='utf-8').read().split('\n')
    title = ''
    for l in lines[:15]:
        if l.strip().startswith('#') or (l.strip() and not title):
            title = l.strip()
            if title.startswith('#'):
                break
    print(k, '|', os.path.basename(f), '|', title[:80])

if not _os.path.isdir(base):
    print('语料根目录不存在，跳过核对。可设置环境变量 ICD_CORPUS_ROOT 指向语料目录。')
