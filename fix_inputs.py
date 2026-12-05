# -*- coding: utf-8 -*-
import io
p = r'信息约束动力学_从HF到引力与规范场的形式_v3.0.md'
t = open(p, encoding='utf-8').read()
t = t.replace('**5 个输入**', '**8 个输入**')
t = t.replace('**输入**：5、3、$B=4\\ln2$、$M_P$、边界数据。',
              '**输入（8）**：$(H,F)$、$D$、$B=4\\ln2$、$\\mathbb C^5$、储库、$5$、$3$、$M_P$。')
open(p, 'w', encoding='utf-8').write(t)
print('8 个输入 count =', t.count('8 个输入'))
print('输入（8） count =', t.count('输入（8）'))
# print accounting section
i = t.find('## 6.2')
print(t[i:i+300])
