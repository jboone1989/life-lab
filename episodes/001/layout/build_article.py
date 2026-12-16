#!/usr/bin/env python3
"""Render the existing No.001 Markdown without changing its text. No third-party runtime.
Run from any directory: python episodes/001/layout/build_article.py
The episode-specific figure content and insertion points are deliberate editorial choices.
"""
from pathlib import Path
from html import escape
import re

ROOT=Path(__file__).resolve().parent.parent
CSS=(ROOT/'layout/article.css').read_text()
MD=(ROOT/'04-article.md').read_text()
REFS=re.compile(r'^- \[(S\d\d)\] \[([^\]]+)\]\((.+)\)$')

def inline(text):
    s=escape(text)
    s=re.sub(r'\*\*(.*?)\*\*',r'<strong>\1</strong>',s)
    def cite(m):
        a,b=m.group(1),m.group(2)
        link=lambda x:f'<a class="citation" href="#ref-{x}">{x}</a>'
        return '['+link(a)+('–'+link(b) if b else '')+']'
    s=re.sub(r'\[(S\d\d)(?:–(S\d\d))?\]',cite,s)
    s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s)
    return s

def fig(n,title,body,note,warm=False):
    if n in (1,2,4,6,8,9,10,11,12):
        return f'<figure id="fig-{n:02d}" class="knowledge-figure"><img src="layout/figures/fig-{n:02d}.svg" alt="图 {n:02d} {escape(title)}"><details class="diagram-transcript"><summary>图解文字与来源</summary><div class="fig-content">{body}</div><p class="fig-note">{note}</p></details></figure>'
    return f'<figure id="fig-{n:02d}"><figcaption><span class="fig-no">图 {n:02d}</span><span>{title}</span></figcaption><div class="fig-content{" warm" if warm else ""}">{body}</div><p class="fig-note">{note}</p></figure>'

def grid(items,three=False):
    return '<div class="grid'+(' three' if three else '')+'">'+''.join('<div>'+i+'</div>' for i in items)+'</div>'

def flow(items):
    return '<ol class="flow" style="--cols:'+str(len(items))+'">'+''.join(f'<li><b>{a}</b><small>{b}</small></li>' for a,b in items)+'</ol>'

def steps(items):
    return '<ol class="steps">'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in items)+'</ol>'

# Knowledge graphics from v1.7; nine are selected below for the article reading rhythm. All original source diagrams remain in the archive.
FIGS=[
('这是匿名访谈，几份工作的条件可能不同',fig(1,'一次真实的求职与谈判经历',grid([
 '<small>第一份安保工作</small><span class="big">18 <span class="unit">美元/小时</span></span><p>原工资</p>',
 '<small>另一家公司报价</small><span class="big">23 <span class="unit">美元/小时</span></span><p>现任雇主也只愿给到23</p>',
 '<small>再次与另一家公司谈判</small><span class="big">26 <span class="unit">美元/小时</span></span><p>受访者自述最终谈妥</p>'],True),'来源：MDRC 2025年报告，第17页匿名访谈 <a href="#ref-S12">[S12]</a>。一人的自述，岗位及条件可能变化，不是一般涨薪规律。')),
('关于企业和工资的研究发现',fig(2,'相似能力，工资也可能不同','<div class="metric-block"><div><span class="metric">约 20%</span><small>总体工资变异</small></div><div class="metric-copy"><strong>企业特定工资效应的典型估计</strong><p>机会、谈判和换工作的障碍，也会影响工资。</p></div></div>','Card 等，2018 <a href="#ref-S01">[S01]</a>；Manning <a href="#ref-S02">[S02]</a>。20% 是总体工资变异中的比例，不是个人涨薪幅度。')),
('1986年，商业战略学者',fig(3,'从创造价值到获得报酬',flow([('创造','有用的产出'),('渠道','让人知道'),('客户','实际需求'),('合同','获得报酬')]),'Teece，1986 <a href="#ref-S03">[S03]</a>。根据企业创新研究整理的个人经营示意；技术有价值，回报还需要其他条件。')),
('我把前面两种信息分别称作能力反馈和经济反馈',fig(4,'两种反馈，共同决定下一次投入',grid(['<small>能力反馈</small><strong>能不能做好？</strong><p>学习 → 练习 → 交付 → 质量检查</p><p>了解能力、质量和技能缺口。</p>','<small>经济反馈</small><strong>能不能改善结果？</strong><p>需求 → 机会 → 报价 → 成交与成本</p><p>了解机会、报酬和现金结余。</p>']),'原创教学示意。两种反馈可以反复用于改进，不能保证经济回报。')),
('心理学家阿克斯和布卢默',fig(5,'已经花掉的时间与未来的决定',grid(['<small>过去</small><strong>已经投入</strong><p>不可收回的部分</p>','<small>未来</small><strong>接下来要投入</strong><p>比较未来收益与成本</p>'])+'<div class="constraint">今天重新决定，还会继续吗？</div>','Arkes &amp; Blumer，1985 <a href="#ref-S07">[S07]</a>。已有成果、退出成本和长期收益仍应纳入判断，坚持并不一定不理性。',True)),
('一项2025年发表在《经济学季刊》的研究涉及5,172名客服员工',fig(6,'AI辅助后的客服工作产出','<div class="bars"><div class="bar-row"><span>比较基准</span><div class="track"><span class="fill" style="--pct:86.9565%"></span></div><b>100</b></div><div class="bar-row"><span>AI辅助</span><div class="track"><span class="fill" style="--pct:100%"></span></div><b>115</b></div></div><div class="bar-foot"><strong>+15%</strong>　5,172名客服员工</div>','每小时解决的问题数，指数示意，以比较基准为100、零为柱形起点。Brynjolfsson 等，QJE 2025 <a href="#ref-S08">[S08]</a>。测量的是产出，不是工资。')),
('因此，尝试新方向之前',fig(7,'同一个机会，不同的选择条件','<div class="diagram-center"><small>同样的机会</small><strong>能否承担失败的代价？</strong><div class="taglist"><span>现金缓冲</span><span>照护责任</span><span>地域 / 制度</span></div></div>','OECD 2018 <a href="#ref-S04">[S04]</a>；Chetty 等 2022 <a href="#ref-S05">[S05]</a>。社会结构和选择限制的示意；相关不等于因果。',True)),
('工资和经营所得扣掉消费后留下的储蓄',fig(8,'先分清收入、现金结余和净财富',grid(['<small>一段时间内</small><strong>现金结余</strong><p>现金收入 − 现金支出</p>','<small>某一个时点</small><strong>净财富</strong><p>全部资产 − 全部负债</p>']),'OECD 指标定义 <a href="#ref-S10">[S10]</a>。净财富还受资产价格与意外损失等因素影响。')),
('同样的工资，十年下来相差三十六万元。',fig(12,'同样收入，必要支出不同，十年储蓄相差36万元',grid(['<small>A：税后月入 10,000 元</small><strong>必要支出 9,000 元</strong><p>每月储蓄 1,000 元</p><p>十年累计 12 万元</p>','<small>B：税后月入 10,000 元</small><strong>必要支出 6,000 元</strong><p>每月储蓄 4,000 元</p><p>十年累计 48 万元</p>']),'简化算例：不计利息、投资收益、通胀及其他资产负债变化；比较累计储蓄，不是净财富。')),
('AI的作用主要发生在能力、生产、信息获取和尝试成本上',fig(9,'把经济回报拆成五个环节',flow([('生产','能力 / 产出'),('机会','需求 / 接触'),('获取','合同 / 成交'),('留存','扣除成本'),('积累','净资源')])+'<div class="constraint">影响全部环节的条件：家庭 · 地域 · 制度 · 突发事件</div>','原创教学框架。箭头仅表示检查顺序，不是经过验证的经济学公式。')),
('决策分析中的信息价值理论研究的正是信息怎样改善决定',fig(10,'同样的调查，什么时候有价值？',grid(['<small>尚不清楚岗位要求</small><strong>先调查再决定</strong><p>需要新技能：针对性学习。</p><p>现有能力匹配：试着求职。</p>','<small>已确认必备资格且具备学习条件</small><strong>直接学习</strong><p>如果新增调查不会改变行动，就不必继续查同一问题。</p>']),'假设示意。调查需要时间，结果也可能不准。参考信息价值理论 <a href="#ref-S14">[S14]</a>。')),
('**第22–30天：根据结果作决定。**',fig(11,'未来三十天怎么做',steps([('01–03 天','目标 / 上限'),('04–07 天','调查情况'),('08–21 天','实际试一次'),('22–30 天','继续 / 调整 / 停止 / 暂缓')])+'<div class="constraint">不必辞职、借款，不动用必要生活资源。</div>','探索性试验规则，尚未直接验证效果，不保证增收。')),
]

# Editorial scenes: the two shared photographic masters are reused by the video source; existing watercolor illustrations remain as distinct editorial assets.
ART=[
('想象两个刚毕业的年轻人。','visual-assets/masters/IMG-001-02-COUPLE-BUDGET.webp','家庭支出与工作选择','两名成年人在家中共同查看家庭文件，虚构情境','art-IMG-001-02',1672,941,'AI生成情境图 · 虚构场景'),
('我把前面两种信息分别称作能力反馈和经济反馈。','publish/baoyu/assets/A02-study.jpg','周末的学习与工作选择','一名男子在家中学习，概念插画','art-A02',758,505,'原创 AI 插画 · 虚构情境'),
('可人往往习惯继续过去熟悉的工作。','publish/baoyu/assets/A03-project.jpg','已有成果与下一次决定','一名男子查看工作台上的项目图纸，概念插画','art-A03',764,506,'原创 AI 插画 · 虚构情境'),
('如果你缺少某项技能，可以让它辅助练习','publish/baoyu/assets/A04-home.jpg','工作之外的生活','一名男子回到家中与家人共进晚餐，概念插画','art-A04',758,506,'原创 AI 插画 · 虚构情境')]
def art(file,title,alt,asset_id,width,height,kind):
    return f'<figure class="art" id="{asset_id}"><img src="{file}" alt="{alt}" width="{width}" height="{height}"><figcaption>{title} <span>{kind}</span></figcaption></figure>'
# Use the nine figures selected for the WeChat reading flow. The other original
# figures remain in the source archive; do not repeat the article as a card deck.
FIGS=[(needle,figure) for needle,figure in FIGS if any(f'id="fig-{i:02d}"' in figure for i in [1,2,4,6,8,9,10,11,12])]
blocks=re.split(r'\n\n+',MD.strip())
assert blocks[0].startswith('# ')
title=blocks[0][2:]
title_html=escape(title)
if '？' in title:
    left,right=title.split('？',1)
    title_html=escape(left+'？')+'<span class="title-cont">'+escape(right)+'</span>' 
headings=[b[3:] for b in blocks if b.startswith('## ') and b!='## 参考资料']
nav='<details class="toc"><summary>文章目录</summary><nav aria-label="文章目录"><ol>'+''.join(f'<li><a href="#part-{i:02d}">{escape(t)}</a></li>' for i,t in enumerate(headings,1))+'<li><a href="#references">参考资料</a></li></ol></nav></details>'
parts=[]; section=False; idx=0; placed=[]; refs=0
for b in blocks[1:]:
    if b.startswith('## '):
        if section: parts.append('</section>')
        if b=='## 参考资料':
            parts.append('<section class="references" id="references"><h2>参考资料</h2>');section=True
        else:
            idx+=1
            if idx==1: parts.append(nav)
            parts.append(f'<section id="part-{idx:02d}"><h2><span class="section-no" aria-hidden="true">{idx:02d}</span>{escape(b[3:])}</h2>'); section=True
    elif b=='---':
        if section: parts.append('</section>');section=False
        parts.append('<div class="disclosure">')
    elif b.startswith('|'):
        rows=[x.strip().strip('|').split('|') for x in b.splitlines() if not re.match(r'^\|\s*[-:]',x)]
        rows=[[x.strip() for x in row] for row in rows]
        hdr=rows[0]
        table='<div class="table-wrap"><table role="table"><caption>五个环节与生活底线：如何检查</caption><thead role="rowgroup"><tr role="row">'+''.join(f'<th scope="col" role="columnheader">{inline(x)}</th>' for x in hdr)+'</tr></thead><tbody role="rowgroup">'
        for row in rows[1:]:
            table+='<tr role="row"><th scope="row" role="rowheader">'+inline(row[0])+'</th>'+''.join(f'<td role="cell"><span class="mobile-label" aria-hidden="true">{escape(hdr[i])}</span>{inline(row[i])}</td>' for i in range(1,len(row)))+'</tr>'
        parts.append(table+'</tbody></table></div>')
    elif b.startswith('- [S'):
        items=[]
        for line in b.splitlines():
            m=REFS.fullmatch(line);assert m,line
            a,l,u=m.groups();items.append(f'<li id="ref-{a}"><span>[{a}]</span><a href="{escape(u,quote=True)}">{escape(l)}</a></li>');refs+=1
        parts.append('<ol>'+''.join(items)+'</ol>')
    elif b.startswith('[下载或打印'):
        parts.append('<p><a class="worksheet-link" href="worksheet.html">下载或打印30天行动工作表 ↗</a></p></div>')
    else:
        cls=''
        if b.startswith('假设你把周末'):cls='lead'
        if b.startswith('**如果调查得到不同的答案') or b.startswith('**生产 →'):cls='key'
        if re.match(r'^\*\*第\d',b):cls='action-step'
        # Restrained inline emphasis, no added or removed article wording.
        s=inline(b)
        for phrase in ['你现在的能力，是否已经足以胜任一份待遇更好的工作？','谁更接近赚到钱？','研究测量的是工作产出，不是工资。','工资没涨和存不下钱，是两个不同的问题。','时间不仅可以用来做事，也可以用来避免做错事。']:
            if phrase in s:s=s.replace(phrase,'<strong>'+phrase+'</strong>',1)
        parts.append(f'<p class="{cls}" data-prose="true">{s}</p>' if cls else f'<p data-prose="true">{s}</p>')
        for needle,figure in FIGS:
            if b.startswith(needle):
                parts.append(figure);placed.append(needle)
        for needle,file,caption,alt,asset_id,width,height,kind in ART:
            if b.startswith(needle):parts.append(art(file,caption,alt,asset_id,width,height,kind))
if section:parts.append('</section>')
assert len(placed)==9 and refs==13,(placed,refs)
html=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}｜人生研究所</title><style>{CSS}</style></head><body><header class="masthead" id="top"><div class="mast-inner"><span class="wordmark">人生研究所</span><span class="issue">No.001 · 经济回报</span></div></header><main><header class="article-head feature"><div class="feature-copy"><div class="eyebrow">AI时代 · 财富 · 人生主动权</div><h1>{title_html}</h1><p class="deck">从收入、支出到下一次选择：把十年财富问题拆开看。</p><div class="meta"><span>深度文章</span><a href="#references">研究来源</a><a href="worksheet.html">行动工作表</a></div></div><figure class="cover" id="art-IMG-001-01"><img src="visual-assets/masters/IMG-001-01-HERO-REVIEW.webp" alt="一名男子在家中查看账单与家庭资料，虚构情境" width="1672" height="941"><figcaption>十年收入与家庭账目 <span>AI生成情境图 · 虚构场景</span></figcaption></figure></header><div class="reading"><article class="prose">\n'''+ '\n'.join(parts)+'''\n</article><footer class="footer"><span>人生研究所 · No.001</span><a href="#top">返回顶部 ↑</a></footer></div></main></body></html>\n'''
(ROOT/'04-article.html').write_text(html)
print(f'Generated {len(placed)} figures, {refs} references, {idx} sections.')
