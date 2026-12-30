"""Карусель 12: «Реклама в праздники: кто возьмёт трубку 2 января». Гирлянда на тёмных, снег на светлых."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

CSS12 = CSS + """
.body{font-size:46px;line-height:1.28}
h2{line-height:1.1}
.hlb{color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone;background:linear-gradient(transparent 12%,#FF8A5B 12%,#FF8A5B 96%,transparent 96%)}
"""
NIGHT = "linear-gradient(170deg,#07100E 0%,#0A1F3A 60%,#12356B 100%)"
PINE = "linear-gradient(165deg,#07100E 0%,#0A2A24 60%,#0F4A3E 100%)"
ORANGE_DK, TEAL_DK, BLUE_DK = "#B8401F", "#0F7F6B", "#1F4FC4"


def garland(y=150):
    """Провод и лампочки в цветах бренда."""
    pts, cols = [], [TEAL, ORANGE, BLUE, "#FFE3B0"]
    out = f'<path d="M-20 {y} Q 270 {y+95} 540 {y+10} T 1100 {y}" fill="none" stroke="rgba(243,245,244,.35)" stroke-width="4"/>'
    for i in range(12):
        t = i / 11
        if t < .5:
            u = t * 2; x = (1-u)**2*-20 + 2*u*(1-u)*270 + u*u*540; yy = (1-u)**2*y + 2*u*(1-u)*(y+95) + u*u*(y+10)
        else:
            u = t * 2 - 1; x = (1-u)**2*540 + 2*u*(1-u)*810 + u*u*1100; yy = (1-u)**2*(y+10) + 2*u*(1-u)*(y-75) + u*u*y
        c = cols[i % 4]
        out += f'<circle cx="{x:.0f}" cy="{yy+20:.0f}" r="46" fill="{c}" opacity=".18"/><ellipse cx="{x:.0f}" cy="{yy+20:.0f}" rx="13" ry="18" fill="{c}"/>'
    return f'<svg width="1080" height="1350" style="position:absolute;inset:0">{out}</svg>'


def snow(seed):
    r = random.Random(seed)
    c = "".join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1350)}" r="{r.randint(5,17)}" fill="#fff" opacity="{r.uniform(.6,1):.2f}"/>' for _ in range(60))
    return f'<svg width="1080" height="1350" style="position:absolute;inset:0">{c}</svg>'


def doc(cls, inner, back="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS12}</style></head>
<body><div class="s {cls}" style="{style}">{back}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 50px rgba(0,0,0,.35))">'


ICE = "background:linear-gradient(170deg,#DCE9FB 0%,#CFE3F2 55%,#C3E4DC 100%)"
S = {}

S[1] = doc("dark", """
 <div class="top"><span class="lab">До 31 декабря</span></div>
 <div style="margin-top:auto;display:flex;flex-direction:column;gap:28px">
 <h2 style="font-size:118px;line-height:1.14">Кто ответит на&nbsp;заявку <span class="hlb">2&nbsp;января?</span></h2>
 <p style="font-size:46px;line-height:1.25">Что поправить в&nbsp;рекламе до&nbsp;Нового года, чтобы не&nbsp;слить праздничный бюджет</p>
 <span style="font-size:42px;font-weight:700">Листайте →</span></div>
""", '<img src="img/face.jpg" alt="" style="position:absolute;left:0;top:0;width:1080px"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,16,14,0) 38%,rgba(7,16,14,.9) 60%,#07100E 78%)"></div>')

S[2] = doc("dark", f"""{top('B2B', 2)}
<h2 style="font-size:118px;margin-top:150px">«Смысл нам от&nbsp;лидов, которые остынут»</h2>
<p class="body" style="margin-top:auto;max-width:480px">Клиент написал мне это перед каникулами пару лет назад. Решали, сколько тратить</p>
""", garland(215) + obj("phone.png", "right:-20px;bottom:40px;width:540px"), f"background:{NIGHT}")


def sum_(who, v, t, c):
    return f'''<div class="card" style="border-left:14px solid {c};display:flex;flex-direction:column;gap:6px">
 <span style="font-size:46px;font-weight:700">{who}</span><span class="osw" style="font-size:150px;line-height:1.15;color:{c}">{v}</span>
 <span style="font-size:44px;line-height:1.22">{t}</span></div>'''


S[3] = doc("light", f"""{top('Два бюджета', 3)}
<div style="margin:auto 0;display:flex;flex-direction:column;gap:44px">{sum_('Коллега предлагал', '$660 в&nbsp;день', 'Чтобы реклама не&nbsp;просела и&nbsp;её&nbsp;не&nbsp;пришлось месяц отстраивать', BLUE_DK)}
{sum_('Мы с&nbsp;клиентом решили', '$330 в&nbsp;день', 'На&nbsp;заявках один человек, и&nbsp;четыре дня он&nbsp;отдыхает', TEAL_DK)}</div>
""", snow(3), ICE)

S[4] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS12}</style></head><body>
<div class="s" style="background:{ORANGE};color:#07100E"><div class="in">
 <div class="top"><span class="lab" style="background:#07100E;color:#fff">30.12 – 06.01</span><span class="cnt">04 / 10</span></div>
 <div style="margin:auto 0">
 <div style="opacity:.62"><span class="osw" style="font-size:300px;line-height:1.1">299</span><span style="font-size:60px;font-weight:700;margin-left:30px">заявок</span></div>
 <div><span class="osw" style="font-size:480px;line-height:1.05">8</span><span style="font-size:60px;font-weight:700;margin-left:30px">целевых</span></div></div>
 <p style="font-size:48px;font-weight:700;line-height:1.25">Коллега хотел тратить вдвое больше. Хорошо, что мы с&nbsp;клиентом его остановили</p>
</div></div></body></html>"""


def bar(m, v, h, c):
    return f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:14px">
 <span class="mono" style="font-size:84px;font-weight:700">{v}</span>
 <div style="width:100%;height:{h}px;background:{c};border-radius:22px 22px 0 0"></div>
 <span style="font-size:44px;font-weight:700;text-align:center">{m}</span></div>'''


S[5] = doc("light", f"""{top('Клиника, 2023', 5)}
<h2 style="font-size:92px">А&nbsp;клиника рекламу не&nbsp;выключала</h2>
<div style="display:flex;align-items:flex-end;gap:26px;margin-top:auto">
 {bar('Декабрь', '$22', 352, BLUE)}{bar('1–8&nbsp;января', '$20', 320, TEAL)}{bar('9–15&nbsp;января', '$25', 400, ORANGE)}
</div>
<p class="body">Цена заявки в&nbsp;каникулы не&nbsp;выросла. Выросла после, когда вернулись конкуренты</p>""", snow(5), ICE)


def way(t, l, c):
    li = "".join(f'<p style="font-size:44px;line-height:1.22">{x}</p>' for x in l)
    return f'''<div class="card" style="border-top:14px solid {c};display:flex;flex-direction:column;gap:18px">
 <span class="osw" style="font-size:62px;line-height:1.12;color:{c}">{t}</span>{li}</div>'''


S[6] = doc("dark", f"""{top('Развилка', 6)}
<div style="margin:auto 0;display:flex;flex-direction:column;gap:36px">
{way('Отдел продаж отдыхает', ['Опт, оборудование, услуги бизнесу', '<b>Бюджет вниз</b> до&nbsp;того, что успеет дежурный. Нет дежурного: пауза'], ORANGE)}
{way('Вы&nbsp;работаете', ['Рестораны, банкеты, клиники', '<b>Бюджет держим.</b> Новогоднюю ночь снимаем, рекламируем январь и&nbsp;дальше'], TEAL)}
</div>""", "", f"background:{PINE}")

S[7] = doc("light", f"""{top('Формула', 7)}
<h2 style="font-size:92px">Сколько тратить в&nbsp;день</h2>
<div class="blk" style="margin-top:auto;display:flex;flex-direction:column;gap:20px">
 <p style="font-size:48px;line-height:1.25">Заявки, которые дежурный успеет обработать <b style="color:{ORANGE}">×</b> цена заявки</p>
 <p class="mono" style="font-size:78px;font-weight:700;color:{TEAL}">10 × $20 = $200</p>
</div>""", snow(7) + obj("dimmer.png", "left:270px;top:400px;width:540px"), ICE)

S[8] = doc("dark", f"""{top('Пауза или убавить', 8)}
<h2 style="font-size:100px;margin-top:140px">Полная пауза тоже стоит денег</h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:30px">
 <p style="font-size:50px;line-height:1.28">После долгой остановки автостратегия учится заново, и&nbsp;первые заявки выходят дороже.</p>
 <div class="card" style="border-left:14px solid {TEAL}"><p style="font-size:48px;line-height:1.25">Есть кому отвечать: <b style="color:{TEAL}">убавьте</b></p></div>
 <div class="card" style="border-left:14px solid {ORANGE}"><p style="font-size:48px;line-height:1.25">Некому: <b style="color:{ORANGE}">выключайте</b> и&nbsp;закладывайте время на&nbsp;разгон после 11&nbsp;января</p></div>
</div>""", garland(215), f"background:{NIGHT}")


def chk(t, d):
    return f'''<div style="display:flex;gap:26px;align-items:flex-start"><span style="flex:none;width:64px;height:64px;border-radius:16px;background:{TEAL_DK};display:flex;align-items:center;justify-content:center;margin-top:2px">{ico(CHECK, 42, "#fff")}</span>
 <div><p style="font-size:48px;font-weight:800;line-height:1.15">{t}</p><p style="font-size:40px;line-height:1.22;margin-top:4px">{d}</p></div></div>'''


S[9] = doc("light", f"""{top('Сделать до 31.12', 9)}
<div class="card" style="margin:auto 0;display:flex;flex-direction:column;gap:38px;padding:48px 42px">
{chk('Деньги до&nbsp;11&nbsp;января', 'Межбанк не&nbsp;ходит 1, 2, 7, 9 и&nbsp;10&nbsp;января')}
{chk('Расписание показов', 'Праздничные дни включены или выключены, как решили')}
{chk('Старые акции', 'Снять «до&nbsp;31&nbsp;декабря» и&nbsp;новогоднюю ночь')}
{chk('Тестовая заявка', 'Пришла дежурному, а&nbsp;не&nbsp;менеджеру в&nbsp;отпуске')}
{chk('График работы', 'На&nbsp;сайте и&nbsp;в&nbsp;автоответе')}
</div>""", snow(9), ICE)

S[10] = doc("dark", f"""{top('Правило', 10)}
<h2 style="font-size:106px;line-height:1.14;margin-top:120px">Бюджет на&nbsp;праздники считают <span class="hlb">по&nbsp;людям на&nbsp;телефоне</span></h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:30px">
 <p class="body" style="max-width:520px">Сохраните и&nbsp;пройдите список до&nbsp;курантов. С&nbsp;наступающим!</p>
 <div style="font-size:36px;color:rgba(243,245,244,.8)">Владимир Веселов<br>@veselovpro</div>
</div>""", garland(215) + obj("dimmer.png", "right:-50px;bottom:20px;width:370px"), f"background:{PINE}")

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
        pg.screenshot(path=os.path.join(HERE, "..", "slides", f"{n:02d}.jpg"), type="jpeg", quality=92)
        os.remove(path)
        print(n, "overflow", ov)
    b.close()
