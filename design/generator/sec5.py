# -*- coding: utf-8 -*-
# Shared building blocks for inner page templates (UA).
from common import *
from dicons import dicon
from sec4 import cta_strip, stars, G_REVIEWS, G_TEXT, G_GREY, G_LINE

PAD_T = 'padding-top: clamp(72px, 6vw, 112px)'
PAD_B = 'padding-bottom: clamp(72px, 6vw, 112px)'
SEC_I = f'{PAD_T}; {PAD_B}'


def crumbs(items):
    lis = []
    for i, t in enumerate(items):
        last = i == len(items) - 1
        if last:
            lis.append(f'<li aria-current="page" style="color: {INK}; font-weight: 500">{t}</li>')
        else:
            lis.append(f'<li><a href="#" class="ul" style="color: {MUTED}">{t}</a></li>'
                       f'<li aria-hidden="true" style="color: rgba(19,24,15,.3)">/</li>')
    return (f'<nav aria-label="Навігаційний ланцюжок" style="font-size: 14.5px; color: {MUTED}">'
            f'<ol style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px">{"".join(lis)}</ol></nav>')


def badges(items, dark=False):
    out = ''
    for ic, t in items:
        bg = 'rgba(243,239,230,.08)' if dark else PAPER
        fg = IVORY if dark else INK
        ring = 'rgba(243,239,230,.16)' if dark else LINE
        out += (f'<span style="display: inline-flex; align-items: center; gap: 10px; height: 48px; padding: 0 18px 0 8px; border-radius: 999px; '
                f'background: {bg}; box-shadow: inset 0 0 0 1px {ring}; color: {fg}; font-size: 15px; font-weight: 500">'
                f'<span style="width: 34px; height: 34px; border-radius: 50%; background: {SAGE if not dark else "rgba(243,239,230,.1)"}; display: grid; place-items: center">{dicon(ic, 24)}</span>{t}</span>')
    return f'<div style="display: flex; flex-wrap: wrap; gap: 10px">{out}</div>'


def ctas(primary='Безкоштовна консультація', href='#consult'):
    return (f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px">'
            f'{btn(primary, href, "g")}{phone_link(False, 21)}</div>')


def inner_hero(crumb_items, eyebrow_text, h1_html, lead, badge_items, right_html, primary='Безкоштовна консультація', bg=IVORY, extra=''):
    return f'''<section aria-labelledby="page-title" style="background: {bg}; padding-top: clamp(28px, 3vw, 48px); {PAD_B}">
  <div style="{WRAP}">
    {crumbs(crumb_items)}
    <div style="margin-top: clamp(32px, 3vw, 56px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 48px 80px; align-items: center">
      <div style="display: flex; flex-direction: column; gap: 28px">
        {eyebrow(eyebrow_text)}
        <h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 5vw, 96px); line-height: .98; letter-spacing: -.045em; color: {INK}; text-wrap: balance">{h1_html}</h1>
        <p style="font-size: clamp(18px, 1.3vw, 21px); line-height: 1.6; color: {MUTED}; max-width: 680px">{lead}</p>
        {badges(badge_items) if badge_items else ''}
        {ctas(primary)}
        {extra}
      </div>
      {right_html}
    </div>
  </div>
</section>'''


def hero_img(key, alt, tag_html='', h='clamp(420px, 38vw, 680px)'):
    return f'''<div style="position: relative; height: {h}; border-radius: 36px; overflow: hidden; background: {FOREST}">
        {img(key, alt, "width: 100%; height: 100%; object-fit: cover")}
        <span style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(16,34,24,0) 55%, rgba(16,34,24,.55) 100%)"></span>
        {tag_html}
      </div>'''


def float_card(title, sub, pos='left: 24px; bottom: 24px'):
    return (f'<div style="position: absolute; {pos}; display: flex; flex-direction: column; gap: 4px; padding: 18px 22px; border-radius: 22px; background: {PAPER}; color: {INK}; max-width: 320px">'
            f'<p style="{FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em">{title}</p>'
            f'<p style="font-size: 14.5px; color: {MUTED}">{sub}</p></div>')


def byline(author=('DOC1', 'Ігнатченко Антон', 'лікар-нарколог'), reviewer=('DOC3', 'Канюка Ольга', 'лікар-невролог'), date='[дата оновлення]'):
    def person(k, n, r, lab):
        return (f'<div style="display: flex; align-items: center; gap: 12px">'
                f'<img src="{src(k)}" alt="" style="width: 44px; height: 44px; border-radius: 50%; object-fit: cover; object-position: top">'
                f'<div style="display: flex; flex-direction: column; line-height: 1.3"><span style="font-size: 13px; color: {MUTED}">{lab}</span>'
                f'<a href="#p-{k.lower()}" class="ul" style="font-size: 15px; font-weight: 600; color: {INK}">{n}, {r}</a></div></div>')
    return (f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 36px; padding-top: 24px; border-top: 1px solid {LINE}">'
            f'{person(*author, "Автор")}{person(*reviewer, "Медично перевірено")}'
            f'<span style="display: inline-flex; align-items: center; gap: 8px; font-size: 14px; color: {MUTED}">{icon("clock", 16)}Оновлено: {date}</span></div>')


def head(eb, h2_html, dark=False, right='', hid=''):
    col = IVORY if dark else INK
    idattr = f' id="{hid}"' if hid else ''
    return f'''<div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 24px 60px">
      <div style="display: flex; flex-direction: column; gap: 24px; max-width: 1100px">
        {eyebrow(eb, dark)}
        <h2{idattr} class="sr" style="{FD}; font-weight: 500; font-size: clamp(36px, 3.8vw, 72px); line-height: 1.02; letter-spacing: -.035em; color: {col}; text-wrap: balance">{h2_html}</h2>
      </div>
      {f'<div class="more-top">{right}</div>' if right else ''}
    </div>'''


def link_more(t, dark=False):
    col = LIME if dark else INK
    return (f'<a href="#" class="lnk lnk-all{" on-dark" if dark else ""}" style="display: inline-flex; align-items: center; gap: 10px; font-weight: 600; font-size: 17px; color: {col}">{t}'
            f'<span class="ar" style="color: {LIME if dark else GREEN}">{icon("arrowR", 20)}</span></a>')


def service_cards(items, cols_min=360):
    out = ''
    for ic, t, d, price in items:
        out += f'''<a href="#" class="card-up sr" style="display: flex; flex-direction: column; gap: 22px; padding: 30px; border-radius: 30px; background: {PAPER}; color: {INK}; box-shadow: inset 0 0 0 1px rgba(19,24,15,.06)">
        <div style="display: flex; align-items: flex-start; justify-content: space-between; gap: 16px">
          <span class="wi" style="width: 76px; height: 76px; border-radius: 24px; background: {SAGE}; color: {INK}; display: grid; place-items: center">{dicon(ic, 48)}</span>
          <span style="width: 48px; height: 48px; border-radius: 50%; background: {FOREST}; color: {IVORY}; display: grid; place-items: center">{icon("arrow", 20)}</span>
        </div>
        <div style="display: flex; flex-direction: column; gap: 10px">
          <h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em; line-height: 1.12">{t}</h3>
          <p style="font-size: 16px; line-height: 1.55; color: {MUTED}">{d}</p>
        </div>
        <p style="margin-top: auto; padding-top: 18px; border-top: 1px solid {LINE}; font-size: 16px; font-weight: 700">{price}</p>
      </a>'''
    return f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, {cols_min}px), 1fr)); gap: 16px">{out}</div>'


def steps_row(items, dark=False):
    out = ''
    for i, (ic, t, d) in enumerate(items):
        bg = 'rgba(243,239,230,.06)' if dark else PAPER
        fg = IVORY if dark else INK
        mut = 'rgba(243,239,230,.74)' if dark else MUTED
        tile = 'rgba(243,239,230,.1)' if dark else SAGE
        out += f'''<article class="sr" style="display: flex; flex-direction: column; gap: 22px; padding: 28px; border-radius: 28px; background: {bg}; color: {fg}">
        <div style="display: flex; align-items: center; justify-content: space-between; gap: 12px">
          <span style="width: 68px; height: 68px; border-radius: 22px; background: {tile}; display: grid; place-items: center">{dicon(ic, 42)}</span>
          <span style="{FD}; font-size: 44px; font-weight: 400; letter-spacing: -.04em; color: {LIME if dark else GREEN}">0{i + 1}</span>
        </div>
        <h3 style="{FD}; font-size: 23px; font-weight: 500; letter-spacing: -.02em; line-height: 1.15">{t}</h3>
        <p style="font-size: 15.5px; line-height: 1.55; color: {mut}">{d}</p>
      </article>'''
    return f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 14px">{out}</div>'


def price_table(title, ic, rows, dark=False, hid='', note=''):
    bg = FOREST if dark else PAPER
    fg = IVORY if dark else INK
    mut = 'rgba(243,239,230,.7)' if dark else MUTED
    ln = LINE_D if dark else LINE
    rs = ''
    for name, sub, price in rows:
        rs += (f'<li style="display: grid; grid-template-columns: minmax(0, 1fr) auto auto; align-items: center; gap: 12px 28px; padding: 20px 0; border-top: 1px solid {ln}">'
               f'<span style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 17.5px; font-weight: 600">{name}</span>'
               f'<span style="font-size: 14.5px; color: {mut}">{sub}</span></span>'
               f'<span style="font-size: 18px; font-weight: 700; white-space: nowrap">{price}</span>'
               f'<a href="#consult" class="hide-s" style="display: inline-flex; align-items: center; height: 42px; padding: 0 16px; border-radius: 999px; box-shadow: inset 0 0 0 1px {ln}; color: {fg}; font-size: 14px; font-weight: 600; white-space: nowrap">Записатися</a></li>')
    idattr = f' id="{hid}"' if hid else ''
    return f'''<article{idattr} class="sr" style="padding: clamp(26px, 2.6vw, 44px); border-radius: 32px; background: {bg}; color: {fg}">
      <div style="display: flex; align-items: center; gap: 18px; margin-bottom: 10px">
        <span style="width: 64px; height: 64px; border-radius: 20px; background: {"rgba(243,239,230,.1)" if dark else SAGE}; display: grid; place-items: center">{dicon(ic, 40)}</span>
        <h3 style="{FD}; font-size: clamp(26px, 2vw, 36px); font-weight: 500; letter-spacing: -.03em">{title}</h3>
      </div>
      <ul style="display: flex; flex-direction: column">{rs}</ul>
      {f'<p style="margin-top: 16px; font-size: 14px; color: {mut}">{note}</p>' if note else ''}
    </article>'''


def faq_block(items, title_html='Поширені <span>запитання</span>', eb='Питання та відповіді', bg=IVORY, sid='faq'):
    out = ''
    for i, (q, a) in enumerate(items):
        op = ' open' if i == 0 else ''
        out += f'''<details{op} style="border-top: 1px solid {LINE}">
        <summary style="display: flex; align-items: center; justify-content: space-between; gap: 24px; padding: 26px 0">
          <h3 style="{FD}; font-size: clamp(19px, 1.5vw, 25px); font-weight: 500; letter-spacing: -.02em; line-height: 1.3; color: {INK}; transition: color .3s">{q}</h3>
          <span class="pl" aria-hidden="true" style="width: 46px; height: 46px; flex: none; border-radius: 50%; background: {PAPER}; color: {INK}; display: grid; place-items: center">{icon("plus", 20, 1.8)}</span>
        </summary>
        <p style="padding: 0 72px 28px 0; font-size: 17px; line-height: 1.65; color: {MUTED}">{a}</p>
      </details>'''
    return f'''<section id="{sid}" style="background: {bg}; {SEC_I}">
  <div style="{WRAP}; display: flex; flex-wrap: wrap; gap: 40px 96px">
    <div class="stk" style="flex: 1 1 380px; min-width: 0; align-self: flex-start; position: sticky; top: 130px; display: flex; flex-direction: column; gap: 24px">
      {eyebrow(eb)}
      <h2 class="sr" style="{FD}; font-weight: 500; font-size: clamp(36px, 3.8vw, 72px); line-height: 1.02; letter-spacing: -.035em; color: {INK}">{title_html}</h2>
      <div style="display: flex; flex-direction: column; gap: 16px; margin-top: 8px; padding: 28px; border-radius: 28px; background: {FOREST}; color: {IVORY}">
        <p style="{FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em">Не знайшли відповіді?</p>
        <p style="font-size: 15.5px; line-height: 1.55; color: rgba(243,239,230,.78)">Нарколог відповість анонімно — цілодобово, без вихідних.</p>
        <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 24px">{btn("Поставити питання", "#consult", "lime", "s")}{phone_link(True, 19)}</div>
      </div>
    </div>
    <div style="flex: 999 1 620px; min-width: 0; border-bottom: 1px solid {LINE}">{out}</div>
  </div>
</section>'''


def review_grid(n=3, dark=True):
    cards = ''
    for name, ini, col, meta, when, text, _ in G_REVIEWS[:n]:
        cards += f'''<figure class="sr" style="display: flex; flex-direction: column; gap: 16px; padding: 26px; border-radius: 20px; background: #FFFFFF; border: 1px solid {G_LINE}; color: {G_TEXT}">
        <figcaption style="display: flex; align-items: center; gap: 14px">
          <span aria-hidden="true" style="width: 46px; height: 46px; flex: none; border-radius: 50%; background: {col}; color: #FFFFFF; display: grid; place-items: center; font-size: 20px; font-weight: 600">{ini}</span>
          <span style="display: flex; flex-direction: column; gap: 2px; min-width: 0; flex: 1"><span style="font-size: 16px; font-weight: 600">{name}</span><span style="font-size: 13px; color: {G_GREY}">{meta}</span></span>
          <span data-picture-slot="contain" style="width: 26px; height: 26px; flex: none; border-radius: 50%; background: #F1F3F4; color: {G_GREY}; display: grid; place-items: center; font-size: 12px; font-weight: 700">G</span>
        </figcaption>
        <div style="display: flex; align-items: center; gap: 10px"><span role="img" aria-label="Оцінка 5 з 5" style="display: inline-flex; gap: 1px">{stars(18)}</span><span style="font-size: 13.5px; color: {G_GREY}">{when}</span></div>
        <blockquote style="font-size: 16px; line-height: 1.6">{text}</blockquote>
      </figure>'''
    return f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: 16px; align-items: stretch">{cards}</div>'


def reviews_sec(title='Відгуки пацієнтів і родин', n=3):
    import re as _re
    return f'''<section style="background: {FOREST}; color: {IVORY}; {SEC_I}; border-radius: clamp(28px, 3vw, 48px)">
  <div style="{WRAP}">
    {head("Відгуки в Google", title, True, link_more("Усі відгуки на Google Картах", True))}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{review_grid(n)}</div>
    {cta_strip("Ваша історія теж може змінитися", "Почніть із безкоштовної анонімної консультації — нарколог на зв’язку цілодобово.", True, ic="heart")}
  </div>
</section>'''


DOC_ORDER = ('DOC1', 'DOC6', 'DOC3', 'DOC2', 'DOC4', 'DOC5')
DOCS = {
    'DOC1': ('Ігнатченко Антон Володимирович', 'Лікар-нарколог', 'Стаж 8+ років', 'Алкогольна та наркотична залежність, наркологічна і психіатрична допомога, психосоматика.'),
    'DOC2': ('Магеря Богдан Олегович', 'Завідувач відділення, провідний педагог-психолог', '15 років із залежними', 'Мотивація на відмову від вживання, співзалежність, групова та індивідуальна робота.'),
    'DOC3': ('Канюка Ольга Павлівна', 'Лікар-невролог першої категорії, рефлексотерапевт', 'Стаж 25 років', 'Відновлення нервової системи після токсичного впливу, лікування болю, рефлексо- та фізіотерапія.'),
    'DOC4': ('Мазниченко Тетяна Віталіївна', 'Практичний психолог', 'Стаж 13+ років', 'Гештальт- та емоційно-фокусована терапія: емоції, стосунки, робота з емоційним болем.'),
    'DOC5': ('Присяжнюк Юлія Михайлівна', 'Психолог, гештальт- та арт-терапевт, сімейний системний терапевт', 'Досвід з 2008 року', 'Сімейна та індивідуальна терапія, наркотична й ігрова залежність, супровід родин під час і після реабілітації.'),
    'DOC6': ('Веньовцева Наталія Юріївна', 'Лікар-психіатр першої категорії, психотерапевт, кандидат медичних наук', 'Досвід 13+ років', 'Діагностика та лікування психічних розладів, зокрема пов’язаних із вживанням психоактивних речовин.'),
}


def doc_card_h(k):
    n, r, e, t = DOCS[k]
    return f'''<article class="hv card-up sr doc-h" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr)); gap: 0; border-radius: 30px; overflow: hidden; background: {PAPER}">
      <a href="#p-{k.lower()}" class="zm doc-ph" style="position: relative; display: block; min-height: 300px; background: {SAGE}">{img(k, n, "position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: top")}</a>
      <div style="display: flex; flex-direction: column; gap: 12px; padding: 30px">
        <span style="align-self: flex-start; display: inline-flex; align-items: center; gap: 8px; padding: 8px 14px; border-radius: 999px; background: {SAGE}; font-size: 13.5px; font-weight: 600; color: {GREEN_D}">{e}</span>
        <h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em; line-height: 1.12; color: {INK}"><a href="#p-{k.lower()}" class="ul" style="color: inherit">{n}</a></h3>
        <p style="font-size: 15.5px; font-weight: 600; color: {GREEN_D}">{r}</p>
        <p style="font-size: 15.5px; line-height: 1.55; color: {MUTED}">{t}</p>
        {docs_strip(k, n)}
        <div style="margin-top: auto; padding-top: 10px; display: flex; flex-wrap: wrap; gap: 14px 22px; align-items: center">
          {btn("Записатися", "#consult", "g", "s")}
          <a href="#p-{k.lower()}" class="lnk" style="display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; color: {INK}">Профіль лікаря<span class="ar" style="color: {GREEN}">{icon("arrowR", 16)}</span></a>
        </div>
      </div>
    </article>'''


ARTICLES = [
    ('FOREST', 'Реабілітація', 'Життя після реабілітації: як не повернутися до вживання', 'Що допомагає втримати результат у перші місяці та як помітити ризик зриву.', '8 хв'),
    ('WRITE', 'Близьким', 'Як зрозуміти, що близькій людині потрібен нарколог', 'Ознаки, на які варто звернути увагу, і як почати розмову без скандалу.', '6 хв'),
    ('PHONE', 'Ігроманія', 'Ігроманія: перші ознаки і що з цим робити', 'Чому ставки затягують і як повернути контроль над грошима та часом.', '5 хв'),
    ('DROP', 'Алкогольна залежність', 'Що відбувається з організмом після запою', 'Як алкоголь впливає на серце, печінку та нервову систему і чому важливий детокс.', '7 хв'),
    ('DRIP', 'Наркологія', 'Крапельниця від запою: як вона працює', 'Що входить у детокс-крапельницю і чому склад підбирає лікар.', '5 хв'),
    ('HANDS', 'Близьким', 'Співзалежність: як допомогти і не зруйнувати себе', 'Межі, підтримка і що робити, коли людина відмовляється лікуватися.', '9 хв'),
    ('SEED', 'Наркотична залежність', 'Детокс і реабілітація: чим вони відрізняються', 'Чому очищення організму — лише перший крок до одужання.', '6 хв'),
    ('GLASS', 'Алкогольна залежність', 'Кодування від алкоголізму: міфи і реальність', 'Як працюють різні методи і чому важлива психотерапія.', '7 хв'),
]


def article_cards(items, cols_min=400, reviewed=True, slider=True):
    out = ''
    for k, cat, t, ex, rt in items:
        rv = (f'<span style="display: inline-flex; align-items: center; gap: 6px; font-size: 13.5px; color: {MUTED}">{icon("shield", 15)}Перевірено лікарем</span>' if reviewed else '')
        out += f'''<article class="hv sr" style="display: flex; flex-direction: column; gap: 18px">
        <a href="#" class="zm" style="display: block; aspect-ratio: 4 / 3; border-radius: 28px">{img(k, "", "width: 100%; height: 100%; object-fit: cover")}</a>
        <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 14px; font-size: 14px; color: {MUTED}">
          <span style="display: inline-flex; align-items: center; height: 32px; padding: 0 12px; border-radius: 999px; background: {SAGE}; color: {GREEN_D}; font-weight: 600">{cat}</span>{rt} читання
        </div>
        <h3 style="{FD}; font-size: clamp(22px, 1.6vw, 28px); font-weight: 500; letter-spacing: -.025em; line-height: 1.18"><a href="#" class="ul" style="color: {INK}">{t}</a></h3>
        <p style="font-size: 16px; line-height: 1.55; color: {MUTED}">{ex}</p>
        {rv}
      </article>'''
    return f'<div{" class=\"bslide\"" if slider else ""} style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, {cols_min}px), 1fr)); gap: 44px 20px">{out}</div>'


def map_block(h='clamp(360px, 30vw, 520px)'):
    return (f'<div style="position: relative">'
            f'<div data-picture-slot style="width: 100%; height: {h}; border-radius: 32px; background: {SAGE}; display: grid; place-items: center; color: {GREEN_D}; font-size: 16px; font-weight: 600">'
            f'Карта Google Maps — вул. Григорія Гуляницького, 29б</div>'
            f'<a href="{ROUTE_URL}" target="_blank" rel="noopener" class="btn btn-g map-route" style="position: absolute; left: 16px; bottom: 16px; display: inline-flex; align-items: center; gap: 12px; height: 54px; padding: 0 8px 0 22px; border-radius: 999px; background: {GREEN}; color: #FFFFFF; font-weight: 600; box-shadow: 0 16px 32px -16px rgba(16,34,24,.6)">'
            f'Прокласти маршрут<span class="ic" style="width: 40px; height: 40px; border-radius: 50%; background: #FFFFFF; color: {GREEN}; display: grid; place-items: center">{icon("arrow", 16)}</span></a></div>')


def gallery_bento(items):
    # items: (key, caption) ×6 — first one big
    cells = ''
    for i, (k, cap) in enumerate(items):
        cls = 'hv sr span2 rspan2' if i == 0 else 'hv sr'
        cells += (f'<figure class="{cls}" style="position: relative; border-radius: 28px; overflow: hidden; min-height: 280px; background: {SAGE}">'
                  f'<span class="zm" style="position: absolute; inset: 0; display: block">{img(k, cap, "width: 100%; height: 100%; object-fit: cover", attrs='data-zoom="bento"')}</span>'
                  f'<figcaption style="position: absolute; left: 16px; bottom: 16px; padding: 9px 14px; border-radius: 999px; background: rgba(251,249,244,.92); font-size: 14px; font-weight: 600; color: {INK}">{cap}</figcaption></figure>')
    bcls = ' class="bento6"' if len(items) == 6 else ''
    return f'<div{bcls} style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); grid-auto-rows: minmax(280px, auto); gap: 14px">{cells}</div>'


def check_list(items, dark=False, ic='check'):
    col = IVORY if dark else INK
    tile = 'rgba(243,239,230,.12)' if dark else SAGE
    return '<ul style="display: flex; flex-direction: column">' + ''.join(
        f'<li style="display: flex; align-items: flex-start; gap: 14px; padding: 15px 0; border-top: 1px solid {LINE_D if dark else LINE}; font-size: 17px; line-height: 1.5; color: {col}">'
        f'<span style="width: 30px; height: 30px; flex: none; border-radius: 50%; background: {tile}; color: {LIME if dark else GREEN_D}; display: grid; place-items: center">{icon(ic, 16, 2)}</span>{t}</li>'
        for t in items) + '</ul>'
