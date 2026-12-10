"""Карусель 08: «Тот же бюджет, вдвое меньше заявок». Крупный шрифт для телефона."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
CSS8 = CSS + """
.body{font-size:46px;line-height:1.28}
.hl{background:#3DBDA3;color:#07100E;padding:4px 14px 0;border-radius:12px;display:inline-block;line-height:1}
.hlo{background:#FF8A5B;color:#07100E;padding:2px 14px 0;border-radius:12px;display:inline-block;line-height:1}
.hlb{background:linear-gradient(transparent 16%,#FF8A5B 16%,#FF8A5B 96%,transparent 96%);color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
"""
NAVY_BG = "linear-gradient(165deg,#07100E 0%,#0A1A2E 55%,#10284A 100%)"
GREEN_BG = "linear-gradient(165deg,#07100E 0%,#0B2620 60%,#0F3A30 100%)"
ORANGE_DK = "#B8401F"
TEAL_DK = "#0F7F6B"


def doc(cls, inner, glows="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS8}</style></head>
<body><div class="s {cls}" style="{style}">{glows}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 60px rgba(0,0,0,.4))">'


slides = {}

# 01 Обложка-вопрос
slides[1] = doc("dark", f"""
 <div class="top"><span class="lab">Угадайка</span></div>
 <h2 style="font-size:112px;line-height:1.18;max-width:900px;margin-top:40px">Бюджет как год назад. <span class="hlb">Сколько заявок?</span></h2>
 <p class="body" style="max-width:620px">Бюджет не&nbsp;трогали. Сезон. А&nbsp;отдел продаж скучает.</p>
 <div style="margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between">
  <div class="card" style="font-size:40px;line-height:1.2;max-width:560px">Загадайте ответ. Правильный на&nbsp;<span style="white-space:nowrap">3-м слайде</span></div>
  <span style="font-size:38px;font-weight:700">Листайте →</span>
 </div>""", f"""{obj("wallet.png", "right:-50px;bottom:190px;width:400px;transform:rotate(-10deg)")}
<div class="glow" style="top:-260px;right:-260px;width:1000px;height:1000px;background:radial-gradient(circle,rgba(45,108,246,.4) 0%,rgba(7,16,14,0) 66%)"></div>""", f"background:{NAVY_BG}")


# 02 Варианты
def var(l, t, c):
    return f'''<div style="display:flex;align-items:center;gap:34px;background:#fff;border-radius:26px;padding:30px 38px;box-shadow:0 18px 44px rgba(11,20,18,.1)">
 <span class="osw" style="font-size:96px;line-height:1;color:{c};width:80px">{l}</span>
 <span style="font-size:52px;font-weight:700">{t}</span></div>'''
slides[2] = doc("light", f"""{top('Ваш вариант', 2)}
<h2>Бюджет тот&nbsp;же, что год назад. Заявок…</h2>
<div style="display:flex;flex-direction:column;gap:24px;margin-top:auto">
 {var('А', 'Столько&nbsp;же', TEAL_DK)}
 {var('Б', 'На&nbsp;20% меньше', BLUE)}
 {var('В', 'Вдвое меньше', ORANGE_DK)}
</div>
<p class="body">Запомните свой ответ и&nbsp;листайте.</p>""", LIGHT_GLOWS)


# 03 Ответ
slides[3] = doc("dark", f"""{top('Ответ', 3)}
<div style="display:flex;align-items:baseline;gap:30px;margin-top:40px">
 <span class="osw" style="font-size:220px;line-height:.9;color:{ORANGE}">В</span>
 <h2 style="font-size:120px">Вдвое меньше</h2></div>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:20px">
 <span class="cap" style="color:{TEAL}">Клиент, июль 2024</span>
 <p style="font-family:Oswald;font-weight:700;font-size:84px;line-height:1.05">«Сейчас сезон как раз, а&nbsp;заявок нет»</p>
 <p class="body" style="color:rgba(243,245,244,.7)">За&nbsp;4&nbsp;дня до&nbsp;этого его коллега: «Что-то стоимость лидов растёт».</p>
</div>""", DARK_GLOWS)


# 04 Счёт за июнь
def row(k, v, sub, c):
    return f'''<div style="display:flex;align-items:center;justify-content:space-between;background:#fff;border-radius:24px;padding:28px 36px;box-shadow:0 14px 40px rgba(11,20,18,.08)">
 <div style="display:flex;flex-direction:column;gap:6px"><span style="font-size:44px;font-weight:600">{k}</span><span class="cap" style="color:#4C5C58;font-size:26px">{sub}</span></div>
 <span class="mono" style="font-weight:700;font-size:84px;color:{c}">{v}</span></div>'''
slides[4] = doc("light", f"""{top('Счёт за июнь', 4)}
<h2>Бюджет ровный, заявки тают</h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:auto">
 {row('Расход', '≈$1&nbsp;780', 'как в&nbsp;мае', '#0B1412')}
 {row('Заявки', '47', 'на&nbsp;13% меньше мая', ORANGE_DK)}
 {row('Цена заявки', '≈$38', 'растёт', ORANGE_DK)}
</div>
<p class="body">Поэтому я&nbsp;сравнил не&nbsp;месяц с&nbsp;месяцем, а&nbsp;тот&nbsp;же период год назад.</p>""", LIGHT_GLOWS)


# 05 Год к году
def yy(k, v, c):
    return f'''<div style="display:flex;align-items:baseline;justify-content:space-between;border-bottom:1px solid rgba(243,245,244,.14);padding:26px 0">
 <span style="font-size:44px;color:rgba(243,245,244,.85)">{k}</span>
 <span class="mono" style="font-weight:700;font-size:88px;color:{c}">{v}</span></div>'''
slides[5] = doc("dark", f"""{obj("calendar.png", "right:-50px;top:150px;width:360px;transform:rotate(6deg)")}{top('Год к году', 5)}
<h2 style="max-width:620px">Что изменилось за&nbsp;год</h2>
<span class="cap" style="color:rgba(243,245,244,.65)">Июль 2024 против июля 2023</span>
<div style="margin-top:auto">
 {yy('Переход с&nbsp;поиска', '+40%', ORANGE)}
 {yy('Спрос', '−15–20%', ORANGE)}
 {yy('Заявки при том&nbsp;же бюджете', '×0,5', TEAL)}
</div>
<p class="body">Аукцион подорожал, конкурентов больше, покупателей меньше.</p>""", "", f"background:{GREEN_BG}")


# 06 Слышит / на деле
def side(cap, c, t):
    return f'''<div class="card" style="border-left:10px solid {c};display:flex;flex-direction:column;gap:14px">
 <span class="cap" style="color:{c}">{cap}</span><p style="font-size:50px;line-height:1.18;color:#0B1412">{t}</p></div>'''
slides[6] = doc("light", f"""{top('Две стороны стола', 6)}
<h2>Тот же бюджет это не&nbsp;те&nbsp;же деньги</h2>
<div style="display:flex;flex-direction:column;gap:24px;margin-top:auto">
 {side('Собственник слышит', TEAL_DK, '«Бюджет тот&nbsp;же, значит и&nbsp;заявок столько&nbsp;же»')}
 {side('На&nbsp;деле', ORANGE_DK, 'Тот&nbsp;же бюджет год спустя это скидка на&nbsp;рекламу, которую вы&nbsp;сами себе сделали')}
</div>""", LIGHT_GLOWS)


# 07 Два пути
def way(cap, t, c, d):
    return f'''<div style="flex:1;background:rgba(10,22,19,.82);border:1px solid rgba(243,245,244,.16);border-top:8px solid {c};border-radius:24px;padding:30px 32px;display:flex;flex-direction:column;gap:14px">
 <span class="cap" style="color:{c}">{cap}</span><span style="font-size:48px;font-weight:800;line-height:1.08">{t}</span><span style="font-size:34px;line-height:1.25;color:rgba(243,245,244,.75)">{d}</span></div>'''
slides[7] = doc("dark", f"""{top('Что делать', 7)}
<div style="margin-top:auto;display:flex;flex-direction:column;gap:26px">
 <h2 style="font-size:78px;line-height:1">Я&nbsp;написал цифры, а&nbsp;не&nbsp;«идёт оптимизация»</h2>
 <div style="display:flex;gap:22px">
  {way('Путь 1', 'Платить больше', ORANGE, 'Бюджет ×2')}
  {way('Путь 2', 'Выжать больше из&nbsp;клика', TEAL, 'Кабинеты, формат кампаний, сайт')}
 </div>
</div>""", f"""<img src="img/face.jpg" alt="" style="position:absolute;left:0;top:0;width:1080px">
<div style="position:absolute;right:0;top:280px;width:250px;height:470px;border-right:none;border-radius:24px 0 0 24px;background:#07100E;border:2px solid {ORANGE};border-radius:24px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:18px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.5)">
 <span class="cap" style="color:rgba(243,245,244,.7);font-size:26px">Заявки<br>год к&nbsp;году</span>
 <span class="mono" style="font-weight:700;font-size:96px;color:{ORANGE}">×0,5</span>
 <div style="display:flex;align-items:flex-end;gap:22px;height:150px"><div style="width:60px;height:150px;background:rgba(243,245,244,.35);border-radius:8px"></div><div style="width:60px;height:75px;background:{ORANGE};border-radius:8px"></div></div>
</div>
<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(180deg,rgba(7,16,14,.55) 0%,rgba(7,16,14,0) 12%,rgba(7,16,14,0) 52%,rgba(7,16,14,.9) 60%,#07100E 64%)"></div>""")


# 08 Слом ритма (синий)
slides[8] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS8}</style></head><body>
<div class="s" style="background:{BLUE};color:#fff">
 <div class="in">
  <div class="top"><span class="lab" style="background:#fff;color:{BLUE}">Запомнить</span><span class="cnt" style="color:rgba(255,255,255,.7)">08 / 10</span></div>
  <h2 style="font-size:150px;line-height:.98;margin-top:auto;margin-bottom:auto">Бюджет, который год не&nbsp;менялся, уже урезан</h2>
 </div>
</div></body></html>"""


# 09 Что смотрю
def chk(n, t):
    return f'''<div class="card" style="display:flex;align-items:center;gap:28px;padding:28px 36px">
 <span class="mono" style="font-weight:700;font-size:60px;color:{TEAL_DK};min-width:80px">{n}</span>
 <span style="font-size:40px;line-height:1.2;color:#1B2725">{t}</span></div>'''
slides[9] = doc("light", f"""{top('Что смотрю', 9)}
<h2>«Ничего не&nbsp;меняли, а&nbsp;заявок меньше»</h2>
<div style="display:flex;flex-direction:column;gap:18px;margin-top:auto">
 {chk('01', 'Цену перехода: этот месяц против того&nbsp;же месяца год назад')}
 {chk('02', 'Спрос по&nbsp;ключевым запросам за&nbsp;те&nbsp;же месяцы')}
 {chk('03', 'Сколько новых конкурентов в&nbsp;выдаче')}
 {chk('04', 'Конверсию сайта: она одна не&nbsp;зависит от&nbsp;аукциона')}
</div>""", LIGHT_GLOWS)


# 10 Финал с ботом
slides[10] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS8}</style></head><body>
<div class="s dark" style="background:{GREEN_BG}">
 <div class="glow" style="top:-240px;right:-260px;width:950px;height:950px;background:radial-gradient(circle,rgba(61,189,163,.35) 0%,rgba(7,16,14,0) 66%)"></div>
 {obj("wallet.png", "right:-40px;top:120px;width:340px;transform:rotate(12deg)")}
 <div class="in" style="justify-content:space-between">
  <div class="top"><span class="lab">Разберу</span><span class="cnt">10 / 10</span></div>
  <div style="display:flex;flex-direction:column;gap:26px;max-width:700px">
   <h2 style="font-size:104px;line-height:1">Что съело ваши заявки</h2>
   <p class="body">Пришлите отчёт за&nbsp;этот и&nbsp;прошлый год. Покажу, где аукцион, где спрос, а&nbsp;где сайт.</p>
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
