"""Карусель 07: «Ошибка в настройке нашла лучшую страну» (часть 1). Крупный шрифт для телефона."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
CSS7 = CSS + """
.body{font-size:46px;line-height:1.28}
.hl{background:#3DBDA3;color:#07100E;padding:4px 14px 0;border-radius:12px;display:inline-block;line-height:1}
.hlo{background:#FF8A5B;color:#07100E;padding:4px 14px 0;border-radius:12px;display:inline-block;line-height:1}
"""
NAVY_BG = "linear-gradient(165deg,#07100E 0%,#0A1A2E 55%,#10284A 100%)"
GREEN_BG = "linear-gradient(165deg,#07100E 0%,#0B2620 60%,#0F3A30 100%)"
ORANGE_DK = "#B8401F"
TEAL_DK = "#0F7F6B"


def doc(cls, inner, glows="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS7}</style></head>
<body><div class="s {cls}" style="{style}">{glows}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 60px rgba(0,0,0,.4))">'


slides = {}

# 01 Обложка с фото
slides[1] = doc("dark", f"""
 <div style="display:flex;align-items:center;justify-content:space-between">
  <span class="lab">Кейс · часть 1</span>
 </div>
 <h2 style="font-size:100px;line-height:1.04;max-width:980px">Ошибка в&nbsp;настройке нашла <span class="hlo">лучшую страну</span></h2>
 <div style="margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:30px">
  <div style="background:rgba(7,16,14,.88);border:1px solid rgba(243,245,244,.16);border-radius:24px;padding:26px 32px;max-width:430px;display:flex;flex-direction:column;gap:16px">
   <p style="font-size:36px;line-height:1.22">123 заявки по&nbsp;$2. Половина не&nbsp;те. А&nbsp;лучшие пришли оттуда, где рекламы быть не&nbsp;должно</p>
   <span style="font-size:36px;font-weight:700;color:#3DBDA3">Листайте →</span>
  </div>
 </div>""", """<img src="img/face.jpg" alt="" style="position:absolute;left:-200px;top:-20px;width:1300px">
<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(180deg,rgba(7,16,14,.92) 0%,rgba(7,16,14,.85) 30%,rgba(7,16,14,0) 44%)"></div>""")


# 02 Счёт
def row(k, v, c, big=False):
    fs = 96 if big else 72
    return f'''<div style="display:flex;align-items:baseline;justify-content:space-between;border-bottom:1px solid rgba(243,245,244,.14);padding:22px 0">
 <span style="font-size:42px;color:rgba(243,245,244,.8)">{k}</span>
 <span class="mono" style="font-weight:700;font-size:{fs}px;color:{c}">{v}</span></div>'''
slides[2] = doc("dark", f"""{top('Счёт за 6 дней', 2)}
<h2>Реклама взлетела. Или&nbsp;нет</h2>
<div style="margin-top:auto">
 {row('Расход', '$280', '#F3F5F4')}
 {row('Заявки', '123', '#F3F5F4')}
 {row('Цена заявки', '≈$2', TEAL, True)}
 {row('По&nbsp;медиаплану', '$30–35', ORANGE)}
</div>
<div style="background:{ORANGE};color:#07100E;border-radius:22px;padding:26px 34px;font-size:44px;font-weight:700">В&nbsp;13 раз дешевле плана. Время открыть таблицу обзвона</div>""", DARK_GLOWS)


# 03 Цитата: день / ночь
def tm(cap, t, c):
    return f'''<div style="flex:1;background:rgba(10,22,19,.82);border:1px solid rgba(243,245,244,.16);border-top:8px solid {c};border-radius:24px;padding:28px 30px;display:flex;flex-direction:column;gap:12px">
 <span class="cap" style="color:{c}">{cap}</span><span style="font-size:44px;font-weight:700;line-height:1.1">{t}</span></div>'''
slides[3] = doc("dark", f"""{obj("moon.png", "right:-110px;top:110px;width:340px;transform:rotate(-8deg)")}{top('Отдел продаж', 3)}
<h2 style="font-size:78px;line-height:1.04;max-width:700px;text-transform:none">«Наверное, вернулись с&nbsp;работы, зашли в&nbsp;инсту и&nbsp;понеслось»</h2>
<p style="font-size:36px;color:rgba(243,245,244,.65)">Сотрудник клиента, общий чат</p>
<div style="margin-top:auto;display:flex;gap:22px">
 {tm('Днём', 'Клиники', TEAL)}
 {tm('Вечером', 'Частные врачи', ORANGE)}
</div>
<p class="body">После смены врачи листали ленту и&nbsp;жали «оставить заявку». А&nbsp;клиент работает только с&nbsp;юрлицами.</p>""", "", f"background:{NAVY_BG}")


# 04 Слышит / на деле
def side(cap, c, t, bg="#fff"):
    return f'''<div class="card" style="border-left:10px solid {c};display:flex;flex-direction:column;gap:14px">
 <span class="cap" style="color:{c}">{cap}</span><p style="font-size:48px;line-height:1.18;color:#0B1412">{t}</p></div>'''
slides[4] = doc("light", f"""{top('Две стороны стола', 4)}
<h2>Больше половины заявок не&nbsp;от&nbsp;клиник</h2>
<div style="display:flex;flex-direction:column;gap:24px;margin-top:auto">
 {side('Собственник слышит', TEAL_DK, '«123 заявки по&nbsp;$2, реклама взлетела»')}
 {side('На&nbsp;деле', ORANGE_DK, 'Половина обзвона уходит на&nbsp;тех, кто клиентом не&nbsp;станет')}
</div>
<p class="body">Многие из&nbsp;этих врачей уже были у&nbsp;клиента в&nbsp;базе.</p>""", LIGHT_GLOWS)


# 05 Правка формы
def opt(t, mark, c, note):
    return f'''<div style="display:flex;align-items:center;gap:24px;background:#fff;border-radius:20px;padding:24px 30px;box-shadow:0 14px 40px rgba(11,20,18,.08)">
 <span style="width:54px;height:54px;border-radius:14px;border:4px solid {c};display:flex;align-items:center;justify-content:center">{mark}</span>
 <span style="font-size:44px;font-weight:600;flex:1">{t}</span>
 <span class="cap" style="color:{c};font-size:28px">{note}</span></div>'''
slides[5] = doc("light", f"""{obj("form.png", "right:-50px;top:170px;width:360px;transform:rotate(6deg)")}{top('Что поправили', 5)}
<h2 style="max-width:680px">Форма сама отсеивает лишних</h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:18px">
 <span class="cap" style="color:#4C5C58">Вопрос&nbsp;1 в&nbsp;форме</span>
 <p style="font-size:56px;font-weight:700;font-family:Oswald;text-transform:uppercase">Кого вы представляете?</p>
 {opt('Клинику', ico(CHECK, 34, TEAL_DK), TEAL_DK, 'дальше')}
 {opt('Частный врач', '<span style="font-size:40px;font-weight:700;color:'+ORANGE_DK+'">×</span>', ORANGE_DK, 'форма закрыта')}
</div>
<div class="blk" style="font-size:40px;line-height:1.22">«Мы работаем только с&nbsp;клиниками». На&nbsp;этом заявка частника и&nbsp;заканчивается.</div>""", LIGHT_GLOWS)


# 06 Поворот: три страны
def ctry(n, s, c, extra=""):
    return f'''<div style="display:flex;align-items:center;justify-content:space-between;background:rgba(10,22,19,.82);border:2px solid {c};border-radius:22px;padding:20px 32px">
 <span style="font-size:44px;font-weight:700">{n}</span><span class="cap" style="color:{c}">{s}</span></div>{extra}'''
slides[6] = doc("dark", f"""{obj("globe.png", "right:-40px;top:140px;width:380px;transform:rotate(8deg)")}{top('Поворот', 6)}
<h2 style="max-width:640px">Страну включили по&nbsp;ошибке</h2>
<p class="body" style="max-width:600px">Специалист по&nbsp;настройке добавил третью. Человеческий фактор.</p>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:18px">
 {ctry('Страна 1', 'по плану', 'rgba(243,245,244,.4)')}
 {ctry('Страна 2', 'по плану', 'rgba(243,245,244,.4)')}
 {ctry('Страна 3', 'по ошибке', ORANGE)}
</div>
<div style="background:{ORANGE};color:#07100E;border-radius:22px;padding:28px 34px;font-size:46px;font-weight:700;line-height:1.15">Больше всего руководителей клиник дошли до&nbsp;разговора о&nbsp;договоре именно здесь</div>""", "", f"background:{GREEN_BG}")


# 07 Страна с запретом + решение
def dec(k, v, c):
    return f'''<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;background:#fff;border-radius:20px;padding:26px 32px;box-shadow:0 14px 40px rgba(11,20,18,.08)">
 <span style="font-size:44px;font-weight:600">{k}</span><span class="osw" style="font-size:48px;color:{c}">{v}</span></div>'''
slides[7] = doc("light", f"""{top('А в плановой стране', 7)}
<h2>Покупать нельзя по&nbsp;закону</h2>
<div class="card" style="display:flex;flex-direction:column;gap:16px">
 <span class="cap" style="color:{ORANGE_DK}">Дозвонились до&nbsp;2&nbsp;клиник</span>
 <p style="font-size:48px;line-height:1.2">Обе ответили одно: по&nbsp;закону они обязаны работать в&nbsp;местной системе.</p></div>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:18px">
 <span class="cap" style="color:#4C5C58">1&nbsp;декабря мы&nbsp;с&nbsp;командой решили</span>
 {dec('Страна-ошибка', 'в рекламу', TEAL_DK)}
 {dec('Страна с&nbsp;запретом', 'стоп', ORANGE_DK)}
</div>""", LIGHT_GLOWS)


# 08 Слом ритма
slides[8] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS7}</style></head><body>
<div class="s" style="background:{ORANGE};color:#07100E">
 <div class="in">
  <div class="top"><span class="lab" style="background:#07100E;color:{ORANGE}">Запомнить</span><span class="cnt" style="color:rgba(7,16,14,.6)">08 / 10</span></div>
  <h2 style="font-size:118px;line-height:.98;margin-top:auto;margin-bottom:auto">Прежде чем исправлять ошибку в&nbsp;настройке, посмотрите, что она принесла</h2>
 </div>
</div></body></html>"""


# 09 Обзвон
def bar(n, t, c, w):
    return f'''<div style="display:flex;flex-direction:column;gap:10px">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:40px">{t}</span><span class="mono" style="font-weight:700;font-size:56px;color:{c}">{n}</span></div>
 <div style="height:22px;border-radius:11px;background:#DCE7E4"><div style="height:22px;border-radius:11px;width:{w}%;background:{c}"></div></div></div>'''
slides[9] = doc("light", f"""{top('Обзвон на 26.11', 9)}
<h2>98 откликов. Что с&nbsp;ними</h2>
<div style="display:flex;flex-direction:column;gap:26px;margin-top:20px">
 {bar('7', 'Обсудили предложение', TEAL_DK, 7)}
 {bar('7', 'Нецелевые', ORANGE_DK, 7)}
 {bar('36', 'Не&nbsp;дозвонились', '#4C5C58', 37)}
 {bar('48', 'Ещё в&nbsp;работе', BLUE, 49)}
</div>
<div class="blk" style="margin-top:auto;display:flex;flex-direction:column;gap:12px">
 <span class="cap" style="color:{ORANGE}">Продаж пока нет</span>
 <p style="font-size:44px;line-height:1.22">И&nbsp;быть не&nbsp;могло: договор с&nbsp;клиникой заключают не&nbsp;быстрее чем за&nbsp;<span style="white-space:nowrap">7–10&nbsp;дней</span>.</p></div>""", LIGHT_GLOWS)


# 10 Финал-тизер
slides[10] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS7}</style></head><body>
<div class="s dark" style="background:{NAVY_BG}">
 <div class="glow" style="top:-240px;right:-260px;width:950px;height:950px;background:radial-gradient(circle,rgba(255,138,91,.3) 0%,rgba(7,16,14,0) 66%)"></div>
 <div class="glow" style="bottom:-360px;left:-260px;width:860px;height:860px;background:radial-gradient(circle,rgba(61,189,163,.3) 0%,rgba(7,16,14,0) 70%)"></div>
 <div style="position:absolute;right:-30px;top:40px;font-family:Oswald;font-weight:700;font-size:620px;line-height:1;color:transparent;-webkit-text-stroke:4px rgba(243,245,244,.18)">2</div>
 <div class="in" style="justify-content:space-between">
  <div class="top"><span class="lab">Продолжение</span><span class="cnt">10 / 10</span></div>
  <div style="display:flex;flex-direction:column;gap:26px;max-width:760px">
   <h2 style="font-size:104px;line-height:1">Часть 2: сколько из&nbsp;этих заявок купили</h2>
   <p class="body">Клиент решит, продолжать ли рекламу, по&nbsp;продажам. Покажу итог, когда он&nbsp;будет.</p>
  </div>
  <div style="display:flex;flex-direction:column;gap:22px">
   <div style="background:{TEAL};color:#07100E;border-radius:22px;padding:30px 36px;font-size:50px;font-weight:800;text-align:center">Подпишитесь, чтобы не&nbsp;пропустить</div>
   <div style="display:flex;justify-content:space-between;align-items:center;font-size:34px;color:rgba(243,245,244,.7)">
    <span>Владимир Веселов</span><span class="mono">@vv_marketing_bot</span></div>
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
