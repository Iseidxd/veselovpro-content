"""Карусель 11: «Бюджет поднимают на месяц, а не до пятницы». Крупный шрифт для телефона."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

CSS11 = CSS + """
.body{font-size:46px;line-height:1.28}
h2{line-height:1.08}
.hlb,.hlt{color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.hlb{background:linear-gradient(transparent 12%,#FF8A5B 12%,#FF8A5B 96%,transparent 96%)}
.nw{white-space:nowrap}
"""
SEA_BG = "linear-gradient(165deg,#07100E 0%,#08262B 55%,#0C3F47 100%)"
WARM_BG = "linear-gradient(165deg,#120B08 0%,#2A150D 60%,#47210F 100%)"
SAND = "linear-gradient(170deg,#FFFFFF 0%,#FFF3EC 60%,#FFE3D5 100%)"
ORANGE_DK, TEAL_DK, BLUE_DK = "#B8401F", "#0F7F6B", "#1F4FC4"


def doc(cls, inner, back="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS11}</style></head>
<body><div class="s {cls}" style="{style}">{back}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 50px rgba(0,0,0,.3))">'


def row(k, v, c):
    return f'''<div style="display:flex;align-items:baseline;justify-content:space-between;border-bottom:1px solid rgba(243,245,244,.18);padding:26px 0">
 <span style="font-size:48px">{k}</span><span class="mono" style="font-weight:700;font-size:100px;color:{c}">{v}</span></div>'''


def side(cap, c, t):
    return f'''<div class="card" style="border-left:12px solid {c};display:flex;flex-direction:column;gap:12px">
 <span class="cap" style="color:{c}">{cap}</span><p style="font-size:48px;line-height:1.18">{t}</p></div>'''


S = {}

S[1] = doc("dark", """
 <div class="top"><span class="lab">Кейс</span></div>
 <h2 style="font-size:122px;line-height:1.14">Бюджет меньше на&nbsp;четверть. <span class="hlb">Целевых заявок вдвое больше</span></h2>
 <p class="body" style="max-width:420px">Март против июля, один и&nbsp;тот&nbsp;же клиент</p>
 <div style="margin-top:auto"><span style="font-size:42px;font-weight:700">Листайте →</span></div>
""", obj("steps.png", "right:-30px;bottom:30px;width:560px"), f"background:{SEA_BG}")

S[2] = doc("light", f"""{top('13 марта', 2)}
<h2 style="font-size:132px;margin-top:60px">«Без квалов мы&nbsp;просто остановимся»</h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:26px">
 <p class="body">Это написал мне собственник.</p>
 <div class="blk"><p style="font-size:46px;line-height:1.25"><b style="color:{TEAL}">Квал</b> это целевая заявка, с&nbsp;которой отдел продаж готов работать</p></div>
</div>""", LIGHT_GLOWS)

S[3] = doc("light", f"""{top('Что сделали', 3)}
<h2 style="font-size:86px;max-width:760px">Подняли бюджет. Через несколько дней деньги кончились</h2>
<div class="blk" style="margin-top:auto"><p style="font-size:46px;line-height:1.25">Пополнили и&nbsp;снова подняли. Каждый рывок сбрасывал обучение рекламы. Заявка подорожала <b style="color:{ORANGE}">на&nbsp;50%</b></p></div>
""", obj("coaster.png", "right:60px;top:470px;width:600px"), f"background:{SAND}")

S[4] = doc("dark", f"""{top('Счёт за март', 4)}
<h2 style="font-size:104px">Дорогой месяц рывков</h2>
<div style="margin-top:auto">
 {row('Расход', '$1&nbsp;900', '#F3F5F4')}
 {row('Целевых', '5', ORANGE)}
 {row('Цена целевой', '$380', ORANGE)}
</div>
<p class="body">Сам клиент засчитал только&nbsp;3.</p>""", "", f"background:{WARM_BG}")

S[5] = doc("dark", f"""{top('Что я&nbsp;предложил', 5).replace('class="cnt"', 'class="cnt" style="color:#07100E"')}
<div style="margin-top:auto;background:rgba(7,16,14,.93);border-radius:28px;padding:36px 40px;display:flex;flex-direction:column;gap:20px">
 <h2 style="font-size:78px">Выбрать одно из&nbsp;двух</h2>
 <p style="font-size:46px;line-height:1.22"><b style="color:{TEAL}">Либо</b> повышенный бюджет минимум на&nbsp;месяц без остановок</p>
 <p style="font-size:46px;line-height:1.22"><b style="color:{ORANGE}">Либо</b> назад к&nbsp;базовому. Вернулись</p>
</div>""", '<img src="img/face.jpg" alt="" style="position:absolute;left:0;top:-50px;width:1080px">')


def bar(m, v, h, c):
    return f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:16px">
 <span class="mono" style="font-size:62px;font-weight:700">{v}</span>
 <div style="width:100%;height:{h}px;background:{c};border-radius:22px 22px 0 0"></div>
 <span style="font-size:46px;font-weight:700">{m}</span></div>'''


S[6] = doc("light", f"""{top('Что дальше', 6)}
<h2 style="font-size:104px">Росли ступеньками, а&nbsp;не&nbsp;рывками</h2>
<div style="display:flex;align-items:flex-end;gap:26px;margin-top:auto">
 {bar('Май', '$770', 234, TEAL)}{bar('Июнь', '$1&nbsp;120', 341, BLUE)}{bar('Июль', '$1&nbsp;380', 420, ORANGE)}
</div>
<p class="body">Расход на&nbsp;рекламу по&nbsp;месяцам</p>""", LIGHT_GLOWS)


def cmp(t, a, b, c):
    return f'''<div class="card" style="flex:1;border-top:14px solid {c};display:flex;flex-direction:column;gap:30px;padding:36px 32px">
 <span class="osw" style="font-size:54px;line-height:1.1">{t}</span>
 <div><span style="font-size:38px;color:#4C5C58">Заявок</span><p style="font-size:54px;font-weight:800;line-height:1.1">{a}</p></div>
 <div><span style="font-size:38px;color:#4C5C58">Целевых</span><p style="font-size:54px;font-weight:800;line-height:1.1;color:{c}">{b}</p></div></div>'''


S[7] = doc("light", f"""{top('Проверка страниц', 7)}
<h2>Отчёт о&nbsp;заявках хвалил не&nbsp;ту&nbsp;страницу</h2>
<div style="display:flex;gap:24px;margin-top:auto">
 {cmp('Старая', 'столько&nbsp;же', 'в&nbsp;2–3 раза больше', TEAL_DK)}
 {cmp('Новая', 'столько&nbsp;же, иногда больше', 'в&nbsp;2–3 раза меньше', ORANGE_DK)}
</div>
<p class="body">По&nbsp;отчёту о&nbsp;заявках надо было оставить новую. По&nbsp;целевым оставили старую.</p>""", "", f"background:{SAND}")


def big(m, n, d, o):
    return f'''<div style="opacity:{o}"><p style="font-size:52px;font-weight:700">{m}</p>
 <div style="display:flex;align-items:center;gap:36px"><span class="osw" style="font-size:330px;line-height:1.12">{n}</span>
 <span style="font-size:52px;line-height:1.25;font-weight:700">целевых<br>за&nbsp;{d}</span></div></div>'''


S[8] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS11}</style></head><body>
<div class="s" style="background:{TEAL};color:#07100E"><div class="in">
 <div class="top"><span class="lab" style="background:#07100E;color:#fff">Итог</span><span class="cnt">08 / 10</span></div>
 <div style="margin:auto 0;display:flex;flex-direction:column;gap:40px">
 {big('Март', '5', '$1&nbsp;900', '.62')}{big('Июль', '12', '$1&nbsp;380', '1')}</div>
 <p style="font-size:46px;font-weight:700">Целевая: было $380, стало $115</p>
</div></div></body></html>"""

S[9] = doc("light", f"""{top('Две стороны стола', 9)}
{side('Собственник слышит', TEAL_DK, '«Новая страница даёт больше заявок»')}
{side('На&nbsp;деле', ORANGE_DK, 'Отдел продаж получает больше звонков и&nbsp;меньше клиентов')}
<div class="blk" style="margin-top:auto"><span class="cap" style="color:{TEAL}">Честно</span>
 <p style="font-size:46px;line-height:1.24;margin-top:12px">Одной причины роста не&nbsp;назову: здесь и&nbsp;бюджет, и&nbsp;страницы, и&nbsp;сезон. Но&nbsp;в&nbsp;марте мы&nbsp;сами не&nbsp;дали рекламе доучиться</p></div>""", LIGHT_GLOWS)

S[10] = doc("dark", f"""{top('Правило', 10)}
<h2 style="font-size:124px;line-height:1.1">Бюджет поднимают на&nbsp;месяц, <span class="hlb">а&nbsp;не&nbsp;до пятницы</span></h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:30px">
 <p class="body" style="max-width:560px">Сохраните, чтобы вспомнить перед следующим пополнением</p>
 <div style="font-size:36px;color:rgba(243,245,244,.8)">Владимир Веселов<br>@veselovpro</div>
</div>""", obj("coaster.png", "right:-60px;bottom:40px;width:470px"), f"background:{SEA_BG}")

only = [int(a) for a in sys.argv[1:]] or sorted(S)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
    for n in only:
        path = os.path.join(HERE, f"s{n:02d}.html")
        open(path, "w", encoding="utf-8").write(S[n])
        pg.goto("file://" + path)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        ov = pg.evaluate("(()=>{const r=document.querySelector('.in');return [r.scrollHeight-r.clientHeight,r.scrollWidth-r.clientWidth]})()")
        pg.screenshot(path=os.path.join(OUT, f"{n:02d}.png"))
        os.remove(path)
        print(n, "overflow", ov)
    b.close()
