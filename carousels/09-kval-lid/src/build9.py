"""Карусель 09: «Декабрь забит на 90%. Что делать с рекламой?». Крупный шрифт для телефона."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
CSS9 = CSS + """
.body{font-size:46px;line-height:1.28}
.hlb{background:linear-gradient(transparent 16%,#3DBDA3 16%,#3DBDA3 96%,transparent 96%);color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.hlo{background:linear-gradient(transparent 16%,#FF8A5B 16%,#FF8A5B 96%,transparent 96%);color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.nw{white-space:nowrap}
"""
SEA_BG = "linear-gradient(165deg,#07100E 0%,#0A2230 55%,#0E3A48 100%)"
GREEN_BG = "linear-gradient(165deg,#07100E 0%,#0B2620 60%,#0F3A30 100%)"
ORANGE_DK = "#B8401F"
TEAL_DK = "#0F7F6B"


def doc(cls, inner, glows="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS9}</style></head>
<body><div class="s {cls}" style="{style}">{glows}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 60px rgba(0,0,0,.35))">'


slides = {}

# 01 Обложка с фото
slides[1] = doc("dark", f"""
 <div class="top"><span class="lab">Из практики</span></div>
 <h2 style="font-size:104px;line-height:1.18;max-width:960px;margin-top:0">Декабрь забит на&nbsp;90%. <span class="hlb">Урезать рекламу?</span></h2>
 <div style="margin-top:auto;display:flex;justify-content:flex-end">
  <span style="font-size:38px;font-weight:700;background:rgba(7,16,14,.75);padding:14px 26px;border-radius:14px">Листайте →</span>
 </div>""", """<img src="img/face.jpg" alt="" style="position:absolute;left:-10px;top:10px;width:1100px">
<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(180deg,rgba(7,16,14,.96) 0%,rgba(7,16,14,.9) 26%,rgba(7,16,14,.35) 40%,rgba(7,16,14,0) 48%)"></div>""")


# 02 Реплика собственника
slides[2] = doc("light", f"""{top('Сообщение', 2)}
<span class="cap" style="color:{TEAL_DK}">Собственник, 25 ноября</span>
<div class="card" style="border-left:12px solid {TEAL};padding:44px 48px">
 <p style="font-family:Oswald;font-weight:700;font-size:82px;line-height:1.08;text-transform:uppercase">«У&nbsp;меня декабрь на&nbsp;90% заполнен. Как лучше поступить?»</p>
</div>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:24px">
 <p class="body">У&nbsp;него два продукта: большой, с&nbsp;крупным чеком, и&nbsp;малый, попроще.</p>
 <p class="body">Первая мысль: урезать бюджет, раз продавать нечего. Я&nbsp;так и&nbsp;предложил одним из&nbsp;вариантов.</p>
</div>""", LIGHT_GLOWS)


# 03 Счёт свободных окон: 31 клетка декабря
def cal(free, color):
    cells = []
    for d in range(1, 32):
        on = d in free
        bg = color if on else "rgba(243,245,244,.1)"
        fg = "#07100E" if on else "rgba(243,245,244,.35)"
        cells.append(f'<div style="width:104px;height:52px;border-radius:10px;background:{bg}"></div>')
    return '<div style="display:grid;grid-template-columns:repeat(8,104px);gap:10px">' + "".join(cells) + "</div>"


def cal_block(name, n, free, color):
    return f'''<div style="display:flex;flex-direction:column;gap:16px">
 <div style="display:flex;align-items:baseline;justify-content:space-between"><span style="font-size:46px;font-weight:700">{name}</span>
 <span class="mono" style="font-weight:700;font-size:110px;color:{color};line-height:1">{n}</span></div>
 {cal(free, color)}</div>'''


slides[3] = doc("dark", f"""{top('Счёт', 3)}
<h2 style="font-size:80px">Свободные окна в&nbsp;декабре</h2>
<div style="display:flex;flex-direction:column;gap:40px;margin-top:auto">
 {cal_block('Большой продукт', 4, {9, 16, 22, 29}, ORANGE)}
 {cal_block('Малый продукт', 13, {2, 3, 4, 8, 9, 10, 15, 16, 17, 22, 23, 24, 30}, TEAL)}
</div>
<p class="body" style="color:rgba(243,245,244,.7)">Собственник: «У&nbsp;меня глаза заболели». А&nbsp;продавать как раз есть что.</p>""", DARK_GLOWS)


# 04 Почему малый пустой
def prod(cap, t, mark, c, d):
    return f'''<div class="card" style="display:flex;align-items:center;gap:32px;padding:34px 40px">
 <span class="osw" style="font-size:96px;line-height:1;color:{c};width:80px;text-align:center">{mark}</span>
 <div style="display:flex;flex-direction:column;gap:8px"><span class="cap" style="color:{c}">{cap}</span>
 <span style="font-size:50px;font-weight:800;line-height:1.1">{t}</span>
 <span style="font-size:36px;color:#4C5C58;line-height:1.2">{d}</span></div></div>'''


slides[4] = doc("light", f"""{top('Почему', 4)}
<h2>Малый продукт маркетинг просто не&nbsp;видел</h2>
<div style="display:flex;flex-direction:column;gap:24px;margin-top:auto">
 {prod('Большой продукт', 'Целевая заявка', '✓', TEAL_DK, 'на&nbsp;неё учится реклама, по&nbsp;ней KPI')}
 {prod('Малый продукт', '«Нецелевая»', '✕', ORANGE_DK, 'в&nbsp;отчёте её&nbsp;как будто нет')}
</div>
<p class="body">Реклама искала клиентов туда, где окон почти нет. А&nbsp;малый простаивал.</p>""", LIGHT_GLOWS)


# 05 Слышит / на деле
def side(cap, c, t):
    return f'''<div class="card" style="border-left:10px solid {c};display:flex;flex-direction:column;gap:14px">
 <span class="cap" style="color:{c}">{cap}</span><p style="font-size:52px;line-height:1.18">{t}</p></div>'''


slides[5] = doc("dark", f"""{top('Две стороны стола', 5)}
<h2>Забит не&nbsp;весь бизнес, а&nbsp;один продукт</h2>
<div style="display:flex;flex-direction:column;gap:26px;margin-top:auto">
 {side('Собственник слышит', TEAL, '«Декабрь забит, рекламу можно притормозить»')}
 {side('На&nbsp;деле', ORANGE, 'Забит один продукт. Второй простаивает, потому что маркетинг его не&nbsp;видит')}
</div>""", "", f"background:{SEA_BG}")


# 06 Что сделали
def step(n, t, c):
    return f'''<div style="display:flex;align-items:center;gap:30px;border-bottom:1px solid rgba(243,245,244,.14);padding:28px 0">
 <span class="mono" style="font-weight:700;font-size:64px;color:{c};min-width:90px">{n}</span>
 <span style="font-size:48px;line-height:1.18;font-weight:600">{t}</span></div>'''


slides[6] = doc("dark", f"""{top('Решение', 6)}
<h2>Что мы с&nbsp;командой согласовали 3&nbsp;декабря</h2>
<div style="margin-top:auto">
 {step('01', 'Рекламу большого продукта перевели на&nbsp;январь', TEAL)}
 {step('02', 'Для малого ввели отдельную целевую заявку', TEAL)}
 {step('03', '<span class="nw">1,5–2</span> малых заявки считаем как одну большую', ORANGE)}
</div>""", "", f"background:{GREEN_BG}")


# 07 Без коэффициента
def rep(cap, c, rows, verdict):
    r = "".join(f'<div style="display:flex;justify-content:space-between;font-size:38px;padding:8px 0"><span>{k}</span><span class="mono" style="font-weight:700">{v}</span></div>' for k, v in rows)
    return f'''<div class="card" style="flex:1;border-top:10px solid {c};display:flex;flex-direction:column;gap:10px;padding:32px 34px">
 <span class="cap" style="color:{c};font-size:26px">{cap}</span>{r}
 <span style="margin-top:10px;font-size:40px;font-weight:800;color:{c}">{verdict}</span></div>'''


slides[7] = doc("light", f"""{obj("scales.png", "right:-60px;top:140px;width:330px")}{top('Главное', 7)}
<h2 style="max-width:600px;font-size:82px">Без третьего пункта ничего бы не&nbsp;вышло</h2>
<p class="body" style="max-width:640px">Бюджет на&nbsp;малый продукт, а&nbsp;цели прежние. Что покажет отчёт?</p>
<div style="display:flex;gap:22px;margin-top:auto">
 {rep('Цели прежние', ORANGE_DK, [('Малые заявки', '2'), ('Целевые', '0')], 'Реклама «провалилась»')}
 {rep('С коэффициентом', TEAL_DK, [('Малые заявки', '2'), ('Целевые', '1')], 'KPI честный')}
</div>""", LIGHT_GLOWS)


# 08 Слом ритма (оранжевый)
slides[8] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS9}</style></head><body>
<div class="s" style="background:{ORANGE};color:#07100E">
 <div class="in">
  <div class="top"><span class="lab" style="background:#07100E;color:{ORANGE}">Запомнить</span><span class="cnt" style="color:rgba(7,16,14,.6)">08 / 10</span></div>
  <h2 style="font-size:142px;line-height:.98;margin-top:auto;margin-bottom:auto">Поменялась загрузка, поменяйте целевую заявку</h2>
 </div>
</div></body></html>"""


# 09 Другая ниша: ремонт
slides[9] = doc("light", f"""{obj("roller.png", "right:-50px;top:150px;width:300px;transform:rotate(-8deg)")}{top('В&nbsp;любой нише', 9)}
<h2 style="max-width:620px;font-size:80px">Так бывает везде, где есть крупный и&nbsp;мелкий чек</h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:auto">
 <div class="card" style="border-left:10px solid {ORANGE_DK}"><span class="cap" style="color:{ORANGE_DK}">Заняты</span><p style="font-size:48px;line-height:1.18;margin-top:10px">Бригады на&nbsp;большие квартиры</p></div>
 <div class="card" style="border-left:10px solid {TEAL_DK}"><span class="cap" style="color:{TEAL_DK}">Сидят без заказов</span><p style="font-size:48px;line-height:1.18;margin-top:10px">Двое мастеров, которые берут однушки</p></div>
</div>
<p class="body">А&nbsp;маркетинг ищет квартиры от&nbsp;трёх комнат, потому что так ему сказали.</p>""", LIGHT_GLOWS)


# 10 Финал без бота
slides[10] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS9}</style></head><body>
<div class="s dark" style="background:{SEA_BG}">
 <div class="glow" style="top:-240px;right:-260px;width:950px;height:950px;background:radial-gradient(circle,rgba(61,189,163,.32) 0%,rgba(7,16,14,0) 66%)"></div>
 {obj("scales.png", "right:-60px;bottom:220px;width:330px;transform:rotate(8deg)")}
 <div class="in" style="justify-content:space-between">
  <div class="top"><span class="lab">Проверьте у&nbsp;себя</span><span class="cnt">10 / 10</span></div>
  <div style="display:flex;flex-direction:column;gap:30px;max-width:720px">
   <h2 style="font-size:110px;line-height:1">Что у&nbsp;вас простаивает?</h2>
   <p class="body">Откройте загрузку на&nbsp;месяц вперёд и&nbsp;сравните с&nbsp;тем, что считается целевой заявкой.</p>
   <p class="body" style="color:{TEAL};font-weight:700">Подпишитесь, чтобы не&nbsp;пропустить следующий разбор.</p>
  </div>
  <div style="display:flex;justify-content:space-between;align-items:center;font-size:32px;color:rgba(243,245,244,.7)">
   <span>Владимир Веселов</span><span class="mono">@veselovpro</span></div>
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
