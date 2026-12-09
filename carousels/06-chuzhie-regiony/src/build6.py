"""Карусель 06: «Заявка в три раза дешевле средней». Крупный шрифт для телефона."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
CSS6 = CSS + """
.body{font-size:46px;line-height:1.28}
.hl{background:#3DBDA3;color:#07100E;padding:4px 14px 0;border-radius:12px;display:inline-block;line-height:1}
"""
PLUM_BG = "linear-gradient(165deg,#07100E 0%,#1A1420 55%,#2E1C24 100%)"
NAVY_BG = "linear-gradient(165deg,#07100E 0%,#0A1E2C 55%,#0E3550 100%)"
ORANGE_DK = "#B8401F"
TEAL_DK = "#0F7F6B"


def doc(cls, inner, glows="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS6}</style></head>
<body><div class="s {cls}" style="{style}">{glows}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 60px rgba(0,0,0,.45))">'


slides = {}

# 01 Обложка
slides[1] = doc("dark", f"""
 <div style="display:flex;align-items:center;gap:14px;align-self:flex-start;border:1px solid rgba(243,245,244,.3);border-radius:100px;padding:14px 28px">
  <span style="width:12px;height:12px;border-radius:50%;background:{ORANGE}"></span>
  <span class="cap" style="font-weight:500;color:rgba(243,245,244,.85)">Цена заявки</span></div>
 <h2 style="font-size:112px;line-height:1.04;margin-top:340px;max-width:940px">Заявка в&nbsp;<span class="hl">три&nbsp;раза</span> дешевле средней</h2>
 <p class="body" style="max-width:780px;color:rgba(243,245,244,.85)">Прежде чем радоваться, откройте CRM.</p>
 <div style="margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between">
  <div style="background:rgba(10,22,19,.88);border:1px solid rgba(243,245,244,.16);border-radius:24px;padding:28px 34px;display:flex;flex-direction:column;gap:14px">
   <div style="display:flex;align-items:center;gap:22px"><span class="cap" style="color:rgba(243,245,244,.6);width:300px">средняя заявка</span><span class="mono" style="font-weight:700;font-size:58px;color:{ORANGE}">≈$16</span></div>
   <div style="height:1px;background:rgba(243,245,244,.16)"></div>
   <div style="display:flex;align-items:center;gap:22px"><span class="cap" style="color:rgba(243,245,244,.6);width:300px">из&nbsp;одного региона</span><span class="mono" style="font-weight:700;font-size:58px;color:{TEAL}">≈$5</span></div>
  </div>
  <span style="font-size:38px;font-weight:600">Листайте →</span>
 </div>""", f"""
 <div class="glow" style="top:-260px;right:-260px;width:1000px;height:1000px;background:radial-gradient(circle,rgba(255,138,91,.34) 0%,rgba(7,16,14,0) 66%)"></div>
 <div class="glow" style="bottom:-380px;left:-280px;width:900px;height:900px;background:radial-gradient(circle,rgba(61,189,163,.3) 0%,rgba(7,16,14,0) 70%)"></div>
 {obj("tag.png", "right:-60px;top:-30px;width:430px;transform:rotate(14deg)")}""", f"background:{PLUM_BG}")


# 02 Отчёт
def big(n, t, c, border):
    return f'''<div class="card" style="border-top:8px solid {border};display:flex;flex-direction:column;gap:14px">
  <span class="mono" style="font-weight:700;font-size:150px;line-height:1;color:{c}">{n}</span>
  <span style="font-size:40px;line-height:1.2;color:#35423F">{t}</span></div>'''
slides[2] = doc("light", f"""{top('Отчёт', 2)}
<h2>В&nbsp;отчёте праздник</h2>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:auto">
 {big('≈$16', 'средняя заявка по&nbsp;проекту', ORANGE_DK, ORANGE)}
 {big('≈$5', 'заявка из&nbsp;одного региона', TEAL_DK, TEAL)}
</div>
<p class="body" style="margin-top:auto">Заявок стало больше, средняя цена пошла вниз. Все довольны, кроме отдела продаж.</p>""", LIGHT_GLOWS)


# 03 Реплика менеджера
def phones():
    out = []
    for i in range(10):
        miss = i < 7
        c = ORANGE if miss else TEAL
        bg = "rgba(255,138,91,.12)" if miss else "rgba(61,189,163,.16)"
        x = ('<span style="position:absolute;width:110px;height:7px;background:%s;border-radius:4px;transform:rotate(-45deg)"></span>' % ORANGE) if miss else ""
        out.append(f'<div style="position:relative;width:150px;height:150px;border-radius:28px;background:{bg};display:flex;align-items:center;justify-content:center">{ico(PHONE, 72, c)}{x}</div>')
    return '<div style="display:grid;grid-template-columns:repeat(5,150px);gap:24px;justify-content:space-between">' + "".join(out) + "</div>"
slides[3] = doc("dark", f"""{top('Отдел продаж', 3)}
<h2 style="font-size:84px;line-height:1.02;text-transform:none">«Из&nbsp;10&nbsp;запросов 7&nbsp;не&nbsp;берут трубку. Ребята, это крик души»</h2>
<div style="margin-top:auto">{phones()}</div>
<p class="body" style="color:rgba(243,245,244,.75)">Менеджер по&nbsp;продажам клиента, общий чат с&nbsp;агентством.</p>""", DARK_GLOWS)


# 04 Аукцион
slides[4] = doc("dark", f"""{top('Почему дёшево', 4)}
<h2 style="max-width:900px">Цену клика задаёт аукцион</h2>
<p class="body" style="max-width:560px">В&nbsp;регионе никто, кроме вас, не&nbsp;рекламируется. Клик стоит копейки, и&nbsp;площадка охотно льёт туда трафик.</p>
<div class="blk" style="margin-top:auto;background:rgba(10,22,19,.85);border:1px solid rgba(243,245,244,.16)"><span class="cap" style="color:{TEAL}">Где так бывает</span>
 <p style="font-size:44px;line-height:1.26;margin-top:16px">Директ, Google и&nbsp;Инстаграм ведут себя одинаково: дешёвый аукцион забирает бюджет первым.</p></div>""",
                obj("gavel.png", "right:-80px;top:470px;width:420px;transform:rotate(-8deg)"), f"background:{NAVY_BG}")


# 05 Почему там пусто
def who(cap, capc, t, border):
    return f'''<div class="card" style="border-left:10px solid {border};display:flex;flex-direction:column;gap:12px">
  <span class="cap" style="color:{capc}">{cap}</span>
  <p style="font-size:44px;line-height:1.22;color:#1B2725">{t}</p></div>'''
slides[5] = doc("light", f"""{top('Почему там пусто', 5)}
<h2>Спрос есть везде. Покупатель нет</h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:10px">
 {who('Ваш клиент', TEAL_DK, 'Ищет новое, с&nbsp;гарантией, и&nbsp;готов платить нормальную цену', TEAL)}
 {who('Заявка из&nbsp;дешёвого региона', ORANGE_DK, 'Ищет подешевле или б/у, чтобы заказать издалека и&nbsp;дочинить самому', ORANGE)}
</div>
<p class="body" style="margin-top:auto">Оставить заявку ему ничего не&nbsp;стоит. Купить у&nbsp;вас он&nbsp;не&nbsp;собирается.</p>""", LIGHT_GLOWS)


# 06 Слышит / на деле, с фото
def side(cap, c, t):
    return f'''<div style="background:rgba(10,22,19,.88);border:1px solid rgba(243,245,244,.16);border-radius:26px;padding:30px 36px;display:flex;flex-direction:column;gap:12px">
  <span class="cap" style="color:{c}">{cap}</span>
  <p style="font-size:46px;line-height:1.18">{t}</p></div>'''
slides[6] = doc("dark", f"""{top('Две стороны стола', 6)}
<div style="display:flex;flex-direction:column;gap:20px;margin-top:auto">
 {side('Собственник слышит', TEAL, '«Заявка подешевела втрое, реклама наконец разогналась»')}
 {side('На&nbsp;деле', ORANGE, 'В&nbsp;отчёте праздник, а&nbsp;у&nbsp;менеджера автоответчики')}
</div>""", """<img src="img/face.jpg" alt="" style="position:absolute;left:0;top:150px;width:1080px;height:800px;object-fit:cover;object-position:50% 2%">
<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(180deg,#07100E 0%,#07100E 11%,rgba(7,16,14,0) 17%,rgba(7,16,14,0) 42%,rgba(7,16,14,.92) 60%,#07100E 67%)"></div>""")


# 07 Норма и аномалия
slides[7] = doc("light", f"""{top('Норма и аномалия', 7)}
<h2>Дешевле бывает по&#8209;разному</h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:auto">
 <div class="card" style="border-top:8px solid {TEAL}"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="cap" style="color:{TEAL_DK}">Нормально</span><span class="mono" style="font-weight:700;font-size:64px;color:{TEAL_DK}">−10–30%</span></div>
  <p style="font-size:42px;line-height:1.24;margin-top:14px">Оффер, посадочная, УТП сильнее рынка, работа с&nbsp;конверсией. Цена снижается постепенно, качество то&nbsp;же.</p></div>
 <div class="card" style="border-top:8px solid {ORANGE}"><div style="display:flex;justify-content:space-between;align-items:baseline"><span class="cap" style="color:{ORANGE_DK}">Аномалия</span><span class="mono" style="font-weight:700;font-size:64px;color:{ORANGE_DK}">×3</span></div>
  <p style="font-size:42px;line-height:1.24;margin-top:14px">Один регион или одна площадка вдруг дают заявку в&nbsp;разы дешевле остальных.</p></div>
</div>""", LIGHT_GLOWS)


# 08 Слом ритма
slides[8] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS6}</style></head><body>
<div class="s" style="background:{ORANGE};color:#07100E">
 <div class="in">
  <div class="top"><span class="lab" style="background:#07100E;color:{ORANGE}">Запомнить</span><span class="cnt" style="color:rgba(7,16,14,.6)">08 / 10</span></div>
  <h2 style="font-size:126px;line-height:.98;margin-top:auto;margin-bottom:auto">Чем дешевле заявка, тем внимательнее к&nbsp;ней</h2>
 </div>
</div></body></html>"""


# 09 Что проверяю
def chk(n, t):
    return f'''<div class="card" style="display:flex;align-items:center;gap:28px;padding:28px 36px">
 <span class="mono" style="font-weight:700;font-size:60px;color:{TEAL_DK};min-width:80px">{n}</span>
 <span style="font-size:39px;line-height:1.2;color:#1B2725">{t}</span></div>'''
slides[9] = doc("light", f"""{obj("lens.png", "right:-60px;top:190px;width:330px;transform:rotate(8deg)")}{top('Что проверяю', 9)}
<h2 style="max-width:640px">Когда заявка в&nbsp;разы дешевле</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:auto">
 {chk('01', 'Город у&nbsp;каждой заявки в&nbsp;CRM и&nbsp;отчёт по&nbsp;регионам, а&nbsp;не&nbsp;средний')}
 {chk('02', 'Сколько таких заявок дошло до&nbsp;КП и&nbsp;договора')}
 {chk('03', 'Причины отказов по&nbsp;региону: «не&nbsp;отвечает», «дорого», «не&nbsp;наш товар»')}
 {chk('04', 'На&nbsp;чём учится автостратегия: на&nbsp;любой форме или на&nbsp;целевой заявке')}
</div>""", LIGHT_GLOWS)


# 10 Финал
slides[10] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS6}</style></head><body>
<div class="s dark" style="background:{PLUM_BG}">
 <div class="glow" style="top:-220px;right:-240px;width:900px;height:900px;background:radial-gradient(circle,rgba(255,138,91,.32) 0%,rgba(7,16,14,0) 66%)"></div>
 <div class="glow" style="bottom:-360px;left:-260px;width:860px;height:860px;background:radial-gradient(circle,rgba(61,189,163,.3) 0%,rgba(7,16,14,0) 70%)"></div>
 {obj("tag.png", "right:40px;top:60px;width:300px;transform:rotate(-12deg)")}
 <div class="in" style="justify-content:space-between">
  <div style="display:flex;flex-direction:column;gap:22px;max-width:640px">
   <span class="cap" style="color:{ORANGE};font-weight:500;letter-spacing:.1em">Разберу ваш случай</span>
   <h2 style="font-size:92px;line-height:.96">Где дешёвые заявки, а&nbsp;где клиенты</h2>
  </div>
  <p style="font-size:48px;line-height:1.25;color:rgba(243,245,244,.9)">Пришлите выгрузку заявок за&nbsp;месяц с&nbsp;городами. Покажу, какой регион приносит продажи, а&nbsp;какой только цифры в&nbsp;отчёт.</p>
  <div style="background:linear-gradient(135deg,rgba(255,138,91,.2),rgba(61,189,163,.18));border:1px solid rgba(243,245,244,.18);border-radius:26px;padding:40px;display:flex;flex-direction:column;gap:26px">
   <div style="display:flex;flex-direction:column;gap:8px">
    <span style="font-size:46px;font-weight:700">Владимир Веселов</span>
    <span style="font-size:36px;color:rgba(243,245,244,.75)">Считаю, откуда приходят деньги, а&nbsp;не&nbsp;клики</span>
   </div>
   <div style="display:flex;align-items:center;justify-content:space-between;gap:20px">
    <span class="mono" style="font-size:28px;color:rgba(243,245,244,.6)">vveselov.pro<br>пока в&nbsp;разработке</span>
    <span style="background:{TEAL};color:#07100E;font-weight:700;font-size:36px;padding:20px 38px;border-radius:12px;white-space:nowrap">@vv_marketing_bot</span>
   </div>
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
