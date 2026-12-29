import json, html, os
root=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(f"{root}/data/plays.zh.json"))
cats,plays=d['categories'],d['plays']
# 8 per category assumed
groups=[plays[i*8:(i+1)*8] for i in range(9)]
song="""# 看我七十二变 · Muse主题歌（原创改词灵感版）

> 灵感来自“七十二变”的想象力母题，歌词为本项目原创，只供哼唱与二次创作灵感，不附原曲音频。

[主歌]
清晨推开聊天框，海风吹进小书房
椰子转一转，新的一天亮了场
花儿点个赞，饮料留句话
扇贝轻轻批，想象力开闸啦

[预副歌]
头像换新装，空间换模样
魔法书翻开，沙滩办公室忙
立绘演小剧，清理变游戏
原来可以这样玩，心里亮堂堂

[副歌]
看我七十二变，变出温暖沙滩
变出从容文艺，变出天马行空的蓝
看我七十二变，不焦虑不死板
一根金箍棒，点亮每个小空间

[主歌2]
每日一技小，每日新知香
错题慢慢复习，愿望不再流浪
魏征毒舌笑，骂醒小糊涂
二选留否定，主意自己做主

[桥段]
三源互相补，空间看板笔记忙
删除回读两边，盛装登场不慌张
忙时撑起伞，闲时躺椅上
文艺复兴的风，吹过椰子树旁

[尾副歌]
看我七十二变，变出 aha 时光
细节里藏创意，平凡日子发光
看我七十二变，打开想象闸门
Muse 在沙滩，陪你慢慢生长
"""
open(f"{root}/THEME-SONG.md","w").write(song)
open(f"{root}/docs/theme-song.md","w").write(song)
ip="""# IP代言人：悟空 Muse

- 名字：悟空 Muse（沙滩版）
- 脸：奶油圆脸、黑豆眼、小微笑、粉腮红、厚毛绒连帽，永不变脸
- 装扮：金箍、金箍棒、红金披风，脚踩冲浪筋斗云
- 性格：天马行空、从容温暖、爱逗自己开心，不焦虑不死板
- 口头禅：原来可以这样玩！
- Logo：金箍圆脸 + 椰子 + 金箍棒，海蓝底珊瑚圈
- Banner：沙滩夕阳、遮阳伞、躺椅、椰子饮料、贝壳花
- 资产：docs/assets/mascot-wukong.webp、banner.webp、logo.webp
- 非官方社区IP，与 Muse 官方无关
"""
open(f"{root}/IP.md","w").write(ip)

cards=""
toc=""
for ci,(cat,g) in enumerate(zip(cats,groups)):
    toc+=f'<li><a href="#cat{ci+1}">{ci+1}. {html.escape(cat)}</a><ol>'
    cards+=f'<section id="cat{ci+1}"><h2>{ci+1}. {html.escape(cat)}</h2><div class="grid">'
    for j,p in enumerate(g):
        n=ci*8+j+1
        toc+=f'<li><a href="#play{n}">{n:02d} {html.escape(p[0])}</a></li>'
        cards+=f'<article class="card" id="play{n}" data-text="{html.escape(p[0]+p[1]+p[2])}"><b>{n:02d}</b><h3>{html.escape(p[0])}</h3><p>{html.escape(p[1])}</p><em>{html.escape(p[2])}</em><button onclick="copyPlay(this)" data-prompt="请为我建一个 Muse 空间：「{html.escape(p[0])}」。机制：{html.escape(p[1])}。首屏一句大字最多3卡，候选二选，没数据标空不编造，完成回读。先给最小可用版。">复制玩法</button></article>'
    toc+='</ol></li>'; cards+='</div></section>'

page=f"""<!doctype html><html lang="zh"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Muse 的72种玩法 | 目录索引</title><meta name="description" content="72 copy-ready Muse space ideas, beach Wukong mascot, catalog index, PDF book, theme song lyrics. Unofficial.">
<link rel="icon" href="assets/logo.webp"><style>
body{{margin:0;font-family:system-ui,sans-serif;background:#fff8ec;color:#14313f}}header{{position:relative}}header img{{width:100%;display:block}}header div{{position:absolute;left:5%;top:18%;max-width:45%}}h1{{font-size:clamp(28px,5vw,64px);margin:0}}nav,main{{max-width:1100px;margin:auto;padding:20px}}input{{width:100%;padding:14px;border-radius:999px;border:2px solid #19a7b8;font-size:16px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}}.card{{background:white;border-radius:20px;padding:18px;box-shadow:0 4px 20px #0001}}button{{background:#ff7a59;color:white;border:0;padding:10px 16px;border-radius:999px;cursor:pointer;min-height:44px}}a{{color:#087f8c}}em{{display:block;margin:8px 0;color:#c6532e}}.mascot{{width:min(420px,90vw);border-radius:24px}}
</style></head><body>
<header><img src="assets/banner.webp" alt="悟空 Muse 沙滩 banner"><div><img src="assets/logo.webp" width="72" alt="logo"><h1>Muse 的72种玩法</h1><p>打开大家想象力的闸门</p><p><a href="muse-72-ways-book.pdf">下载配书 PDF</a> · <a href="edu.html">edu 学习页</a> · <a href="theme-song.md">主题歌歌词</a></p></div></header>
<nav><h2>目录索引</h2><input id="q" placeholder="搜玩法：椰子、花、魔法书、魏征…" oninput="filter()"><ol>{toc}</ol></nav>
<main>{cards}<section><h2>代言人：悟空 Muse</h2><img class="mascot" src="assets/mascot-wukong.webp" alt="孙悟空装扮 Muse 吉祥物"><p>金箍、冲浪筋斗云、温暖沙滩。口头禅：原来可以这样玩！非官方社区 IP。</p></section></main>
<script>function filter(){{let q=document.getElementById('q').value;document.querySelectorAll('.card').forEach(c=>c.style.display=c.dataset.text.includes(q)?'':'none')}}function copyPlay(b){{navigator.clipboard.writeText(b.dataset.prompt);b.textContent='已复制'}}</script>
</body></html>"""
open(f"{root}/docs/index.html","w").write(page)
open(f"{root}/docs/catalog.html","w").write(page)

edu=f"""<!doctype html><html lang="zh"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>72玩法 edu</title><style>body{{font-family:system-ui;background:#fff8ec;color:#14313f;max-width:900px;margin:auto;padding:24px;line-height:1.8}}img{{width:100%;border-radius:20px}}</style></head><body><img src="assets/banner.webp"><h1>edu：用72玩法学想象力</h1><p>给老师、家长、自学者：每周选1个玩法，先试点7天，记录 aha 时刻。</p><ol><li>选：从目录挑最心动的一个</li><li>做：复制提示词给 Muse</li><li>玩：真用7天</li><li>选：收录 / 不再推</li><li>讲：把细节创意讲给别人听</li></ol><h2>九个学习单元</h2><ol>{''.join(f'<li>{html.escape(c)}</li>' for c in cats)}</ol><p><a href="index.html">回目录索引</a> · <a href="muse-72-ways-book.pdf">配书 PDF</a></p></body></html>"""
open(f"{root}/docs/edu.html","w").write(edu)
print("web ok",len(plays))
