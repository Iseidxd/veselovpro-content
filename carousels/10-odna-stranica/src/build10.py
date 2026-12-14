"""Карусель 10: «Сначала узнайте, что продаёт». Крупный шрифт для телефона."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
CSS10 = CSS + """
.body{font-size:46px;line-height:1.28}
.hlb{background:linear-gradient(transparent 16%,#FF8A5B 16%,#FF8A5B 96%,transparent 96%);color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.hlt{background:linear-gradient(transparent 16%,#3DBDA3 16%,#3DBDA3 96%,transparent 96%);color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.nw{white-space:nowrap}
"""
VIOLET_BG = "linear-gradient(165deg,#07100E 0%,#141A33 55%,#1E2650 100%)"
GREEN_BG = "linear-gradient(165deg,#07100E 0%,#0B2620 60%,#0F3A30 100%)"
ORANGE_DK = "#B8401F"
TEAL_DK = "#0F7F6B"
BLUE_DK = "#1F4FC4"


def doc(cls, inner, glows="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS10}</style></head>
<body><div class="s {cls}" style="{style}">{glows}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 60px rgba(0,0,0,.35))">'


slides = {}

# 01 Обложка
slides[1] = doc("dark", f"""
 <div class="top"><span class="lab">Кейс</span></div>
 <h2 style="font-size:118px;line-height:1.16;max-width:900px;margin-top:30px">Сайт под каждое направление <span class="hlb">или реклама сразу?</span></h2>
 <p class="body" style="max-width:620px">Как я запустил B2B-компанию за&nbsp;недели, а&nbsp;не&nbsp;за&nbsp;месяцы</p>
 <div style="margin-top:auto;display:flex;justify-content:flex-end"><span style="font-size:38px;font-weight:700">Листайте →</span></div>
""", f"""{obj("rocket.png", "right:-40px;bottom:150px;width:430px")}
<div class="glow" style="top:-260px;right:-260px;width:1000px;height:1000px;background:radial-gradient(circle,rgba(255,138,91,.3) 0%,rgba(7,16,14,0) 66%)"></div>""", f"background:{VIOLET_BG}")


# 02 Дилемма
slides[2] = doc("light", f"""{top('Частая мысль', 2)}
<div class="card" style="border-left:12px solid {ORANGE_DK};padding:44px 48px">
 <p style="font-family:Oswald;font-weight:700;font-size:76px;line-height:1.08;text-transform:uppercase">«Давайте сначала сделаем сайт под каждое направление, а&nbsp;потом запустим рекламу»</p>
</div>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:22px">
 <p class="body">Логика понятная: зачем вести трафик на&nbsp;сырой сайт.</p>
 <p class="body"><b>Риск:</b> <span class="nw">2–3 месяца</span> пилятся страницы, а&nbsp;потом половина направлений не&nbsp;продаёт.</p>
</div>""", LIGHT_GLOWS)


# 03 Два пути
def path(cap, title, desc, c, on=False):
    bg = "rgba(61,189,163,.14)" if on else "rgba(10,22,19,.8)"
    bd = c if on else "rgba(243,245,244,.16)"
    return f'''<div style="background:{bg};border:2px solid {bd};border-radius:26px;padding:32px 38px;display:flex;flex-direction:column;gap:12px">
 <span class="cap" style="color:{c}">{cap}</span>
 <span style="font-size:52px;font-weight:800;line-height:1.1">{title}</span>
 <span style="font-size:38px;line-height:1.25;color:rgba(243,245,244,.75)">{desc}</span></div>'''


slides[3] = doc("dark", f"""{top('Что я&nbsp;предложил', 3)}
<div style="margin-top:70px;display:flex;flex-direction:column;gap:14px;padding:0 16px">
 <h2 style="font-size:88px;color:#07100E;max-width:900px">Не&nbsp;пять сайтов, а&nbsp;одна страница</h2>
</div>""", """<img src="img/face.jpg" alt="" style="position:absolute;left:45px;top:150px;width:990px;border-radius:32px">
<div style="position:absolute;left:45px;top:150px;width:990px;height:420px;border-radius:32px 32px 0 0;background:linear-gradient(180deg,rgba(255,255,255,.8) 0%,rgba(255,255,255,.55) 60%,rgba(255,255,255,0) 100%)"></div>""", "background:#07100E")


# 04 Как работает подмена
def sw(q, h, c):
    return f'''<div style="display:flex;align-items:center;gap:20px">
 <div class="card" style="flex:1;padding:24px 28px"><span class="cap" style="color:#4C5C58;font-size:24px">Ищет</span><p style="font-size:38px;margin-top:6px">{q}</p></div>
 <span style="font-size:52px;color:{c};font-weight:800">→</span>
 <div style="flex:1.15;background:{c};color:#fff;border-radius:26px;padding:24px 28px"><span class="cap" style="font-size:24px;color:rgba(255,255,255,.8)">Видит заголовок</span><p style="font-size:38px;font-weight:700;margin-top:6px">{h}</p></div></div>'''


slides[4] = doc("light", f"""{obj("browser.png", "right:-30px;top:170px;width:280px")}{top('Как это работает', 4)}
<h2 style="max-width:700px;font-size:74px">Одна страница говорит с&nbsp;каждым запросом</h2>\n<p style="font-size:38px;line-height:1.25;max-width:660px;color:#1B2725">MVP-страница (минимальная рабочая версия) с&nbsp;подменой заголовков</p>
<div style="display:flex;flex-direction:column;gap:20px;margin-top:auto">
 {sw('Товар А&nbsp;оптом', 'Товар А&nbsp;оптом с&nbsp;доставкой', TEAL_DK)}
 {sw('Товар Б&nbsp;для объекта', 'Товар Б&nbsp;под ваш объект', ORANGE_DK)}
 {sw('Товар В&nbsp;купить', 'Товар&nbsp;В от&nbsp;производителя', BLUE_DK)}
</div>""", LIGHT_GLOWS)


# 05 Счёт: первые три недели
def yy(k, v, c):
    return f'''<div style="display:flex;align-items:baseline;justify-content:space-between;border-bottom:1px solid rgba(243,245,244,.14);padding:24px 0">
 <span style="font-size:46px;color:rgba(243,245,244,.85)">{k}</span>
 <span class="mono" style="font-weight:700;font-size:92px;color:{c}">{v}</span></div>'''


slides[5] = doc("dark", f"""{top('Счёт', 5)}
<h2>Первые три недели</h2>
<div style="margin-top:auto">
 {yy('Расход', '$1&nbsp;180', '#F3F5F4')}
 {yy('Заявок', '42', TEAL)}
 {yy('Целевых', '27', TEAL)}
 {yy('Цена заявки', '≈$28', ORANGE)}
</div>
<p class="body">И&nbsp;первая оплата. Клиент: «Пришла первая оплата по&nbsp;рекламе».</p>""", "", f"background:{GREEN_BG}")


# 06 Шаг второй
def st(n, t):
    return f'''<div class="card" style="display:flex;align-items:center;gap:28px;padding:30px 38px">
 <span class="mono" style="font-weight:700;font-size:64px;color:{TEAL_DK};min-width:90px">{n}</span>
 <span style="font-size:44px;line-height:1.2">{t}</span></div>'''


slides[6] = doc("light", f"""{top('Шаг второй', 6)}
<h2>Теперь вкладываться прицельно, а&nbsp;не&nbsp;наугад</h2>
<div style="display:flex;flex-direction:column;gap:20px;margin-top:auto">
 {st('01', 'Цифры показали, какие направления тянут')}
 {st('02', 'Отдельная страница под главное направление')}
 {st('03', 'Потом под следующие, по&nbsp;очереди')}
</div>""", LIGHT_GLOWS)


# 07 Счёт после
slides[7] = doc("dark", f"""{top('Результат', 7)}
<h2 style="font-size:80px">После отдельных страниц, при том&nbsp;же бюджете</h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:22px">
 <div style="display:flex;align-items:baseline;gap:30px"><span class="osw" style="font-size:230px;line-height:.9;color:{TEAL}">+40%</span><span style="font-size:44px;line-height:1.2">заявок<br>в&nbsp;неделю</span></div>
 <p class="body" style="color:rgba(243,245,244,.7)">Было около 14, стало 20</p>
 <div style="display:flex;gap:22px">
  <div class="card" style="flex:1"><span class="cap" style="color:{ORANGE}">Конверсия главного</span><p class="mono" style="font-size:64px;font-weight:700;margin-top:10px">5% → 10%</p></div>
  <div class="card" style="flex:1"><span class="cap" style="color:{ORANGE}">Квалифицированных</span><p class="mono" style="font-size:64px;font-weight:700;margin-top:10px">16 из 35</p></div>
 </div>
</div>""", DARK_GLOWS)


# 08 Слом ритма (синий)
slides[8] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS10}</style></head><body>
<div class="s" style="background:{BLUE};color:#fff">
 <div class="in">
  <div class="top"><span class="lab" style="background:#fff;color:{BLUE}">Запомнить</span><span class="cnt" style="color:rgba(255,255,255,.7)">08 / 10</span></div>
  <h2 style="font-size:146px;line-height:.98;margin-top:auto;margin-bottom:auto">Сначала узнайте, что продаёт. Потом стройте страницы</h2>
 </div>
</div></body></html>"""


# 09 Слышит / на деле + где работает
def side(cap, c, t):
    return f'''<div class="card" style="border-left:10px solid {c};display:flex;flex-direction:column;gap:12px">
 <span class="cap" style="color:{c}">{cap}</span><p style="font-size:46px;line-height:1.18">{t}</p></div>'''


slides[9] = doc("light", f"""{top('Две стороны стола', 9)}
<div style="display:flex;flex-direction:column;gap:22px">
 {side('Собственник слышит', TEAL_DK, '«Сайт под каждое направление, это основательно»')}
 {side('На&nbsp;деле', ORANGE_DK, '<span class="nw">2–3 месяца</span> без единой заявки и&nbsp;страницы, которые могут не&nbsp;продавать')}
</div>
<div class="blk" style="margin-top:auto">
 <span class="cap" style="color:{TEAL}">Где работает</span>
 <p style="font-size:44px;line-height:1.22;margin-top:12px">В&nbsp;любой компании, где больше одного продукта или направления</p>
</div>""", LIGHT_GLOWS)


# 10 Финал с ботом
slides[10] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS10}</style></head><body>
<div class="s dark" style="background:{VIOLET_BG}">
 <div class="glow" style="top:-240px;right:-260px;width:950px;height:950px;background:radial-gradient(circle,rgba(45,108,246,.4) 0%,rgba(7,16,14,0) 66%)"></div>
 {obj("browser.png", "right:-50px;top:170px;width:300px;transform:rotate(8deg)")}
 <div class="in" style="justify-content:space-between">
  <div class="top"><span class="lab">С&nbsp;чего начать</span><span class="cnt">10 / 10</span></div>
  <div style="display:flex;flex-direction:column;gap:26px;max-width:740px">
   <h2 style="font-size:100px;line-height:1">Несколько направлений и&nbsp;непонятно, что выстрелит?</h2>
   <p class="body">Пришлите ссылку на&nbsp;сайт и&nbsp;список направлений. Скажу, с&nbsp;чего начать.</p>
  </div>
  <div style="display:flex;flex-direction:column;gap:22px">
   <div style="background:{TEAL};color:#07100E;border-radius:22px;padding:30px 36px;font-size:56px;font-weight:800;text-align:center">@vv_marketing_bot</div>
   <div style="display:flex;justify-content:space-between;align-items:center;font-size:32px;color:rgba(243,245,244,.7)">
    <span>Владимир Веселов</span><span class="mono">vveselov.pro · пока в&nbsp;разработке</span></div>
  </div>
 </div>
</div></body></html>"""

only = [int(a) for a in sys.argv[1:]] or sorted(slides)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    for n in only:
        path = os.path.join(HERE, f"s{n:02d}.html")
        open(path, "w", encoding="utf-8").write(slides[n])
        pg.goto("file://" + path)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        ov = pg.evaluate("(()=>{const r=document.querySelector('.in');return r?r.scrollHeight-r.clientHeight:0})()")
        pg.screenshot(path=os.path.join(OUT, f"{n:02d}.png"))
        print(n, "overflow", ov)
    b.close()
