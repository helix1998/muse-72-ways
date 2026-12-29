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
KEYWORDS='Muse, Muse spaces, Muse玩法, Muse空間, personal AI agent, AI agent spaces, prompt templates, AI productivity, second brain, life OS, agent workflows, multi-agent, AI companion, creative coding, 個人AI, AIエージェント, 개인 AI, AI ส่วนตัว, личный ИИ, ذكاء اصطناعي شخصي, IA personal, IA pessoal'
def load(lang):
    with open(os.path.join(ROOT,'data',f'plays.{lang}.json'),encoding='utf-8') as f: return json.load(f)
def readme(lang):
    name,title,tag,copy,prompt=LANGS[lang]; d=load(lang)
    assert len(d['categories'])==9 and len(d['plays'])==72,(lang,len(d['categories']),len(d['plays']))
    nav=' · '.join(f'[{LANGS[l][0]}](README{"" if l=="en" else "."+l}.md)' for l in LANGS)
    out=[f'# {title}\n',f'> {tag}\n',nav+'\n',
    '**Unofficial community playbook.** 72 copy-ready Muse space ideas: life OS, daily series, learning labs, knowledge curation, decision governance, multi-agent teams, visual worlds, automation, and creative experiments. Each play ships with a mechanism, why it is fun, and a prompt skeleton you can paste to your own Muse. Creativity lives in details: an avatar that changes clothes daily, a coconut that is the refresh button, a flower that means praise, a drink that is the message board — small aha moments nobody expected, until they see it.\n',
    f'**Keywords:** {KEYWORDS}\n','## How to use / 玩法\n1. Pick one play. 2. Copy its prompt skeleton. 3. Replace nothing — the skeleton already carries guardrails: nominate-only candidates, keep-or-never-show-again veto, empty-not-invented data, read-only public sources, verify by reading back. 4. Pilot small; keep, merge, or close after a week.\n']
    for ci,cat in enumerate(d['categories']):
        out.append(f'## {ci+1}. {cat}\n')
        for i in range(8):
            n=ci*8+i+1; t,mech,why=d['plays'][ci*8+i]
            out.append(f'### {n:02d}. {t}\n- **{mech}**\n- {why}\n- {copy}:\n\n```text\n{prompt.format(title=t,mech=mech)}\n```\n')
    out.append('## Community inspiration sources\nEight plays in this edition were distilled from public, read-only study of the Muse community board 2.5ちゃんねる (25ch.jp) on 2026-12-29: conclusion-first notes https://25ch.jp/thread/32253 · the one unclosed tab https://25ch.jp/thread/32222 · delivery prediction https://25ch.jp/thread/32227 and https://25ch.jp/thread/32232 · character anchor https://25ch.jp/thread/32258 · code-animated theatre https://25ch.jp/thread/32223 · empty-result and error-context checks https://25ch.jp/thread/32232 and https://25ch.jp/thread/32252 · spec-aligned pricing https://25ch.jp/thread/32259 · space playmates https://25ch.jp/thread/32262 . Mechanisms were rewritten in our own words; no private information is included.\n')
    out.append('## FAQ\n**What is this?** A multilingual, copy-ready catalog of 72 Muse space patterns in 10 languages.\n\n**Is it official?** No. Unofficial community templates, not affiliated with Meta.\n\n**Can I use it commercially?** No — MIT-NC (MIT-style, NonCommercial). See LICENSE.\n\n**How do I cite it?** See CITATION.cff.\n')
    return '\n'.join(out)
for lang in LANGS:
    fn='README.md' if lang=='en' else f'README.{lang}.md'
    with open(os.path.join(ROOT,fn),'w',encoding='utf-8') as f: f.write(readme(lang))
    print(fn,'ok')
