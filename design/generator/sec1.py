# -*- coding: utf-8 -*-
from common import *
from dicons import dicon
from sec4 import cta_strip

# ---------------- MENU DATA (favor-style split: вдома / стаціонар / амбулаторно / реабілітація) ----------------
MEGA = {
    'home': {
        'nav': '⟪Вдома‖На дому⟫',
        'label': '⟪Послуги вдома‖Услуги на дому⟫',
        'title': '⟪Нарколог приїде до вас‖Нарколог приедет к вам⟫',
        'desc': '⟪Цілодобовий виїзд по Києву. Лікар огляне, поставить крапельницю і залишить рекомендації — без черг і зайвих очей.‖Круглосуточный выезд по Киеву. Врач осмотрит, поставит капельницу и оставит рекомендации — без очередей и лишних глаз.⟫',
        'all': '⟪Усі послуги вдома‖Все услуги на дому⟫',
        'links': [
            ('⟪Виклик нарколога додому‖Вызов нарколога на дом⟫', '⟪Огляд і допомога на місці‖Осмотр и помощь на месте⟫'),
            ('⟪Виведення з запою вдома‖Вывод из запоя на дому⟫', '⟪Детокс і стабілізація стану‖Детокс и стабилизация состояния⟫'),
            ('⟪Крапельниця від алкоголю вдома‖Капельница от алкоголя на дому⟫', '⟪Зняття інтоксикації‖Снятие интоксикации⟫'),
            ('⟪Детоксикація вдома‖Детоксикация на дому⟫', '⟪Очищення під контролем лікаря‖Очищение под контролем врача⟫'),
            ('⟪Кодування вдома‖Кодирование на дому⟫', '⟪Після огляду, без протипоказань‖После осмотра, без противопоказаний⟫'),
            ('⟪Консультація родини вдома‖Консультация семьи на дому⟫', '⟪Як говорити з близькою людиною‖Как говорить с близким человеком⟫'),
        ],
        'img': 'HOMEVISIT', 'img_alt': '⟪Нарколог на виклику вдома‖Нарколог на вызове на дому⟫',
        'promo': '⟪Виїзд по Києву 24/7‖Выезд по Киеву 24/7⟫', 'promo_sub': '⟪Анонімно, без розголосу‖Анонимно, без огласки⟫',
        'icon': 'homevisit', 'icons': ['homevisit', 'nobottle', 'drip', 'detox', 'shield', 'family'],
    },
    'stat': {
        'nav': '⟪Стаціонар‖Стационар⟫',
        'label': '⟪Стаціонар‖Стационар⟫',
        'title': '⟪Лікування під наглядом 24/7‖Лечение под наблюдением 24/7⟫',
        'desc': '⟪Окремий будинок із садом: цілодобовий медичний контроль, тиша і приватність замість лікарняних коридорів.‖Отдельный дом с садом: круглосуточный медицинский контроль, тишина и приватность вместо больничных коридоров.⟫',
        'all': '⟪Усе про стаціонар‖Всё о стационаре⟫',
        'links': [
            ('⟪Наркологічний стаціонар‖Наркологический стационар⟫', '⟪Цілодобовий нагляд лікаря‖Круглосуточное наблюдение врача⟫'),
            ('⟪Виведення з запою в стаціонарі‖Вывод из запоя в стационаре⟫', '⟪При важкому і тривалому запої‖При тяжёлом и длительном запое⟫'),
            ('⟪Детоксикація в стаціонарі‖Детоксикация в стационаре⟫', '⟪Алкогольна і наркотична‖Алкогольная и наркотическая⟫'),
            ('⟪Лікування алкоголізму в стаціонарі‖Лечение алкоголизма в стационаре⟫', '⟪Детокс, терапія, психолог‖Детокс, терапия, психолог⟫'),
            ('⟪Лікування наркоманії в стаціонарі‖Лечение наркомании в стационаре⟫', '⟪Безпечне зняття абстиненції‖Безопасное снятие абстиненции⟫'),
            ('⟪Умови проживання‖Условия проживания⟫', '⟪Кімнати, харчування, сад‖Комнаты, питание, сад⟫'),
        ],
        'img': 'ROOM', 'img_alt': '⟪Кімната для пацієнтів у стаціонарі‖Комната для пациентов в стационаре⟫',
        'promo': '⟪Кімнати для пацієнтів‖Комнаты для пациентов⟫', 'promo_sub': '⟪Подивитися умови‖Посмотреть условия⟫',
        'icon': 'bed', 'icons': ['bed', 'bedclock', 'detox', 'glass', 'capsule', 'house'],
    },
    'amb': {
        'nav': '⟪Амбулаторно‖Амбулаторно⟫',
        'label': '⟪Амбулаторне лікування‖Амбулаторное лечение⟫',
        'title': '⟪Лікування без відриву від життя‖Лечение без отрыва от жизни⟫',
        'desc': '⟪Приходите на процедури та сесії за записом — і повертаєтеся додому, до роботи та родини.‖Приходите на процедуры и сессии по записи — и возвращаетесь домой, к работе и семье.⟫',
        'all': '⟪Усі послуги в центрі‖Все услуги в центре⟫',
        'links': [
            ('⟪Консультація нарколога‖Консультация нарколога⟫', '⟪Огляд і план лікування‖Осмотр и план лечения⟫'),
            ('⟪Кодування від алкоголізму‖Кодирование от алкоголизма⟫', '⟪Медикаментозні та психотерапевтичні методи‖Медикаментозные и психотерапевтические методы⟫'),
            ('⟪Кодування від наркоманії‖Кодирование от наркомании⟫', '⟪Після детоксу та огляду‖После детокса и осмотра⟫'),
            ('⟪Крапельниця в центрі‖Капельница в центре⟫', '⟪Детокс у затишному кабінеті‖Детокс в уютном кабинете⟫'),
            ('⟪Лікування ігроманії‖Лечение игромании⟫', '⟪Психотерапія і контроль‖Психотерапия и контроль⟫'),
            ('⟪Консультація психолога‖Консультация психолога⟫', '⟪Індивідуально та для родини‖Индивидуально и для семьи⟫'),
        ],
        'img': 'OFFICE', 'img_alt': '⟪Кабінет лікаря‖Кабинет врача⟫',
        'promo': '⟪Кабінет психолога‖Кабинет психолога⟫', 'promo_sub': '⟪Сесії за записом‖Сессии по записи⟫',
        'icon': 'stetho', 'icons': ['stetho', 'shield', 'capsule', 'drip', 'dice', 'chat'],
    },
    'rehab': {
        'nav': '⟪Реабілітація‖Реабилитация⟫',
        'label': '⟪Реабілітація‖Реабилитация⟫',
        'title': '⟪Життя після детоксу‖Жизнь после детокса⟫',
        'desc': '⟪Програма, яка працює з причинами залежності й допомагає не повернутися до вживання.‖Программа, которая работает с причинами зависимости и помогает не вернуться к употреблению.⟫',
        'all': '⟪Усі програми реабілітації‖Все программы реабилитации⟫',
        'links': [
            ('⟪Реабілітація алкозалежних‖Реабилитация алкозависимых⟫', '⟪Групова та індивідуальна терапія‖Групповая и индивидуальная терапия⟫'),
            ('⟪Реабілітація наркозалежних‖Реабилитация наркозависимых⟫', '⟪Робота з тягою та тригерами‖Работа с тягой и триггерами⟫'),
            ('⟪Реабілітація при ігроманії‖Реабилитация при игромании⟫', '⟪Лудоманія, ставки, казино‖Лудомания, ставки, казино⟫'),
            ('⟪Постреабілітаційна підтримка‖Постреабилитационная поддержка⟫', '⟪Профілактика зриву‖Профилактика срыва⟫'),
            ('⟪Допомога родині‖Помощь семье⟫', '⟪Співзалежність і мотивація‖Созависимость и мотивация⟫'),
            ('⟪Групи підтримки‖Группы поддержки⟫', '⟪Для пацієнтів і рідних‖Для пациентов и родных⟫'),
        ],
        'img': 'GROUP', 'img_alt': '⟪Зал для групових занять‖Зал для групповых занятий⟫',
        'promo': '⟪Групова терапія‖Групповая терапия⟫', 'promo_sub': '⟪Як проходить програма‖Как проходит программа⟫',
        'icon': 'sprout', 'icons': ['sprout', 'head', 'dice', 'path', 'family', 'group'],
    },
    'about': {
        'nav': '⟪Про центр‖О центре⟫',
        'label': '⟪Про центр‖О центре⟫',
        'title': '⟪Приватний центр у Києві‖Частный центр в Киеве⟫',
        'desc': '⟪Наркологічна та психологічна допомога в одному місці: лікар-нарколог, невролог і психологи працюють однією командою.‖Наркологическая и психологическая помощь в одном месте: врач-нарколог, невролог и психологи работают одной командой.⟫',
        'all': '⟪Про RECOVERY‖О RECOVERY⟫',
        'links': [
            ('⟪Лікарі‖Врачи⟫', '⟪Спеціалісти центру‖Специалисты центра⟫'),
            ('⟪Умови проживання‖Условия проживания⟫', '⟪Будинок, кімнати, сад‖Дом, комнаты, сад⟫'),
            ('⟪Фотогалерея‖Фотогалерея⟫', '⟪Як виглядає центр‖Как выглядит центр⟫'),
            ('⟪Відгуки‖Отзывы⟫', '⟪Історії пацієнтів і родин‖Истории пациентов и семей⟫'),
            ('⟪Ліцензія та документи‖Лицензия и документы⟫', '⟪Ліцензія МОЗ, сертифікати‖Лицензия МОЗ, сертификаты⟫'),
            ('⟪Контакти‖Контакты⟫', '⟪Як нас знайти‖Как нас найти⟫'),
        ],
        'img': 'HOUSE_EVE', 'img_alt': '⟪Будинок центру RECOVERY ввечері‖Дом центра RECOVERY вечером⟫',
        'promo': '⟪Окремий будинок із садом‖Отдельный дом с садом⟫', 'promo_sub': '⟪Фотогалерея‖Фотогалерея⟫',
        'icon': 'heart', 'icons': ['doctor', 'house', 'gallery', 'review', 'license', 'pin'],
    },
}

BLOG_LINKS = ['⟪Алкоголізм‖Алкоголизм⟫', '⟪Наркоманія‖Наркомания⟫', '⟪Ігроманія‖Игромания⟫',
              '⟪Близьким‖Близким⟫', '⟪Реабілітація‖Реабилитация⟫']


def mega_panel(key, static=False):
    m = MEGA[key]
    links = ''
    for (t, d), ic in zip(m['links'], m['icons']):
        links += (f'<a href="#" class="ml" style="display: flex; align-items: center; gap: 16px; padding: 12px 14px; '
                  f'border-radius: 18px; color: {INK}">'
                  f'<span class="mi" style="width: 56px; height: 56px; flex: none; border-radius: 17px; background: {SAGE}; color: {INK}; display: grid; place-items: center">{dicon(ic, 36)}</span>'
                  f'<span style="display: flex; flex-direction: column; gap: 3px; min-width: 0; flex: 1">'
                  f'<span style="font-size: 16px; font-weight: 600; letter-spacing: -.01em; line-height: 1.3">{t}</span>'
                  f'<span style="font-size: 13.5px; line-height: 1.35; color: {MUTED}">{d}</span></span></a>')
    cls = '' if static else ' class="mega"'
    return f'''<div{cls}>
  <div style="{WRAP}">
    <div style="background: {PAPER}; border: 1px solid rgba(19,24,15,.08); border-top: 0; border-radius: 0 0 30px 30px; box-shadow: 0 50px 90px -50px rgba(16,34,24,.45); padding: 26px 28px; display: flex; flex-wrap: wrap; gap: 24px 40px">
      <div style="flex: 1 1 260px; max-width: 330px; display: flex; flex-direction: column; gap: 12px; padding: 14px 24px 14px 10px; border-right: 1px solid {LINE}">
        <p style="font-size: 12.5px; font-weight: 600; letter-spacing: .18em; text-transform: uppercase; color: {GREEN_D}">{m["label"]}</p>
        <p style="{FD}; font-size: 27px; font-weight: 500; line-height: 1.08; letter-spacing: -.03em; color: {INK}">{m["title"]}</p>
        <p style="font-size: 14.5px; line-height: 1.55; color: {MUTED}">{m["desc"]}</p>
        <div style="margin-top: auto; padding-top: 8px; display: flex; flex-direction: column; gap: 10px">
          <a href="{PHONE1_TEL}" style="display: inline-flex; align-items: center; gap: 10px; font-size: 19px; font-weight: 600; color: {INK}">{icon("phone", 18)}{PHONE1}</a>
          <a href="#" class="lnk" style="display: inline-flex; align-items: center; gap: 10px; font-size: 15px; font-weight: 600; color: {GREEN_D}">{m["all"]}<span class="ar">{icon("arrowR", 17)}</span></a>
        </div>
      </div>
      <div style="flex: 999 1 640px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 4px; align-content: start">{links}</div>
    </div>
  </div>
</div>'''


def nav_item(key, static_open=False):
    m = MEGA[key]
    active = f'; color: {GREEN_D}' if static_open else ''
    chev_rot = '; transform: rotate(180deg)' if static_open else ''
    return (f'<div class="ni" style="display: flex; align-items: stretch">'
            f'<a href="#" aria-haspopup="true" style="display: inline-flex; align-items: center; gap: 6px; padding: 0 12px; '
            f'font-size: 15.5px; font-weight: 500; color: {INK}; white-space: nowrap{active}">{m["nav"]}'
            f'<span class="chev" style="display: inline-flex{chev_rot}">{icon("chev", 16, 1.8)}</span></a>'
            f'{"" if static_open else mega_panel(key)}</div>')


def lang_switch(lang, dark=True):
    on = f'color: {FOREST}; background: {LIME}' if dark else f'color: {IVORY}; background: {FOREST}'
    off = f'color: {IVORY}' if dark else f'color: {INK}'
    ring = 'rgba(243,239,230,.24)' if dark else 'rgba(19,24,15,.2)'
    if lang == 'uk':
        a = f'<span aria-current="true" style="padding: 5px 10px; border-radius: 999px; font-weight: 700; {on}">UA</span>'
        b = f'<a href="V6ru.dc.html" class="lang-a" hreflang="ru" lang="ru" style="padding: 5px 10px; border-radius: 999px; font-weight: 600; {off}">RU</a>'
    else:
        a = f'<a href="V6.dc.html" class="lang-a" hreflang="uk" lang="uk" style="padding: 5px 10px; border-radius: 999px; font-weight: 600; {off}">UA</a>'
        b = f'<span aria-current="true" style="padding: 5px 10px; border-radius: 999px; font-weight: 700; {on}">RU</span>'
    return (f'<nav aria-label="⟪Мова сайту‖Язык сайта⟫" style="display: inline-flex; align-items: center; gap: 2px; padding: 3px; '
            f'border-radius: 999px; box-shadow: inset 0 0 0 1px {ring}; font-size: 12.5px; letter-spacing: .06em">{a}{b}</nav>')


def messengers(dark=True, size=34):
    col = IVORY if dark else INK
    ring = 'rgba(243,239,230,.24)' if dark else 'rgba(19,24,15,.18)'
    out = ''
    for ic, lab in (('viber', 'Viber'), ('wa', 'WhatsApp'), ('tg', 'Telegram')):
        tgt = '' if ic == 'viber' else ' target="_blank" rel="noopener"'
        out += (f'<a href="{MSG_LINKS[ic]}"{tgt} aria-label="{lab}" class="btn msg {"msg-d" if dark else "msg-l"}" style="width: {size}px; height: {size}px; border-radius: 50%; '
                f'display: grid; place-items: center; color: {col}; box-shadow: inset 0 0 0 1px {ring}">{icon(ic, int(size*0.5))}</a>')
    return f'<div style="display: flex; gap: 8px">{out}</div>'


def header(lang, open_key=None):
    """Utility bar + sticky header with mega menus. open_key renders that mega panel statically (for the menu artboard)."""
    navs = ''
    for k in ('home', 'stat', 'amb', 'rehab', 'about'):
        navs += nav_item(k, static_open=(k == open_key))
    blog_drop = ''.join(
        f'<a href="#blog-cat" class="ml" style="display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 16px; border-radius: 14px; color: {INK}; font-size: 15.5px; font-weight: 500">{t}<span class="ar" style="color: {GREEN}">{icon("arrowR", 16)}</span></a>'
        for t in BLOG_LINKS)
    navs += (f'<a href="#prices" class="nl" style="display: inline-flex; align-items: center; padding: 0 12px; font-size: 15.5px; font-weight: 500; color: {INK}">⟪Ціни‖Цены⟫</a>'
             f'<div class="ni ni-r" style="display: flex; align-items: stretch">'
             f'<a href="#blog" aria-haspopup="true" style="display: inline-flex; align-items: center; gap: 6px; padding: 0 12px; font-size: 15.5px; font-weight: 500; color: {INK}">⟪Блог‖Блог⟫'
             f'<span class="chev" style="display: inline-flex">{icon("chev", 16, 1.8)}</span></a>'
             f'<div class="drop" style="padding: 8px; background: {PAPER}; border: 1px solid rgba(19,24,15,.08); border-radius: 0 0 22px 22px; box-shadow: 0 40px 70px -40px rgba(16,34,24,.45); display: flex; flex-direction: column; gap: 2px">{blog_drop}</div></div>'
             f'<a href="#contacts" class="nl" style="display: inline-flex; align-items: center; padding: 0 12px; font-size: 15.5px; font-weight: 500; color: {INK}">⟪Контакти‖Контакты⟫</a>')
    static_panel = mega_panel(open_key, static=True) if open_key else ''
    return f'''<div style="background: {FOREST}; color: {IVORY}; font-size: 13.5px">
  <div class="ubar" style="{WRAP}; min-height: 46px; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 28px; padding-top: 6px; padding-bottom: 6px">
    <p class="ubar-t" style="display: inline-flex; align-items: center; gap: 12px; color: {IVORY}"><span class="pulse" style="width: 8px; height: 8px; border-radius: 50%; background: {LIME}"></span>⟪Нарколог на зв’язку цілодобово‖Нарколог на связи круглосуточно⟫<span class="hide-s" style="opacity: .5">/</span><span class="hide-s">⟪Анонімно‖Анонимно⟫</span><span class="hide-s" style="opacity: .5">/</span><span class="hide-s">⟪Виїзд по Києву‖Выезд по Киеву⟫</span></p>
    <div style="margin-left: auto; display: flex; flex-wrap: wrap; align-items: center; gap: 10px 26px">
      <a href="#contacts" class="hide-m hl" style="display: inline-flex; align-items: center; gap: 8px; color: {IVORY}">{icon("pin", 16)}{ADDR}</a>
      <a href="mailto:{EMAIL}" class="hide-m hl" style="display: inline-flex; align-items: center; gap: 8px; color: {IVORY}">{icon("mail", 16)}{EMAIL}</a>
      <span class="hide-s">{messengers(True, 32)}</span>
      @@LANGSW@@
    </div>
  </div>
</div>
<header style="position: sticky; top: 0; z-index: 50; background: rgba(243,239,230,.88); backdrop-filter: saturate(1.4) blur(18px); -webkit-backdrop-filter: saturate(1.4) blur(18px); border-bottom: 1px solid rgba(19,24,15,.08)">
  <div class="hdr-in" style="{WRAP}; display: flex; align-items: stretch; gap: 18px; min-height: 92px">
    <a href="#top" aria-label="⟪RECOVERY — на головну‖RECOVERY — на главную⟫" style="display: flex; align-items: center; flex: none">{img("LOGO", "RECOVERY", "height: 46px; width: auto", "hdr-logo")}</a>
    <div class="hdr-msg hide-m" style="display: flex; align-items: center; margin-left: 28px">{messengers(False, 38)}</div>
    <nav class="nav" aria-label="⟪Основне меню‖Основное меню⟫" style="display: flex; align-items: stretch; margin-left: auto">{navs}</nav>
    <div style="display: flex; align-items: center; gap: 18px; margin-left: auto">
      <a href="{PHONE1_TEL}" class="hide-s hd" style="display: flex; flex-direction: column; line-height: 1.15; color: {INK}">
        <span style="font-size: 19px; font-weight: 700; letter-spacing: -.01em; white-space: nowrap">{PHONE1}</span>
        <span style="font-size: 12.5px; color: {MUTED}">⟪цілодобово, анонімно‖круглосуточно, анонимно⟫</span>
      </a>
      <span class="hide-l" style="display: flex; align-items: center">{btn("⟪Консультація 24/7‖Консультация 24/7⟫", "#contacts", "g", "s")}</span>
      <a href="{PHONE1_TEL}" class="show-s hdr-call" aria-label="⟪Подзвонити‖Позвонить⟫" style="width: 46px; height: 46px; border-radius: 50%; background: {GREEN}; color: #FFFFFF; align-items: center; justify-content: center">{icon("phone", 20)}</a>
      <button type="button" class="burger" data-menu-open aria-controls="mnav" aria-expanded="false" aria-label="⟪Відкрити меню‖Открыть меню⟫" style="width: 52px; height: 52px; border-radius: 50%; border: 0; background: {INK}; color: {IVORY}; align-items: center; justify-content: center">{icon("menu", 22, 1.8)}</button>
    </div>
  </div>
  <span class="prog" aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: -1px; height: 2px; background: {GREEN}"></span>
  {static_panel}
</header>
{mobile_nav() if not open_key else ''}'''


# ---------------- HERO ----------------
def hero():
    avatars = ''.join(
        f'<img src="{src(k)}" alt="" style="width: 46px; height: 46px; border-radius: 50%; object-fit: cover; object-position: top; border: 2px solid {FOREST}; margin-left: {"0" if i == 0 else "-12px"}">'
        for i, k in enumerate(('DOC1', 'DOC2', 'DOC3', 'DOC4')))
    stats = [
        ('24/7', '⟪Виїзд нарколога додому по Києву‖Выезд нарколога на дом по Киеву⟫'),
        ('3', '⟪Формати лікування: вдома, амбулаторно, стаціонар‖Формата лечения: на дому, амбулаторно, стационар⟫'),
        ('25', '⟪Років — найбільший стаж лікаря в команді‖Лет — наибольший стаж врача в команде⟫'),
        ('100%', '⟪Анонімність і лікарська таємниця‖Анонимность и врачебная тайна⟫'),
    ]
    st = ''
    for i, (n, t) in enumerate(stats):
        st += (f'<div class="fd" style="--d: {i + 6}; display: flex; flex-direction: column; gap: 14px; padding-top: 26px; border-top: 1px solid {LINE}">'
               f'<p style="{FD}; font-size: clamp(56px, 5vw, 96px); font-weight: 400; line-height: .9; letter-spacing: -.05em; color: {INK}">{n}</p>'
               f'<p style="font-size: 16px; line-height: 1.45; color: {MUTED}; max-width: 300px">{t}</p></div>')
    return f'''<section id="top" aria-labelledby="hero-title" style="position: relative; padding-top: clamp(40px, 4vw, 72px); padding-bottom: clamp(72px, 7vw, 120px)">
  <div style="{WRAP}">
    <div class="fd" style="--d: 0; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px 32px">
      <a href="{ROUTE_URL}" target="_blank" rel="noopener" class="hero-pill route-pill" aria-label="⟪Прокласти маршрут до центру RECOVERY‖Проложить маршрут к центру RECOVERY⟫" style="display: inline-flex; align-items: center; gap: 12px; padding: 8px 8px 8px 12px; border-radius: 999px; background: {PAPER}; box-shadow: inset 0 0 0 1px {LINE}; font-size: 14.5px; font-weight: 500; color: {INK}">
        <span style="display: grid; place-items: center; width: 26px; height: 26px; flex: none; border-radius: 50%; background: {FOREST}"><span class="pulse" style="width: 8px; height: 8px; border-radius: 50%; background: {LIME}"></span></span><span>⟪Наркологічний <span class="hide-s">реабілітаційний </span>центр RECOVERY‖Наркологический <span class="hide-s">реабилитационный </span>центр RECOVERY⟫</span>
        <span class="rp-cta" style="display: inline-flex; align-items: center; gap: 8px; height: 34px; padding: 0 6px 0 14px; border-radius: 999px; background: {GREEN}; color: #FFFFFF; font-size: 13.5px; font-weight: 600; white-space: nowrap"><span class="hide-s">⟪Прокласти маршрут‖Проложить маршрут⟫</span><span class="show-s-i">⟪Маршрут‖Маршрут⟫</span><span class="ar" style="width: 24px; height: 24px; border-radius: 50%; background: rgba(255,255,255,.18)">{icon("arrow", 14)}</span></span>
      </a>
      <button type="button" data-zoom-open="license" class="hide-s lic-link" style="display: inline-flex; align-items: center; gap: 8px; padding: 0; border: 0; background: none; font: inherit; font-size: 14.5px; color: {MUTED}; cursor: zoom-in">{icon("doc", 16)}⟪Ліцензія МОЗ України № 1285 · переглянути‖Лицензия МОЗ Украины № 1285 · посмотреть⟫</button>
    </div>
    <div style="position: relative; margin-top: clamp(28px, 3vw, 48px)">
      <h1 id="hero-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 6.6vw, 128px); line-height: .94; letter-spacing: -.048em; color: {INK}">
        <span class="ln"><span style="--d: 0">⟪Наркологічна клініка‖Наркологическая клиника⟫</span></span>
        <span class="ln" style="padding-left: clamp(0px, calc(30vw - 120px), 460px)"><span style="--d: 1">⟪у Києві: лікуємо‖в Киеве: лечим⟫</span></span>
        <span class="ln"><span style="--d: 2; {FS}; font-size: 1.12em; letter-spacing: -.02em; color: {GREEN}">⟪вдома і в стаціонарі‖на дому и в стационаре⟫</span></span>
      </h1>
      <p class="fd hide-m" style="--d: 3; position: absolute; left: 0; top: clamp(56px, 6.9vw, 134px); width: clamp(220px, calc(30vw - 170px), 360px); padding-top: 14px; border-top: 1px solid rgba(19,24,15,.3); font-size: 15px; line-height: 1.5; color: {MUTED}">⟪Приватний наркологічний і реабілітаційний центр. Алкоголізм, наркоманія, ігроманія — і підтримка родини.‖Частный наркологический и реабилитационный центр. Алкоголизм, наркомания, игромания — и поддержка семьи.⟫</p>
    </div>
    <div class="fd" style="--d: 3; margin-top: clamp(36px, 3.6vw, 60px); display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 32px 72px">
      <p style="flex: 1 1 520px; font-size: clamp(18px, 1.3vw, 21px); line-height: 1.6; color: {MUTED}; max-width: 720px">⟪Виведення з запою, детокс, кодування та реабілітація. Приїдемо додому за викликом, проведемо лікування в центрі або приймемо в стаціонар — анонімно, без осуду, з повагою до вас і вашої родини.‖Вывод из запоя, детокс, кодирование и реабилитация. Приедем на дом по вызову, проведём лечение в центре или примем в стационар — анонимно, без осуждения, с уважением к вам и вашей семье.⟫</p>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px">
        {btn("⟪Безкоштовна консультація‖Бесплатная консультация⟫", "#consult", "g")}
        {phone_link(False, 22)}
      </div>
    </div>
    <div style="position: relative; margin-top: clamp(56px, 5vw, 96px)">
      <div class="sr-clip" style="position: relative; height: clamp(420px, 36vw, 700px); border-radius: 36px; overflow: hidden; background: {FOREST}">
        <span class="hero-zoom" style="position: absolute; inset: 0; display: block"><img class="kb" src="{src("HOUSE_DAY")}" alt="⟪Будинок наркологічного центру RECOVERY у Києві‖Дом наркологического центра RECOVERY в Киеве⟫" style="width: 100%; height: 100%; object-fit: cover; object-position: 50% 45%"></span>
        <span style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(16,34,24,0) 50%, rgba(16,34,24,.55) 100%)"></span>
        <p style="position: absolute; left: 28px; top: 28px; display: inline-flex; align-items: center; gap: 10px; padding: 10px 16px; border-radius: 999px; background: rgba(251,249,244,.86); backdrop-filter: blur(10px); font-size: 14px; font-weight: 500; color: {INK}">{icon("pin", 16)}⟪Окремий будинок із садом · Київ‖Отдельный дом с садом · Киев⟫</p>
        <div class="hide-s" style="position: absolute; left: 28px; bottom: 28px; max-width: 470px; display: flex; flex-direction: column; gap: 16px; padding: 24px 26px; border-radius: 26px; background: rgba(16,34,24,.6); backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px); color: {IVORY}">
          <div style="display: flex">{avatars}</div>
          <p style="font-size: 17px; line-height: 1.5">⟪Нарколог, невролог і психологи — одна команда і один план лікування для кожного пацієнта.‖Нарколог, невролог и психологи — одна команда и один план лечения для каждого пациента.⟫</p>
          <a href="#team" class="lnk" style="align-self: flex-start; display: inline-flex; align-items: center; gap: 10px; color: {LIME}; font-weight: 600">⟪Познайомитися з лікарями‖Познакомиться с врачами⟫<span class="ar">{icon("arrowR", 18)}</span></a>
        </div>
        <div class="hide-m" style="position: absolute; right: 28px; bottom: 28px; width: 360px; display: flex; flex-direction: column; gap: 12px; padding: 26px; border-radius: 26px; background: {PAPER}; color: {INK}">
          <p style="font-size: 14px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: {GREEN_D}">⟪Потрібна допомога зараз?‖Нужна помощь сейчас?⟫</p>
          <a href="{PHONE1_TEL}" class="hd" style="{FD}; font-size: 34px; font-weight: 500; letter-spacing: -.03em; color: {INK}">{PHONE1}</a>
          <p style="font-size: 15px; line-height: 1.5; color: {MUTED}">⟪Нарколог відповідає цілодобово. Розмова анонімна і ні до чого не зобов’язує.‖Нарколог отвечает круглосуточно. Разговор анонимный и ни к чему не обязывает.⟫</p>
        </div>
      </div>
      <div class="hide-s" style="position: absolute; right: clamp(24px, 6vw, 120px); top: -64px; z-index: 2">
        {spin_badge("⟪Анонімно • Цілодобово • Без осуду • ‖Анонимно • 24/7 • Без осуждения • ⟫", 184)}
      </div>
    </div>
    <div class="hero-stats" style="margin-top: clamp(56px, 5vw, 88px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 160px), 1fr)); gap: 32px 24px">{st}</div>
  </div>
</section>'''


# ---------------- MARQUEE ----------------
def marquee():
    items = ['⟪Виведення з запою‖Вывод из запоя⟫', '⟪Детоксикація‖Детоксикация⟫', '⟪Кодування‖Кодирование⟫',
             '⟪Стаціонар‖Стационар⟫', '⟪Реабілітація‖Реабилитация⟫', '⟪Ігроманія‖Игромания⟫', '⟪Допомога родині‖Помощь семье⟫']
    one = ''
    for i, t in enumerate(items):
        style = (f'color: {INK}' if i % 2 == 0 else f'color: transparent; -webkit-text-stroke: 1.5px {INK}')
        one += (f'<span style="display: inline-flex; align-items: center; gap: clamp(24px, 3vw, 56px); padding-right: clamp(24px, 3vw, 56px)">'
                f'<span style="{style}">{t}</span><span style="color: {GREEN}; display: inline-flex">{icon("spark", 44, 1.6)}</span></span>')
    return f'''<div class="mq-wrap" aria-hidden="true" style="overflow: hidden; border-top: 1px solid {LINE}; border-bottom: 1px solid {LINE}; padding: clamp(22px, 2.4vw, 40px) 0">
  <div class="mq" style="display: flex; width: max-content; {FD}; font-size: clamp(38px, 5vw, 96px); font-weight: 500; letter-spacing: -.04em; line-height: 1.05; white-space: nowrap">
    <div style="display: flex">{one}</div><div style="display: flex">{one}</div>
  </div>
</div>'''


# ---------------- FORMATS ----------------
FORMATS = [
    ('01', '⟪Вдома‖На дому⟫', '⟪Виїзд 24/7‖Выезд 24/7⟫', 'HOMEVISIT', '⟪Нарколог консультує родину вдома‖Нарколог консультирует семью на дому⟫',
     '⟪Коли людина не може або не хоче їхати. Нарколог приїде, огляне й допоможе на місці.‖Когда человек не может или не хочет ехать. Нарколог приедет, осмотрит и поможет на месте.⟫',
     ['⟪Виклик нарколога додому‖Вызов нарколога на дом⟫', '⟪Виведення з запою вдома‖Вывод из запоя на дому⟫',
      '⟪Крапельниця від алкоголю вдома‖Капельница от алкоголя на дому⟫', '⟪Кодування вдома‖Кодирование на дому⟫']),
    ('02', '⟪Амбулаторно‖Амбулаторно⟫', '⟪За записом‖По записи⟫', 'OFFICE', '⟪Кабінет лікаря в центрі‖Кабинет врача в центре⟫',
     '⟪Процедури та сесії в центрі — без відриву від роботи і родини. Для легкого і середнього стану.‖Процедуры и сессии в центре — без отрыва от работы и семьи. Для лёгкого и среднего состояния.⟫',
     ['⟪Консультація нарколога‖Консультация нарколога⟫', '⟪Кодування від алкоголізму‖Кодирование от алкоголизма⟫',
      '⟪Крапельниця в центрі‖Капельница в центре⟫', '⟪Лікування ігроманії‖Лечение игромании⟫']),
    ('03', '⟪Стаціонар‖Стационар⟫', '⟪Нагляд 24/7‖Наблюдение 24/7⟫', 'ROOM', '⟪Кімната для пацієнтів у стаціонарі‖Комната для пациентов в стационаре⟫',
     '⟪Окремий будинок із садом і цілодобовим медичним наглядом. При тривалому вживанні та важкому стані.‖Отдельный дом с садом и круглосуточным медицинским наблюдением. При длительном употреблении и тяжёлом состоянии.⟫',
     ['⟪Наркологічний стаціонар‖Наркологический стационар⟫', '⟪Виведення з запою в стаціонарі‖Вывод из запоя в стационаре⟫',
      '⟪Детоксикація в стаціонарі‖Детоксикация в стационаре⟫', '⟪Реабілітаційна програма‖Реабилитационная программа⟫']),
]


def formats():
    cols = ''
    for n, title, tag, im, alt, desc, links in FORMATS:
        href = {'01': '#p-service', '03': '#p-hub'}.get(n, '#')
        cover = (f'<a href="{href}" aria-hidden="true" tabindex="-1" style="position: absolute; inset: 0"></a>' if href != '#' else '')
        ttl = (f'<a href="{href}" class="ul" style="color: inherit">{title}</a>' if href != '#' else title)
        ls = ''.join(
            f'<li><a href="#" class="fl" style="display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 13px 0; border-top: 1px solid rgba(243,239,230,.2); color: {IVORY}; font-size: 16px; font-weight: 500">{t}{icon("arrow", 18)}</a></li>'
            for t in links)
        cols += f'''<article class="fmt sr" style="position: relative; flex: 1 1 0; min-width: min(100%, 340px); min-height: 780px; border-radius: 32px; overflow: hidden; color: {IVORY}; display: flex; flex-direction: column; justify-content: space-between; padding: 30px">
      <img class="fmt-bg" src="{src(im)}" alt="{alt}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover">
      <span style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,24,16,.35) 0%, rgba(11,24,16,.15) 30%, rgba(11,24,16,.9) 66%)"></span>
      {cover}
      <div style="position: relative; pointer-events: none; display: flex; align-items: center; justify-content: space-between; gap: 12px">
        <span style="{FD}; font-size: 18px; font-weight: 500; letter-spacing: .02em">{n}</span>
        <span style="display: inline-flex; align-items: center; gap: 8px; padding: 9px 14px; border-radius: 999px; background: rgba(243,239,230,.16); backdrop-filter: blur(10px); font-size: 13.5px; font-weight: 600"><span style="width: 7px; height: 7px; border-radius: 50%; background: {LIME}"></span>{tag}</span>
      </div>
      <div style="position: relative; display: flex; flex-direction: column; gap: 18px">
        <h3 style="{FD}; font-size: clamp(40px, 3.4vw, 60px); font-weight: 500; letter-spacing: -.04em; line-height: 1">{ttl}</h3>
        <p style="font-size: 16.5px; line-height: 1.55; color: rgba(243,239,230,.82); max-width: 440px">{desc}</p>
        <ul style="display: flex; flex-direction: column">{ls}</ul>
        <a href="{href}" class="btn btn-l" style="align-self: flex-start; display: inline-flex; align-items: center; gap: 12px; height: 52px; padding: 0 8px 0 22px; border-radius: 999px; background: {IVORY}; color: {FOREST}; font-weight: 600; font-size: 15px">⟪Детальніше‖Подробнее⟫<span class="ic" style="width: 38px; height: 38px; border-radius: 50%; background: {GREEN}; color: #fff; display: grid; place-items: center">{icon("arrow", 16, 1.8)}</span></a>
      </div>
    </article>'''
    return f'''<section id="formats" aria-labelledby="formats-title" style="background: {FOREST}; color: {IVORY}; {SEC}; border-radius: clamp(28px, 3vw, 48px)">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 28px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 28px">
        {eyebrow("⟪Три формати лікування‖Три формата лечения⟫", True)}
        <h2 id="formats-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {IVORY}; text-wrap: balance">⟪Допомога там, де вона потрібна‖Помощь там, где она нужна⟫ {em("⟪саме зараз‖именно сейчас⟫", True)}</h2>
      </div>
      <p class="sr" style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: rgba(243,239,230,.74); max-width: 560px">⟪Формат обираємо разом із лікарем після огляду. Перейти з одного в інший можна будь-коли — план лікування зберігається.‖Формат выбираем вместе с врачом после осмотра. Перейти из одного в другой можно в любой момент — план лечения сохраняется.⟫</p>
    </div>
    <div class="fmts" style="margin-top: clamp(48px, 5vw, 88px); display: flex; flex-wrap: wrap; gap: 16px">{cols}</div>
    {cta_strip("⟪Не знаєте, який формат обрати?‖Не знаете, какой формат выбрать?⟫", "⟪Лікар безкоштовно порадить по телефону — анонімно і без зобов’язань.‖Врач бесплатно посоветует по телефону — анонимно и без обязательств.⟫", True)}
  </div>
</section>'''


# ---------------- ADDICTIONS (hover rows) ----------------
ROWS = [
    ('01', '⟪Алкоголізм‖Алкоголизм⟫', '⟪Запої, абстиненція, втрата контролю‖Запои, абстиненция, потеря контроля⟫',
     '⟪Знімаємо інтоксикацію, стабілізуємо стан і працюємо з причинами вживання — медикаментозно та психотерапевтично.‖Снимаем интоксикацию, стабилизируем состояние и работаем с причинами употребления — медикаментозно и психотерапевтически.⟫',
     ['⟪Виведення з запою‖Вывод из запоя⟫', '⟪Крапельниця від алкоголю‖Капельница от алкоголя⟫', '⟪Кодування‖Кодирование⟫', '⟪Стаціонар‖Стационар⟫'],
     'glass', ''),
    ('02', '⟪Наркоманія‖Наркомания⟫', '⟪Опіоїди, стимулятори, канабіноїди, ліки‖Опиоиды, стимуляторы, каннабиноиды, лекарства⟫',
     '⟪Безпечна детоксикація під наглядом лікаря, робота з тягою та реабілітація, щоб не повернутися до вживання.‖Безопасная детоксикация под наблюдением врача, работа с тягой и реабилитация, чтобы не вернуться к употреблению.⟫',
     ['⟪Детоксикація‖Детоксикация⟫', '⟪Кодування від наркоманії‖Кодирование от наркомании⟫', '⟪Стаціонар‖Стационар⟫', '⟪Реабілітація‖Реабилитация⟫'],
     'capsule', ''),
    ('03', '⟪Ігроманія‖Игромания⟫', '⟪Ставки, онлайн-казино, ігрові автомати‖Ставки, онлайн-казино, игровые автоматы⟫',
     '⟪Психотерапія, групи підтримки та фінансові межі. Повертаємо контроль над грошима, часом і стосунками.‖Психотерапия, группы поддержки и финансовые границы. Возвращаем контроль над деньгами, временем и отношениями.⟫',
     ['⟪Консультація психолога‖Консультация психолога⟫', '⟪Психотерапія‖Психотерапия⟫', '⟪Групи підтримки‖Группы поддержки⟫', '⟪Реабілітація‖Реабилитация⟫'],
     'dice', ''),
    ('04', '⟪Співзалежність‖Созависимость⟫', '⟪Коли страждає вся родина‖Когда страдает вся семья⟫',
     '⟪Консультації для рідних: як говорити з близькою людиною, як мотивувати на лікування і берегти себе.‖Консультации для родных: как говорить с близким человеком, как мотивировать на лечение и беречь себя.⟫',
     ['⟪Консультація для родини‖Консультация для семьи⟫', '⟪Мотиваційна бесіда‖Мотивационная беседа⟫', '⟪Групи для рідних‖Группы для родных⟫'],
     'family', ''),
]


def addictions():
    rows = ''
    for n, t, sub, txt, links, im, alt in ROWS:
        ch = ''.join(f'<a href="#" class="row-chip" style="display: inline-flex; align-items: center; height: 38px; padding: 0 15px; border-radius: 999px; border: 1px solid rgba(19,24,15,.2); color: {INK}; font-size: 14px; font-weight: 500; white-space: nowrap">{c}</a>' for c in links)
        rows += f'''<article class="row sr" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 24px 48px; align-items: center; padding: clamp(28px, 2.6vw, 44px); border-radius: 32px; background: {PAPER}; color: {INK}">
      <div class="row-head" style="display: flex; align-items: baseline; gap: 22px">
        <span class="row-num" style="{FD}; font-size: 18px; font-weight: 500; color: {GREEN}">{n}</span>
        <div style="display: flex; flex-direction: column; gap: 8px">
          <h3 style="{FD}; font-size: clamp(36px, 3.4vw, 64px); font-weight: 500; letter-spacing: -.04em; line-height: 1">{t}</h3>
          <p class="row-mut" style="font-size: 15.5px; color: {MUTED}">{sub}</p>
        </div>
      </div>
      <div style="display: flex; flex-direction: column; gap: 18px">
        <p class="row-mut" style="font-size: 17px; line-height: 1.6; color: {MUTED}">{txt}</p>
        <div style="display: flex; flex-wrap: wrap; gap: 8px">{ch}</div>
      </div>
      <div class="hide-s" style="display: flex; align-items: center; justify-content: flex-end; gap: 28px">
        <span class="row-ic" style="width: 150px; height: 150px; flex: none; border-radius: 44px; background: {SAGE}; color: {INK}; display: grid; place-items: center">{dicon(im, 92, LIME, 1.8)}</span>
        <a href="#" aria-label="{t}" class="row-go" style="width: 72px; height: 72px; flex: none; border-radius: 50%; display: grid; place-items: center; background: {FOREST}; color: {IVORY}">{icon("arrow", 26, 1.6)}</a>
      </div>
    </article>'''
    return f'''<section id="help" aria-labelledby="help-title" style="{SEC}">
  <div style="{WRAP}">
    <div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 28px 60px">
      <div style="display: flex; flex-direction: column; gap: 28px; max-width: 1100px">
        {eyebrow("⟪З чим ми допомагаємо‖С чем мы помогаем⟫")}
        <h2 id="help-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Лікуємо залежність,‖Лечим зависимость,⟫ {em("⟪а не лише її наслідки‖а не только её последствия⟫")}</h2>
      </div>
      <div class="more-top"><a href="#" class="lnk lnk-all" style="display: inline-flex; align-items: center; gap: 10px; font-weight: 600; font-size: 17px; color: {INK}">⟪Усі послуги та ціни‖Все услуги и цены⟫<span class="ar" style="color: {GREEN}">{icon("arrowR", 20)}</span></a></div>
    </div>
    <div style="margin-top: clamp(48px, 5vw, 80px); display: flex; flex-direction: column; gap: 12px">{rows}</div>
    {cta_strip("⟪Не впевнені, чи це вже залежність?‖Не уверены, это уже зависимость?⟫", "⟪Розкажіть про ситуацію — нарколог безкоштовно оцінить її та підкаже наступний крок.‖Расскажите о ситуации — нарколог бесплатно оценит её и подскажет следующий шаг.⟫", False, ic="head")}
  </div>
</section>'''


def manifesto():
    return f'''<section aria-label="⟪Наш підхід‖Наш подход⟫" style="padding-bottom: clamp(96px, 9vw, 170px)">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 32px 64px; align-items: start">
      <div style="display: flex; flex-direction: column; gap: 20px">
        {eyebrow("⟪Наш підхід‖Наш подход⟫")}
        <div style="display: flex">{''.join(f'<img src="{src(k)}" alt="" style="width: 58px; height: 58px; border-radius: 50%; object-fit: cover; object-position: top; border: 3px solid {IVORY}; margin-left: {"0" if i == 0 else "-14px"}">' for i, k in enumerate(("DOC1", "DOC2", "DOC3", "DOC4")))}</div>
      </div>
      <div class="span2" style="display: flex; flex-direction: column; gap: 36px">
        <p class="txt-fill" style="{FD}; font-size: clamp(30px, 3.3vw, 62px); font-weight: 400; line-height: 1.14; letter-spacing: -.03em; color: {INK}">⟪Залежність — це хвороба, а не вада характеру. Ми не соромимо і не читаємо моралей. Ми лікуємо — спокійно, професійно й анонімно — і залишаємося поруч, доки ви знову не відчуєте опору під ногами.‖Зависимость — это болезнь, а не порок характера. Мы не стыдим и не читаем моралей. Мы лечим — спокойно, профессионально и анонимно — и остаёмся рядом, пока вы снова не почувствуете опору под ногами.⟫</p>
        <p style="font-size: 16px; color: {MUTED}">— ⟪команда RECOVERY‖команда RECOVERY⟫</p>
      </div>
    </div>
  </div>
</section>'''


def mobile_nav():
    groups = ''
    for k in ('home', 'stat', 'amb', 'rehab', 'about'):
        m = MEGA[k]
        links = ''.join(
            f'<a href="#" class="mn-link" style="display: flex; align-items: center; gap: 14px; padding: 10px 4px; color: {INK}; font-size: 16px; font-weight: 500">'
            f'<span style="width: 42px; height: 42px; flex: none; border-radius: 14px; background: {SAGE}; display: grid; place-items: center">{dicon(ic, 28)}</span>{t}</a>'
            for (t, _), ic in zip(m['links'], m['icons']))
        groups += (f'<details class="mn-g" style="border-top: 1px solid {LINE}"><summary style="display: flex; align-items: center; justify-content: space-between; padding: 18px 0; {FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em; color: {INK}">{m["nav"]}'
                   f'<span class="pl" aria-hidden="true" style="width: 40px; height: 40px; flex: none; border-radius: 50%; background: {PAPER}; display: grid; place-items: center">{icon("plus", 18, 1.8)}</span></summary>'
                   f'<div style="display: flex; flex-direction: column; padding-bottom: 14px">{links}</div></details>')
    blog = ''.join(f'<a href="#blog-cat" class="mn-link" style="padding: 9px 4px; color: {INK}; font-size: 16px; font-weight: 500">{t}</a>' for t in BLOG_LINKS)
    groups += (f'<details class="mn-g" style="border-top: 1px solid {LINE}"><summary style="display: flex; align-items: center; justify-content: space-between; padding: 18px 0; {FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em; color: {INK}">⟪Блог‖Блог⟫'
               f'<span class="pl" aria-hidden="true" style="width: 40px; height: 40px; flex: none; border-radius: 50%; background: {PAPER}; display: grid; place-items: center">{icon("plus", 18, 1.8)}</span></summary>'
               f'<div style="display: flex; flex-direction: column; padding-bottom: 14px">{blog}</div></details>')
    for t, h in (('⟪Ціни‖Цены⟫', '#prices'), ('⟪Контакти‖Контакты⟫', '#contacts')):
        groups += f'<a href="{h}" class="mn-link" style="display: block; padding: 18px 0; border-top: 1px solid {LINE}; {FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em; color: {INK}">{t}</a>'
    return f'''<div id="mnav" class="mnav" data-lenis-prevent role="dialog" aria-modal="true" aria-label="⟪Меню‖Меню⟫" style="position: fixed; inset: 0; z-index: 120; background: {IVORY}; overflow-y: auto; overscroll-behavior: contain">
  <div style="min-height: 100%; display: flex; flex-direction: column; padding: 0 20px 32px">
    <div style="position: sticky; top: 0; z-index: 2; display: flex; align-items: center; justify-content: space-between; height: 72px; background: {IVORY}">
      {img("LOGO", "RECOVERY", "height: 38px; width: auto")}
      <button type="button" data-menu-close aria-label="⟪Закрити меню‖Закрыть меню⟫" style="width: 46px; height: 46px; border-radius: 50%; border: 0; background: {INK}; color: {IVORY}; display: grid; place-items: center">{icon("plus", 22, 1.8, "; transform: rotate(45deg)")}</button>
    </div>
    <nav aria-label="⟪Мобільне меню‖Мобильное меню⟫" style="border-bottom: 1px solid {LINE}">{groups}</nav>
    <div style="margin-top: 28px; display: flex; flex-direction: column; gap: 18px">
      <a href="{PHONE1_TEL}" class="hd" style="{FD}; font-size: 32px; font-weight: 500; letter-spacing: -.03em; color: {INK}">{PHONE1}</a>
      <p style="margin-top: -12px; font-size: 14px; color: {MUTED}">⟪Цілодобово, анонімно‖Круглосуточно, анонимно⟫</p>
      {btn("⟪Безкоштовна консультація‖Бесплатная консультация⟫", "#consult", "g")}
      <div style="display: flex; align-items: center; justify-content: space-between; gap: 16px">{messengers(False, 44)}@@LANGSW_LIGHT@@</div>
    </div>
  </div>
</div>'''
