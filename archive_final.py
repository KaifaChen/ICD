# -*- coding: utf-8 -*-
r"""定稿归档：复制论文到归档目录，算 SHA256，生成归档记录。"""
import os, shutil, hashlib, datetime

D = r'E:\LOGIC AI\_集成推导\信息约束动力学'
src = os.path.join(D, '信息约束动力学初探_论文_v7.0.md')
arch_dir = os.path.join(D, '归档')
os.makedirs(arch_dir, exist_ok=True)
dst = os.path.join(arch_dir, '信息约束动力学初探_论文_v7.0_定稿_20261205.md')
shutil.copy2(src, dst)
data = open(dst, 'rb').read()
sha = hashlib.sha256(data).hexdigest()
t = data.decode('utf-8')
print('归档文件:', dst)
print('字符数:', len(t))
print('字节数:', len(data))
print('SHA256:', sha)
print('行数:', t.count('\n')+1)
print('$$ 定界符:', t.count('$$'), '（偶）' if t.count('$$')%2==0 else '（奇！）')
print('粗体:', t.count('**'))
print('式标签:', len(__import__('re').findall(r'\\tag\{', t)))
