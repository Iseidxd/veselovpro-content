"""Карусель 05: «Из нейросети заявку оставляют втрое чаще». Крупный шрифт для телефона."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CSS5 = CSS + """
.body{font-size:46px;line-height:1.28}
"""
NAVY_BG = "linear-gradient(165deg,#07100E 0%,#0A1E2C 55%,#0E3550 100%)"


def doc(cls, inner, glows="", style=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS5}</style></head>
<body><div class="s {cls}" style="{style}">{glows}<div class="in">{inner}</div></div></body></html>"""


def obj(src, style):
    return f'<img src="img/{src}" alt="" style="position:absolute;{style};filter:drop-shadow(0 40px 60px rgba(0,0,0,.45))">'


slides = {}

# 01 Обложка
slides[1] = doc("dark", f"""
 <div style="display:flex;align-items:center;gap:14px;align-self:flex-start;border:1px solid rgba(243,245,244,.3);border-radius:100px;padding:14px 28px">
  <span style="width:12px;height:12px;border-radius:50%;background:{TEAL}"></span>
  <span class="cap" style="font-weight:500;color:rgba(243,245,244,.85)">Новый канал</span></div>
 <h2 style="font-size:104px;line-height:.98;margin-top:250px;max-width:900px">Из нейросети заявку оставляют <span style="background:{TEAL};color:#07100E;padding:0 14px;border-radius:12px">втрое</span> чаще</h2>
 <p class="body" style="max-width:760px;color:rgba(243,245,244,.85)">Первые три месяца продвижения в&nbsp;ответах ChatGPT, Алисы и&nbsp;Perplexity.</p>
 <div style="margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between">
  <div style="background:rgba(10,22,19,.88);border:1px solid rgba(243,245,244,.16);border-radius:24px;padding:28px 34px;display:flex;flex-direction:column;gap:14px">
   <div style="display:flex;align-items:center;gap:22px"><span class="cap" style="color:rgba(243,245,244,.6);width:230px">из нейросети</span><span class="mono" style="font-weight:700;font-size:58px;color:{TEAL}">12–15%</span></div>
   <div style="height:1px;background:rgba(243,245,244,.16)"></div>
   <div style="display:flex;align-items:center;gap:22px"><span class="cap" style="color:rgba(243,245,244,.6);width:230px">из рекламы</span><span class="mono" style="font-weight:700;font-size:58px;color:{ORANGE}">≈5%</span></div>
  </div>
  <span style="font-size:38px;font-weight:600">Листайте →</span>
 </div>""", f"""
 <div class="glow" style="top:-260px;right:-260px;width:1000px;height:1000px;background:radial-gradient(circle,rgba(61,189,163,.42) 0%,rgba(7,16,14,0) 66%)"></div>
 <div class="glow" style="bottom:-380px;left:-280px;width:900px;height:900px;background:radial-gradient(circle,rgba(45,108,246,.32) 0%,rgba(7,16,14,0) 70%)"></div>
 {obj("chat.png", "right:-70px;top:40px;width:520px;transform:rotate(-6deg)")}""")


# 02 Что изменилось
def bubble(t, dx):
    return (f'<div style="align-self:flex-start;margin-left:{dx}px;background:#fff;border-radius:30px 30px 30px 8px;padding:24px 34px;'
            f'box-shadow:0 14px 34px rgba(11,20,18,.1);font-size:40px;color:#1B2725">{t}</div>')
slides[2] = doc("light", f"""{top('Что изменилось', 2)}
<h2>Спрашивают уже не&nbsp;поиск</h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:10px">
 {bubble('«Посоветуй компанию для…»', 0)}{bubble('«Сравни подрядчиков по…»', 70)}
 {bubble('«Какой сервис лучше, если…»', 20)}{bubble('«Составь рейтинг…»', 110)}
</div>
<p class="body" style="margin-top:auto">Нейросеть отвечает выжимкой и&nbsp;называет 3–5 компаний. Кого нет в&nbsp;ответе, того даже не&nbsp;сравнивают.</p>""", LIGHT_GLOWS)


# 03 Кейс
def row(lab, a, b, d=""):
    return f'''<div style="display:flex;align-items:center;gap:20px;padding:30px 0;border-top:1px solid rgba(243,245,244,.14)">
 <span style="font-size:40px;color:rgba(243,245,244,.85);flex:1">{lab}</span>
 <span class="mono" style="font-size:48px;color:rgba(243,245,244,.45)">{a}</span>
 <span style="font-size:40px;color:rgba(243,245,244,.4)">→</span>
 <span class="mono" style="font-weight:700;font-size:62px;color:{TEAL}">{b}</span></div>'''
slides[3] = doc("dark", f"""{top('Кейс', 3)}
<h2>3 месяца против 3&nbsp;месяцев до</h2>
<div style="display:flex;flex-direction:column;margin-top:20px">
 {row('Переходы из&nbsp;нейросетей', '85', '205')}
 {row('Заявки', '6', '30')}
 {row('Видимость в&nbsp;ответах', '5%', '30%')}
</div>
<p class="body" style="margin-top:auto">Один проект, 25&nbsp;августа – 25&nbsp;ноября против трёх месяцев до&nbsp;старта. Цифры взял меньшие из&nbsp;двух подсчётов.</p>""", DARK_GLOWS)

# 04 Конверсия
slides[4] = doc("light", f"""{top('Конверсия', 4)}
<h2>Почему втрое</h2>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:10px">
 <div class="card" style="border-top:8px solid {TEAL};display:flex;flex-direction:column;gap:14px">
  <span class="mono" style="font-weight:700;font-size:100px;line-height:1;color:#0F7F6B">12–15%</span>
  <span style="font-size:38px;color:#35423F">из&nbsp;перехода в&nbsp;заявку, нейросеть</span></div>
 <div class="card" style="border-top:8px solid {ORANGE};display:flex;flex-direction:column;gap:14px">
  <span class="mono" style="font-weight:700;font-size:100px;line-height:1;color:#B8401F">≈5%</span>
  <span style="font-size:38px;color:#35423F">то&nbsp;же в&nbsp;контекстной рекламе</span></div>
</div>
<div class="blk" style="margin-top:auto"><span class="cap" style="color:{TEAL}">Моя версия</span>
 <p style="font-size:44px;line-height:1.26;margin-top:16px">Человек приходит уже с&nbsp;рекомендацией. Он не&nbsp;выбирает из&nbsp;десяти сайтов: ему посоветовали вас.</p></div>""", LIGHT_GLOWS)


# 05 Шаги 1–2
def stp(n, t, d, dark=True):
    bg = "rgba(10,22,19,.78);border:1px solid rgba(243,245,244,.16)" if dark else "#fff;box-shadow:0 20px 50px rgba(11,20,18,.1)"
    dc = "rgba(243,245,244,.82)" if dark else "#35423F"
    return f'''<div style="background:{bg};border-radius:26px;padding:34px 38px;display:flex;gap:28px;align-items:flex-start">
 <span class="mono" style="font-weight:700;font-size:70px;line-height:1;color:{TEAL}">{n}</span>
 <div style="display:flex;flex-direction:column;gap:10px"><span style="font-size:46px;font-weight:700">{t}</span>
 <span style="font-size:38px;line-height:1.25;color:{dc}">{d}</span></div></div>'''
slides[5] = doc("dark", f"""{top('Как я это делаю', 5)}
<h2 style="max-width:620px">Сначала вопросы и&nbsp;замер</h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:auto">
 {stp('01', 'Вопросы клиентов', 'Собираю 30 живых формулировок: «посоветуй», «сравни», «подбери», «какой лучше».')}
 {stp('02', 'Точка А', 'Проверяю, где вас уже называют, кто стоит рядом и&nbsp;есть&nbsp;ли ссылка на&nbsp;сайт.')}
</div>""", obj("radar.png", "right:-60px;top:170px;width:400px"), f"background:{NAVY_BG}")

# 06 Шаг 3
slides[6] = doc("light", f"""{obj("articles.png", "right:-60px;top:150px;width:470px;transform:rotate(6deg)")}{top('Шаг 3', 6)}
<h2 style="max-width:560px">Пишут о&nbsp;вас другие</h2>
<p class="body" style="max-width:560px">Нейросеть верит не&nbsp;вашему сайту, а&nbsp;тому, что о&nbsp;вас пишут на&nbsp;чужих площадках.</p>
<div style="margin-top:auto;display:flex;flex-direction:column;gap:20px">
 <div class="card"><span class="cap" style="color:#0F7F6B">Форматы</span>
  <p style="font-size:42px;line-height:1.25;margin-top:12px">Рейтинги, обзоры, подборки и&nbsp;сравнения, где вы есть в&nbsp;списке</p></div>
 <div class="card"><span class="cap" style="color:#0F7F6B">Площадки</span>
  <p style="font-size:42px;line-height:1.25;margin-top:12px">VC.ru, TenChat, Дзен, отраслевые сайты и&nbsp;каталоги</p></div>
</div>""", LIGHT_GLOWS)

# 07 Шаги 4–5
slides[7] = doc("dark", f"""{top('Шаги 4–5', 7)}
<h2>Топ-30 и&nbsp;ежемесячный замер</h2>
<div style="display:flex;flex-direction:column;gap:22px;margin-top:auto">
 {stp('04', 'Статьи в&nbsp;топ-30', 'Вывожу эти материалы в&nbsp;первые 30 результатов Яндекса и&nbsp;Google: нейросети берут ответы оттуда.')}
 {stp('05', 'Замер раз в&nbsp;месяц', 'Задаю нейросетям те&nbsp;же 30 вопросов и&nbsp;сравниваю с&nbsp;точкой А: где назвали, где появилась ссылка.')}
</div>""", DARK_GLOWS)


# 08 Честно
def warn(t):
    return f'''<div style="display:flex;gap:24px;align-items:flex-start;padding:26px 0;border-top:1px solid rgba(255,138,91,.25)">
 <span style="width:18px;height:18px;border-radius:50%;background:{ORANGE};flex:none;margin-top:18px"></span>
 <span style="font-size:42px;line-height:1.25">{t}</span></div>'''
slides[8] = doc("dark", f"""<div class="top"><span class="lab" style="background:{ORANGE};color:#07100E">Честно</span><span class="cnt">08 / 10</span></div>
<h2>Где подвох</h2>
<div style="display:flex;flex-direction:column;margin-top:auto">
 {warn('Кейс пока один. Выводы делаю осторожно.')}
 {warn('Первые упоминания появляются на&nbsp;2–3 месяц, стабильно через 4–6.')}
 {warn('Без внешних источников доверия нейросеть вас не&nbsp;назовёт, сколько ни&nbsp;правь сайт.')}
 {warn('205 переходов за&nbsp;3 месяца. Это канал в&nbsp;довесок к&nbsp;рекламе, а&nbsp;не&nbsp;вместо неё.')}
</div>""", f"""<div class="glow" style="top:-280px;right:-260px;width:950px;height:950px;background:radial-gradient(circle,rgba(255,138,91,.3) 0%,rgba(7,16,14,0) 66%)"></div>""")

# 09 Цена
def inc(n, t):
    return f'''<div class="card" style="display:flex;align-items:center;gap:28px;padding:28px 36px">
 <span class="mono" style="font-weight:700;font-size:64px;color:#0F7F6B;min-width:110px">{n}</span>
 <span style="font-size:40px;line-height:1.2;color:#1B2725">{t}</span></div>'''
slides[9] = doc("light", f"""{top('Сколько стоит', 9)}
<h2>$667 в&nbsp;месяц</h2>
<div style="display:flex;flex-direction:column;gap:18px">
 {inc('30', 'вопросов клиентов в&nbsp;работе')}{inc('10', 'внешних материалов в&nbsp;месяц')}{inc('1', 'отчёт с&nbsp;замером раз в&nbsp;месяц')}
</div>
<p class="body" style="margin-top:auto">Подходит, где клиент выбирает и&nbsp;сравнивает перед покупкой: услуги для бизнеса, медицина, ремонт, недвижимость, обучение.</p>""", LIGHT_GLOWS)


# 10 Финал
def fact(n, t):
    return f'''<div style="background:rgba(10,22,19,.75);border:1px solid rgba(243,245,244,.14);border-radius:20px;padding:28px;display:flex;flex-direction:column;gap:10px">
      <span class="mono" style="font-weight:700;font-size:82px;line-height:1;color:{TEAL}">{n}</span>
      <span style="font-size:36px;line-height:1.2;color:rgba(243,245,244,.85)">{t}</span></div>'''
slides[10] = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS5}</style></head><body>
<div class="s dark" style="background:{NAVY_BG}">
 <div class="glow" style="top:-200px;right:-220px;width:900px;height:900px;background:radial-gradient(circle,rgba(61,189,163,.4) 0%,rgba(7,16,14,0) 66%)"></div>
 <img src="img/final.jpg" alt="" style="position:absolute;right:58px;top:96px;width:340px;height:340px;border-radius:32px;object-fit:cover;object-position:50% 30%;border:3px solid rgba(61,189,163,.55);box-shadow:0 24px 70px rgba(0,0,0,.6);transform:rotate(3deg)">
 <div class="in" style="justify-content:space-between">
  <div style="display:flex;flex-direction:column;gap:22px;max-width:560px">
   <span class="cap" style="color:{TEAL};font-weight:500;letter-spacing:.1em">Кто это писал</span>
   <h2 style="font-size:86px;line-height:.94">Владимир<br>Веселов</h2>
   <p style="font-size:44px;line-height:1.25;color:rgba(243,245,244,.86)">Считаю, откуда приходят деньги, а&nbsp;не&nbsp;клики.</p>
  </div>
  <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px">{fact('7','лет в маркетинге')}{fact('150+','бизнесов через руки')}{fact('7','человек в команде')}</div>
  <div style="background:linear-gradient(135deg,rgba(61,189,163,.22),rgba(45,108,246,.18));border:1px solid rgba(243,245,244,.18);border-radius:26px;padding:40px;display:flex;flex-direction:column;gap:26px">
   <p style="font-size:44px;line-height:1.25">Проверю, называют&nbsp;ли вас нейросети. Напишите в&nbsp;телеграм, ссылка в&nbsp;шапке.</p>
   <div style="display:flex;align-items:center;justify-content:space-between;gap:20px">
    <span class="mono" style="font-size:36px;color:{TEAL}">vveselov.pro</span>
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
