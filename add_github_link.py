# -*- coding: utf-8 -*-
r"""在论文中加入 GitHub 仓库链接：
   1) 新增"代码可用性"一节（放在参考文献之前）；
   2) 在附录 C 脚本说明开头加仓库链接。
"""
p = r'E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探_论文_v6.0.md'
t = open(p, encoding='utf-8').read()
n0 = len(t)

# 1) 代码可用性节（参考文献之前）
i = t.find('# 参考文献')
print('参考文献位置:', i)
if i > 0:
    section = '''# 代码可用性

本文的数值验证脚本、论文组装脚本与核对脚本全部公开，地址为：

https://github.com/KaifaChen/ICD

仓库包含九项数值声称的独立重算脚本、论文格式检查脚本，以及已知陷阱的说明（平稳分布口径、无鬼判据口径、转义损坏）。随机种子固定，结果可复现。

'''
    t = t[:i] + section + t[i:]
    print('已插入代码可用性节')

# 2) 附录 C 开头加链接
old_c = '## 附录 C 脚本说明'
if old_c in t:
    t = t.replace(old_c, old_c + '\n\n本附录所述脚本的完整版本与最新修订见仓库 https://github.com/KaifaChen/ICD。', 1)
    print('附录 C 已加链接')

open(p, 'w', encoding='utf-8').write(t)
print('字符:', n0, '->', len(t))

# 验证
import re
print('\n章节结构:')
for l in t.split('\n'):
    if l.startswith('# '):
        print(' ', l)
