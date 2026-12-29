import json, os
ROOT=os.path.dirname(os.path.abspath(__file__))
LANGS={
 'zh':('简体中文','Muse 的 72 种玩法','把个人 AI 从聊天框，玩成一座会生长的空间城市。','复制这段给你的 Muse','请为我建一个 Muse 空间：「{title}」。机制：{mech}。要求：首屏一句大字、最多3张要办卡；候选只提名、我二选收录或不再推；没抓到的数据标空不编造；只读公开信息，不登录不下单；完成回读确认。先给我最小可用版。'),
 'en':('English','72 Ways to Play with Muse','Turn a personal AI from a chat box into a living city of spaces.','Copy this to your Muse','Build me a Muse space: “{title}”. Mechanism: {mech}. Rules: one big line and at most 3 action cards on the first screen; nominate candidates only, I choose keep or never-show-again; mark missing data empty, never invent; public read-only sources, no login, no ordering; read back to verify. Start with the smallest usable version.'),
 'ja':('日本語','Muse の72の遊び方','個人AIをチャット欄から、育つ空間の街へ。','Museにコピーして送る','Muse空間を作ってください：「{title}」。仕組み：{mech}。条件：最初の画面は大きな一文と最大3枚のカード、候補は提案のみで私が採用／二度と出さないを選ぶ、取れないデータは空欄で捏造しない、公開情報の読み取りのみ・ログインや注文なし、完了後に読み戻して確認。まず最小の使える版を。'),
 'ko':('한국어','Muse를 즐기는 72가지 방법','개인 AI를 채팅창에서 자라나는 공간의 도시로.','Muse에 복사해 보내기','Muse 공간을 만들어 주세요: “{title}”. 방식: {mech}. 규칙: 첫 화면은 큰 한 줄과 최대 3장의 카드, 후보는 제안만 하고 제가 채택/다시는 표시 안 함을 선택, 못 가져온 데이터는 비워 두고 지어내지 않기, 공개 정보 읽기 전용·로그인/주문 없음, 완료 후 다시 읽어 확인. 가장 작은 사용 가능한 버전부터.'),
 'th':('ไทย','72 วิธีเล่นกับ Muse','เปลี่ยน AI ส่วนตัวจากกล่องแชทให้เป็นเมืองแห่งพื้นที่ที่เติบโตได้','คัดลอกไปให้ Muse ของคุณ','สร้างพื้นที่ Muse ให้ฉัน: “{title}” กลไก: {mech} กติกา: หน้าจอแรกมีประโยคใหญ่หนึ่งประโยคและการ์ดไม่เกิน 3 ใบ เสนอตัวเลือกเท่านั้น ฉันเลือกเก็บหรือไม่แสดงอีก ข้อมูลที่ดึงไม่ได้ให้เว้นว่าง ห้ามแต่ง อ่านข้อมูลสาธารณะเท่านั้น ไม่เข้าสู่ระบบ ไม่สั่งซื้อ เสร็จแล้วอ่านกลับเพื่อยืนยัน เริ่มจากเวอร์ชันเล็กที่สุดที่ใช้ได้'),
 'zh-TW':('繁體中文','Muse 的 72 種玩法','把個人 AI 從聊天框，玩成一座會生長的空間城市。','複製這段給你的 Muse','請為我建一個 Muse 空間：「{title}」。機制：{mech}。要求：首屏一句大字、最多3張要辦卡；候選只提名、我二選收錄或不再推；沒抓到的資料標空不編造；只讀公開資訊，不登入不下單；完成回讀確認。先給我最小可用版。'),
 'ru':('Русский','72 способа играть с Muse','Превратите личного ИИ из чата в растущий город пространств.','Скопируйте это своему Muse','Собери мне пространство Muse: «{title}». Механизм: {mech}. Правила: первый экран — одна крупная строка и максимум 3 карточки; только предлагай кандидатов, я выбираю «оставить» или «больше не показывать»; недостающие данные оставляй пустыми, не выдумывай; только публичные источники, без входа и заказов; после завершения перечитай и подтверди. Начни с минимальной рабочей версии.'),
 'ar':('العربية','72 طريقة للعب مع Muse','حوّل الذكاء الاصطناعي الشخصي من صندوق محادثة إلى مدينة مساحات تنمو.','انسخ هذا إلى Muse الخاص بك','ابنِ لي مساحة Muse: «{title}». الآلية: {mech}. القواعد: الشاشة الأولى سطر كبير واحد و3 بطاقات كحد أقصى؛ اقترح المرشحين فقط وأنا أختار الاحتفاظ أو عدم العرض مجددًا؛ اترك البيانات المفقودة فارغة ولا تخترع؛ مصادر عامة للقراءة فقط، بلا تسجيل دخول أو طلب؛ أعد القراءة للتحقق بعد الإنجاز. ابدأ بأصغر نسخة قابلة للاستخدام.'),
 'es':('Español','72 formas de jugar con Muse','Convierte una IA personal, de caja de chat a ciudad viva de espacios.','Copia esto a tu Muse','Créame un espacio de Muse: «{title}». Mecanismo: {mech}. Reglas: primera pantalla con una frase grande y máximo 3 tarjetas; solo nomina candidatos, yo elijo guardar o no mostrar nunca más; deja vacío lo que no puedas obtener, no inventes; fuentes públicas de solo lectura, sin iniciar sesión ni pedir; verifica releyendo al terminar. Empieza por la versión mínima usable.'),
 'pt':('Português','72 formas de brincar com o Muse','Transforme uma IA pessoal, de caixa de chat em cidade viva de espaços.','Copie isto para o seu Muse','Crie um espaço do Muse para mim: “{title}”. Mecanismo: {mech}. Regras: primeira tela com uma frase grande e no máximo 3 cartões; apenas indique candidatos, eu escolho guardar ou nunca mostrar de novo; deixe vazio o que não conseguir obter, não invente; fontes públicas somente leitura, sem login nem pedidos; verifique relendo ao terminar. Comece pela menor versão utilizável.'),
}
INTRO={'zh': '创意多在细节里：每天头像换一身衣服，椰子是更新按钮，花是点赞，饮料是留言板——别人没想到，原来可以这样玩，这就是 aha 时刻。\n\n这里有立体魔法书、沙滩办公室、一张立绘演小剧场、清理也做成游戏、空间当小程序用。角度很多：过日子、学东西、做决定、看世界、逗自己开心。\n\n是想象力，不是死板。是天马行空，不是焦虑不安。是从容、文艺复兴、温暖沙滩。\n\n打开大家想象力的闸门。', 'en': 'Creativity lives in details: an avatar that changes clothes every day, a coconut that is the refresh button, a flower that means praise, a drink that is the message board — nobody expected it, until the aha moment.\n\nInside: a pop-up magic book, a beach office, one standing portrait acting a tiny theatre, cleanup turned into a game, a space used like a mini-app. Many angles: daily life, learning, deciding, seeing the world, cheering yourself up.\n\nImagination, not rigidity. Wild and free, not anxious. Unhurried, renaissance, a warm beach.\n\nOpen the gate of everyone imagination.', 'ja': '創意は細部に宿る：毎日着替えるアバター、更新ボタンであるココナッツ、称賛である花、伝言板である飲み物——誰も思いつかなかった、なるほどという瞬間。\n\n立体魔法書、ビーチオフィス、一枚の立ち絵の小劇場、掃除をゲームに、空間をミニアプリのように。暮らし、学び、決断、世界、自分を楽しませる角度。\n\n想像力であって、堅苦しさではない。天馬空を行く自由であって、不安ではない。ゆったり、ルネサンス、温かいビーチ。\n\nみんなの想像力の門を開こう。', 'ko': '창의는 디테일에 있다: 매일 옷 갈아입는 아바타, 새로고침 버튼인 코코넛, 칭찬인 꽃, 게시판인 음료 — 아무도 생각 못 한 아하 순간.\n\n입체 마법책, 해변 사무실, 한 장의 스탠딩 그림이 여는 작은 극장, 청소도 게임으로, 공간을 미니앱처럼. 일상, 배움, 결정, 세상, 나를 즐겁게 하는 각도.\n\n상상력이지 딱딱함이 아니다. 자유로운 상상이지 불안이 아니다. 여유, 르네상스, 따뜻한 해변.\n\n모두의 상상력의 문을 열자.', 'th': 'ความคิดสร้างสรรค์อยู่ในรายละเอียด อวตารเปลี่ยนชุดทุกวัน มะพร้าวคือปุ่มอัปเดต ดอกไม้คือคำชม เครื่องดื่มคือบอร์ดข้อความ — ไม่มีใครคิดถึง จนถึงช่วงอ๋อ\n\nข้างในมีหนังสือเวทมนตร์สามมิติ ออฟฟิศชายหาด ภาพยืนหนึ่งภาพเล่นละครเล็ก ๆ การทำความสะอาดเป็นเกม พื้นที่ใช้เหมือนมินิแอป หลายมุม ชีวิต การเรียน การตัดสินใจ โลก และการทำให้ตัวเองยิ้ม\n\nคือจินตนาการ ไม่ใช่ความตายตัว คืออิสระโลดแล่น ไม่ใช่ความกังวล คือความไม่เร่งรีบ เรอเนซองส์ ชายหาดอบอุ่น\n\nเปิดประตูจินตนาการของทุกคน', 'zh-TW': '創意多在細節裡：每天頭像換一身衣服，椰子是更新按鈕，花是點讚，飲料是留言板——別人沒想到，原來可以這樣玩，這就是 aha 時刻。\n\n這裡有立體魔法書、沙灘辦公室、一張立繪演小劇場、清理也做成遊戲、空間當小程序用。角度很多：過日子、學東西、做決定、看世界、逗自己開心。\n\n是想像力，不是死板。是天馬行空，不是焦慮不安。是從容、文藝復興、溫暖沙灘。\n\n打開大家想像力的閘門。', 'ru': 'Творчество живёт в деталях: аватар переодевается каждый день, кокос — кнопка обновления, цветок — похвала, напиток — доска сообщений. Никто не ждал — и вот момент «ага».\n\nВнутри: объёмная книга заклинаний, пляжный офис, один портрет играет маленький театр, уборка как игра, пространство как мини-приложение. Углов много: жизнь, учёба, решения, мир, радость себе.\n\nВоображение, а не застылость. Свободный полёт, а не тревога. Неспешность, Возрождение, тёплый пляж.\n\nОткройте ворота воображения каждого.', 'ar': 'الإبداع يسكن التفاصيل: صورة تغيّر ملابسها كل يوم، جوز الهند زر التحديث، الزهرة مدح، المشروب لوحة رسائل — لم يتوقعها أحد حتى لحظة الاكتشاف.\n\nفي الداخل: كتاب سحر مجسّم، مكتب على الشاطئ، صورة واقفة تمثل مسرحًا صغيرًا، التنظيف لعبة، والمساحة كتطبيق مصغر. زوايا كثيرة: الحياة والتعلم والقرار والعالم وإسعاد النفس.\n\nخيال لا جمود. تحليق حر لا قلق. تأنٍّ ونهضة وشاطئ دافئ.\n\nافتحوا بوابة خيال الجميع.', 'es': 'La creatividad vive en los detalles: un avatar que se cambia cada día, un coco que es el botón de actualizar, una flor que es elogio, una bebida que es el tablón — nadie lo esperaba, hasta el momento ajá.\n\nDentro: un libro mágico desplegable, una oficina en la playa, un retrato que actúa un teatrillo, limpiar como juego, un espacio como miniapp. Muchos ángulos: vida, aprender, decidir, el mundo, animarte.\n\nImaginación, no rigidez. Vuelo libre, no ansiedad. Calma, renacimiento, playa cálida.\n\nAbrid la puerta de la imaginación de todos.', 'pt': 'A criatividade mora nos detalhes: um avatar que troca de roupa todo dia, um coco que é o botão de atualizar, uma flor que é elogio, uma bebida que é o mural — ninguém esperava, até o momento ahá.\n\nDentro: um livro mágico que se levanta, um escritório na praia, um retrato encenando um teatrinho, limpeza como jogo, um espaço como miniapp. Muitos ângulos: vida, aprender, decidir, o mundo, animar-se.\n\nImaginação, não rigidez. Voo livre, não ansiedade. Calma, renascimento, praia quente.\n\nAbram a porta da imaginação de todos.'}
KEYWORDS='Muse, Muse spaces, Muse玩法, Muse空間, personal AI agent, AI agent spaces, prompt templates, AI productivity, second brain, life OS, agent workflows, multi-agent, AI companion, creative coding, 個人AI, AIエージェント, 개인 AI, AI ส่วนตัว, личный ИИ, ذكاء اصطناعي شخصي, IA personal, IA pessoal'
EXAMPLE={
 'zh': """## 示例：花是点赞，脚印是踩（照着做一遍）

不用先读完72条。拿第47条练一次手，全程三步：

1. **复制**下面这段（网站上点卡片里的「复制玩法」也一样）。
2. **粘贴**给你的 Muse，发送。不用改字，不用填空。
3. **看结果**：你会得到一个空间，顶栏有一朵花和一只脚印——点花是喜欢，点脚印是不喜欢，不用写小作文。真用7天，喜欢就收录，不喜欢就不再推。

```text
请为我建一个 Muse 空间：「花是点赞，脚印是踩」。机制：空间顶栏一朵花点一下是喜欢，一只脚印点一下是不喜欢；好坏不用写小作文，喜欢和不喜欢一眼分清。要求：首屏一句大字、最多3张要办卡；候选只提名、我二选收录或不再推；没抓到的数据标空不编造；只读公开信息，不登录不下单；完成回读确认。先给我最小可用版。
```

其余71条同理：挑最心动的一条，复制，粘贴，试7天。网站版（可搜索、点一下复制）：https://helix1998.github.io/muse-72-ways/
""",
 'en': """## Example: a flower means like, a footprint means dislike (try it once)

Do not read all 72 first. Practise with play 47, in three steps:

1. **Copy** the block below (or tap "Copy" on its card on the website).
2. **Paste** it to your Muse and send. Change nothing, fill in nothing.
3. **See the result**: a space with a flower and a footprint in its top bar — tap the flower for like, the footprint for dislike, no essay needed. Use it for 7 days, then keep it or never show it again.

```text
Build me a Muse space: "a flower means like, a footprint means dislike". Mechanism: a flower in the top bar means like, a footprint means dislike; no essay needed, like and dislike are clear at a glance. Rules: one big line and at most 3 action cards on the first screen; nominate candidates only, I choose keep or never-show-again; mark missing data empty, never invent; public read-only sources, no login, no ordering; read back to verify. Start with the smallest usable version.
```

The other 71 work the same way: pick the one that moves you, copy, paste, try 7 days. Website (searchable, one-tap copy): https://helix1998.github.io/muse-72-ways/
""",
}

def load(lang):
    with open(os.path.join(ROOT,'data',f'plays.{lang}.json'),encoding='utf-8') as f: return json.load(f)
def readme(lang):
    name,title,tag,copy,prompt=LANGS[lang]; d=load(lang)
    assert len(d['categories'])==9 and len(d['plays'])==72,(lang,len(d['categories']),len(d['plays']))
    nav=' · '.join(f'[{LANGS[l][0]}](README{"" if l=="en" else "."+l}.md)' for l in LANGS)
    out=[f'# {title}\n',f'> {tag}\n','> **先玩一个 / Play one first:** 挑最心动的一条复制给你的 Muse，7天后只留真用上的。玩出新花样欢迎提 Issue 分享；觉得有用点 Star。支持见文末 Support / 支持（咖啡收款未设置，暂不能收款）。\n',nav+'\n', INTRO[lang]+'\n',
    '**Unofficial community playbook.** 72 copy-ready Muse space ideas: life OS, daily series, learning labs, knowledge curation, decision governance, multi-agent teams, visual worlds, automation, and creative experiments. Each play ships with a mechanism, why it is fun, and a prompt skeleton you can paste to your own Muse. Creativity lives in details: an avatar that changes clothes daily, a coconut that is the refresh button, a flower that means praise, a drink that is the message board — small aha moments nobody expected, until they see it.\n',
    f'**Keywords:** {KEYWORDS}\n','## How to use / 玩法\n1. Pick one play. 2. Copy its prompt skeleton. 3. Replace nothing — the skeleton already carries guardrails: nominate-only candidates, keep-or-never-show-again veto, empty-not-invented data, read-only public sources, verify by reading back. 4. Pilot small; keep, merge, or close after a week.\n', EXAMPLE.get(lang,'')]
    for ci,cat in enumerate(d['categories']):
        out.append(f'## {ci+1}. {cat}\n')
        for i in range(8):
            n=ci*8+i+1; t,mech,why=d['plays'][ci*8+i]
            out.append(f'### {n:02d}. {t}\n- **{mech}**\n- {why}\n- {copy}:\n\n```text\n{prompt.format(title=t,mech=mech)}\n```\n')
    out.append('## Community inspiration sources\nEight plays in this edition were distilled from public, read-only study of the Muse community board 2.5ちゃんねる (25ch.jp) on 2026-12-29: conclusion-first notes https://25ch.jp/thread/32253 · the one unclosed tab https://25ch.jp/thread/32222 · delivery prediction https://25ch.jp/thread/32227 and https://25ch.jp/thread/32232 · character anchor https://25ch.jp/thread/32258 · code-animated theatre https://25ch.jp/thread/32223 · empty-result and error-context checks https://25ch.jp/thread/32232 and https://25ch.jp/thread/32252 · spec-aligned pricing https://25ch.jp/thread/32259 · space playmates https://25ch.jp/thread/32262 . Mechanisms were rewritten in our own words; no private information is included.\n')
    out.append('## Support / 支持\nIf these 72 ways gave you an aha moment, a small coffee keeps the beach open. Buy Me a Coffee: https://buymeacoffee.com/helix1998 (page live, payout not set up yet — tips cannot be received until payout is configured). 爱发电 Afdian: https://afdian.com/a/helix1998 . No pressure, no subscription required; starring and sharing a new play helps just as much.\n')
    out.append('## FAQ\n**What is this?** A multilingual, copy-ready catalog of 72 Muse space patterns in 10 languages.\n\n**Is it official?** No. Unofficial community templates, not affiliated with Meta.\n\n**Can I use it commercially?** Not by default — MIT-NC (MIT-style, NonCommercial). Want to use it commercially? Contact the author for a commercial licence: [open a 商用授权 issue](https://github.com/helix1998/muse-72-ways/issues/new?title=%5B%E5%95%86%E7%94%A8%E6%8E%88%E6%9D%83%5D) (say what you want to build, where it will be sold/used, and the scale). See LICENSE.\n\n**可以商用吗？** 默认不可以——MIT-NC（非商业）。想商用可以联系作者谈授权：[点这里留言](https://github.com/helix1998/muse-72-ways/issues/new?title=%5B%E5%95%86%E7%94%A8%E6%8E%88%E6%9D%83%5D)，写清想做什么、用在哪、规模多大。\n\n**How do I cite it?** See CITATION.cff.\n')
    return '\n'.join(out)
for lang in LANGS:
    fn='README.md' if lang=='en' else f'README.{lang}.md'
    with open(os.path.join(ROOT,fn),'w',encoding='utf-8') as f: f.write(readme(lang))
    print(fn,'ok')
