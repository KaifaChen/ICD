# -*- coding: utf-8 -*-
r"""v7.1 全文自洽审计（第一层：跨节一致性 + 残留/格式）。"""
import re
p = r"E:\LOGIC AI\_集成推导\信息约束动力学\信息约束动力学初探v7.1.md"
t = open(p, encoding='utf-8').read()
ok = True
def chk(label, cond, detail=''):
    global ok
    if not cond: ok = False
    print(f'  [{"PASS" if cond else "FAIL"}] {label}' + (f'  ({detail})' if detail else ''))

print('=== 1. 计数三类目（摘要/§1.3/§10.2 三处） ===')
for s in ['no-go 一项', '条件成立两项', '条件推导三项', '真输入两项']:
    c = t.count(s)
    expect = 4 if s == '真输入两项' else 3   # 逻辑树 L6 也含"真输入两项"
    chk(f'{s} 出现 {c} 次（应 {expect}）', c == expect, str(c))
for s in ['no-go 两项', '条件成立一项', '条件推导两项', 'no-go 三项']:
    chk(f'旧计数 {s} = 0', t.count(s) == 0, str(t.count(s)))

print('\n=== 2. Λ 范围五处一致 ===')
c = t.count('4$–$7\\times10^{17}')
chk(f'4–7×10^17 出现 {c} 次（>=5）', c >= 5, str(c))
chk('9.7×10^16（边界 RG）存在', t.count('9.7\\times10^{16}') >= 1)
chk('69.6（等边界口径）存在', t.count('69.6') >= 1)

print('\n=== 3. P1 比值 N_F/(2T_g) 五处一致 ===')
c = t.count('N_F/(2T_g)') + t.count('N_F}{2T_g}')
chk(f'N_F/(2T_g) 出现 {c} 次（>=4）', c >= 4, str(c))
chk('旧 N_F/(4T_g) = 0', t.count('N_F}{4T_g}') == 0, str(t.count('N_F}{4T_g}')))

print('\n=== 4. 定理 2.5 状态三处一致 ===')
chk('定理 2.5（条件陈述）存在', t.count('定理 2.5（条件陈述）') == 1)
chk('表格 条件成立 行存在', t.count('| 一 | 定理 2.5 | 因果态数等于慢模数加一（精确可集总） | 条件成立 |') == 1)
chk('§5.4.4 修正句存在', t.count('只在精确可集总且谱隙成立时成立') == 1)
chk('旧谱聚类一般结论 = 0', t.count('这是谱聚类的一般结论') == 0)

print('\n=== 5. 四项链（逐边）措辞 ===')
chk('“逐边求和并不给出全局链” 存在', t.count('逐边求和并不给出全局链') == 1)
chk('“逐边量按这一顺序” 存在', t.count('逐边量按这一顺序排列') == 1)
chk('Hellinger 不是条件熵 声明 存在', t.count('Hellinger 型，不是条件熵的逐边分解') == 1)
chk('逐边量与四个泛函不是同一组 声明 存在', t.count('逐边量与 §3.3 的四个泛函不是同一组对象') == 1)
chk('“四个泛函按这一顺序” = 0', t.count('四个泛函按这一顺序') == 0)

print('\n=== 6. Witten（正确态） ===')
chk('(1-e^{-2t})^5 = 0', t.count('(1-e^{-2t})^5') == 0, str(t.count('(1-e^{-2t})^5')))
chk('Tr((−1)^N e^{-tL})=0 陈述存在', t.count('H(-1)^NH') >= 1)
chk('“只是相似，不是相等” 存在', t.count('只是相似，不是相等') == 1)
chk('“本文不主张非零的 Witten 指数” 存在', t.count('本文不主张非零的 Witten 指数') == 1)

print('\n=== 7. 复化/复结构措辞 ===')
chk('“不主张 R^5 上的整体复结构” 存在', t.count('不主张 $\\mathbb R^5$ 上的整体复结构') == 1, str(t.count('不主张 $\\mathbb R^5$ 上的整体复结构')))
chk('“复结构出现。” = 0', t.count('复结构出现。') == 0)

print('\n=== 8. 数值层 ===')
chk('15.35 存在', t.count('15.35') == 1)
chk('0.2500 两处', t.count('0.2500') == 2, str(t.count('0.2500')))
chk('1.33e-15 存在', t.count('1.33\\times10^{-15}') == 1)
chk('4.4e-15 = 0', t.count('4.4\\times10^{-15}') == 0)
chk('0.2404 = 0', t.count('0.2404') == 0)
chk('5.6e-17 + 6.2e-12 并存', t.count('5.6\\times10^{-17}') >= 1 and t.count('6.2\\times10^{-12}') >= 1)

print('\n=== 9. A_F 标签一致 ===')
chk('群结构已完成核验 存在', t.count('群结构已完成核验') == 1)
chk('超荷嵌入待核 存在', t.count('超荷嵌入待核') == 1)

print('\n=== 10. 同一 Q 两支两层 ===')
chk('分解=定理/识别=条件 存在', t.count('分解本身') == 1 and t.count('含识别步骤') >= 1)

print('\n=== 11. 结构/格式 ===')
tags = re.findall(r'tag\{([0-9A-Za-z.]+)\}', t)
chk('粗体 0', t.count('**') == 0, str(t.count('**')))
chk('标签无重复', len(tags) == len(set(tags)), f'{len(tags)} tags')
chk('$ 配平', t.count('$') % 2 == 0)
chk('$$ 配平', t.count('$$') % 2 == 0)
chk('10 章', len(re.findall(r'^# 第[一二三四五六七八九十]+章', t, re.M)) == 10)
chk('9 附录', len(re.findall(r'^# 附录 [A-Z]', t, re.M)) == 9)
print()
print('ALL PASS' if ok else 'HAS FAILURES')
