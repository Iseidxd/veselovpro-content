"""Карусель 13: «Сначала страница, потом бюджет»."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

CSS13 = CSS + """
.body{font-size:46px;line-height:1.28}
h2{line-height:1.08}
.hlt{color:#07100E;padding:0 12px;-webkit-box-decoration-break:clone;box-decoration-break:clone;background:linear-gradient(transparent 12%,#FF8A5B 12%,#FF8A5B 96%,transparent 96%)}
"""
NIGHT = "radial-gradient(circle at 78% 72%,#1B3FA0 0%,#0B1A45 45%,#070D20 100%)"
SKY = "linear-gradient(170deg,#FFFFFF 0%,#EAF0FF 55%,#D3E0FF 100%)"
MINT = "linear-gradient(170deg,#FFFFFF 0%,#EAF4F1 60%,#CFE9E2 100%)"
ORANGE_DK, TEAL_DK, BLUE_DK = "#B8401F", "#0F7F6B", "#1F4FC4"


def doc(cls, inner, back="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS13}</style></head>
<body><div class="s {cls}" style="{style}">{back}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 50px rgba(0,0,0,.3))">'


def side(cap, c, t):
    return f'''<div class="card" style="border-left:12px solid {c};display:flex;flex-direction:column;gap:12px">
 <span class="cap" style="color:{c}">{cap}</span><p style="font-size:48px;line-height:1.2">{t}</p></div>'''


S = {}
S[1] = doc("dark", """
 <div class="top"><span class="lab">Кейс</span></div>
 <h2 style="font-size:134px;line-height:1.14">Бюджет вырос втрое. <span class="hlt">Заявка дороже на&nbsp;$1</span></h2>
 <p class="body" style="max-width:400px">Что сделали до&nbsp;того, как добавить деньги</p>
 <div style="margin-top:auto"><span style="font-size:42px;font-weight:700">Листайте →</span></div>
""", obj("door.png", "right:30px;bottom:20px;width:385px"), f"background:{NIGHT}")

S[2] = doc("light", f"""{top('Сентябрь 2024', 2)}
<div style="margin:auto 0;display:flex;flex-direction:column;gap:20px">
 <span class="osw" style="font-size:400px;line-height:1.1;color:{BLUE}">49</span>
 <h2 style="font-size:92px">заявок по&nbsp;$37</h2></div>
<div class="blk"><p style="font-size:48px;line-height:1.25">План на&nbsp;октябрь: около 100. Это <b style="color:{TEAL}">вдвое больше</b></p></div>""", "", f"background:{SKY}")

S[3] = doc("light", f"""{top('Что мешало', 3)}
<h2 style="font-size:104px">Запрос один, а&nbsp;продуктов два</h2>
<div class="blk" style="margin-top:auto"><p style="font-size:46px;line-height:1.25">Человек ищет общими словами и&nbsp;сам не&nbsp;знает, какой вариант ему нужен. А&nbsp;страница рассказывает <b style="color:{ORANGE}">только про&nbsp;один</b></p></div>
""", obj("sign.png", "left:300px;top:440px;width:430px"), f"background:{MINT}")

S[4] = doc("dark", f"""{top('Что сделали', 4)}
<h2 style="font-size:104px">Две страницы вместо одной</h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:30px">
 <div class="card" style="border-top:14px solid {TEAL}"><span class="osw" style="font-size:60px;color:{TEAL}">Кто уже выбрал</span>
 <p style="font-size:48px;line-height:1.24;margin-top:14px">Новая страница основного продукта</p></div>
 <div class="card" style="border-top:14px solid {ORANGE}"><span class="osw" style="font-size:60px;color:{ORANGE}">Кто ещё выбирает</span>
 <p style="font-size:48px;line-height:1.24;margin-top:14px">Общая страница, где есть оба варианта</p></div>
</div>""", "", f"background:{NIGHT}")

S[5] = doc("light", f"""{top('Порядок', 5)}
<div style="margin-top:auto;background:rgba(7,16,14,.94);color:#F3F5F4;border-radius:28px;padding:38px 40px;display:flex;flex-direction:column;gap:18px">
 <h2 style="font-size:88px">Сначала страницы, <span style="color:{TEAL}">потом&nbsp;деньги</span></h2>
 <p style="font-size:46px;line-height:1.24">Иначе за&nbsp;втрое больший бюджет покупаешь втрое больше случайных посетителей</p>
</div>""", '<img src="img/face.jpg" alt="" style="position:absolute;left:0;top:0;width:1080px">')


def bar(m, v, h, c):
    return f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:14px">
 <span class="osw" style="font-size:120px;line-height:1.1">{v}</span>
 <div style="width:100%;height:{h}px;background:{c};border-radius:22px 22px 0 0"></div>
 <span style="font-size:46px;font-weight:700">{m}</span></div>'''


S[6] = doc("light", f"""{top('Что получили', 6)}
<h2 style="font-size:104px">Заявок почти втрое больше</h2>
<div style="display:flex;align-items:flex-end;gap:26px;margin-top:auto">
 {bar('Сентябрь', 49, 162, BLUE)}{bar('Октябрь', 89, 294, TEAL)}{bar('Ноябрь', 145, 480, ORANGE)}
</div>
<p class="body">В&nbsp;октябре реклама 10&nbsp;дней стояла</p>""", "", f"background:{MINT}")

S[7] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS13}</style></head><body>
<div class="s" style="background:{ORANGE};color:#07100E"><div class="in">
 <div class="top"><span class="lab" style="background:#07100E;color:#fff">Цена заявки</span><span class="cnt">07 / 10</span></div>
 <div style="margin:auto 0">
 <p style="font-size:54px;font-weight:700">Сентябрь</p><span class="osw" style="font-size:380px;line-height:1.15">$37</span>
 <p style="font-size:54px;font-weight:700;margin-top:20px">Ноябрь</p><span class="osw" style="font-size:380px;line-height:1.15">$38</span></div>
 <p style="font-size:48px;font-weight:700">Расход: $1&nbsp;842&nbsp;→&nbsp;$5&nbsp;594</p>
</div></div></body></html>"""

S[8] = doc("light", f"""{top('Две стороны стола', 8)}
{side('Собственник слышит', TEAL_DK, '«Вложили втрое больше, получили втрое больше. Что тут хитрого?»')}
{side('На&nbsp;деле', ORANGE_DK, 'С&nbsp;ростом бюджета заявка обычно дорожает: самых готовых покупателей разбирают первыми')}
<div class="blk" style="margin-top:auto"><span class="cap" style="color:{TEAL}">Честно</span>
 <p style="font-size:46px;line-height:1.24;margin-top:12px">Помогли не&nbsp;только страницы: самый крупный регион включили в&nbsp;конце сентября</p></div>""", "", f"background:{SKY}")


def chk(t):
    return f'''<div style="display:flex;gap:28px;align-items:flex-start"><span style="flex:none;width:64px;height:64px;border-radius:16px;background:{TEAL};display:flex;align-items:center;justify-content:center">{ico(CHECK, 42, "#07100E")}</span>
 <p style="font-size:48px;line-height:1.24">{t}</p></div>'''


S[9] = doc("dark", f"""{top('Сохраните', 9)}
<h2 style="font-size:96px">Проверьте до&nbsp;роста бюджета</h2>
<div style="margin:auto 0;display:flex;flex-direction:column;gap:46px">
 {chk('По&nbsp;общему запросу видны все варианты, а&nbsp;не&nbsp;один')}
 {chk('Страница работает на&nbsp;разных телефонах и&nbsp;в&nbsp;разных браузерах')}
 {chk('Вы знаете цену заявки за&nbsp;прошлый месяц, есть с&nbsp;чем сравнить')}
 {chk('Денег хватит на&nbsp;весь месяц без остановок')}
</div>""", DARK_GLOWS)

S[10] = doc("dark", f"""{top('Правило', 10)}
<h2 style="font-size:116px;line-height:1.2">Сначала чините страницу, <span class="hlt">потом добавляйте бюджет</span></h2>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:30px">
 <p class="body" style="max-width:480px">Подпишитесь: разбираю рекламу на&nbsp;реальных цифрах</p>
 <div style="font-size:36px;color:rgba(243,245,244,.8)">Владимир Веселов<br>@veselovpro</div>
</div>""", obj("door.png", "right:30px;bottom:30px;width:400px"), f"background:{NIGHT}")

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
