# -*- coding: utf-8 -*-
# Static HTML export of the RECOVERY design (homepage UA/RU + inner page templates) for the git repo.
import os, re, sys, shutil, json, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import build
import pages
import sitelayer

OUT = sys.argv[1]
D = '/tmp/claude-tool-results/a0ba1b2e-6964-5864-9a2c-2e9351c3664a/'
FILES = {
    'HOUSE_DAY': 'mcp-claude-artifacts-blob-1797271877164-76irs6-b9a1f33d.jpg',
    'HOUSE_EVE': 'mcp-claude-artifacts-blob-1797271878173-iyzxnm-d19b22e0.jpg',
    'LOGO': 'mcp-claude-artifacts-blob-1797271879285-sl5lmm-dca12ccd.png',
    'WALK': 'mcp-claude-artifacts-blob-1797271880114-tjcqou-ec98ef42.jpg',
    'GLASS': 'mcp-claude-artifacts-blob-1797271896000-zevxjv-39cd2891.jpg',
    'DRIP': 'mcp-claude-artifacts-blob-1797271902999-xcxn8j-de937115.jpg',
    'WRITE': 'mcp-claude-artifacts-blob-1797271904142-6bcu34-970171e9.jpg',
    'DROP': 'mcp-claude-artifacts-blob-1797271905350-8ttnal-e7847d8e.jpg',
    'SEED': 'mcp-claude-artifacts-blob-1797271906541-852d08-6c515442.jpg',
    'PHONE': 'mcp-claude-artifacts-blob-1797271907770-rixqqg-9176deb3.jpg',
    'FOREST': 'mcp-claude-artifacts-blob-1797271908825-8suq9w-af796bee.jpg',
    'HANDS': 'mcp-claude-artifacts-blob-1797271909661-pn84qa-ea4c46fb.jpg',
    'HOMEVISIT': 'mcp-claude-artifacts-blob-1797272133952-pq21v7-fc8bc319.jpg',
    'ROOM': 'mcp-claude-artifacts-blob-1797272135329-0ctqsm-4805221c.jpg',
    'OFFICE': 'mcp-claude-artifacts-blob-1797272136447-5tr2ye-ca2abe7d.jpg',
    'GROUP': 'mcp-claude-artifacts-blob-1797272137645-e3opno-739e3f0c.jpg',
    'DOC1': 'mcp-claude-artifacts-blob-1797272138509-48b6pu-ff2a651f.jpg',
    'DOC2': 'mcp-claude-artifacts-blob-1797496935776-mk7hu8-248e5487.jpg',
    'DOC3': 'mcp-claude-artifacts-blob-1797496936778-359qq8-7a1de4dc.jpg',
    'DOC4': 'mcp-claude-artifacts-blob-1797496937995-j953tz-ff8981fc.jpg',
    'DETOX': 'mcp-claude-artifacts-blob-1797496939048-pq6wgj-ae24ccad.jpg',
    'DINING': 'mcp-claude-artifacts-blob-1797496939944-wqgowk-30d0aa18.jpg',
    'TERRACE': 'mcp-claude-artifacts-blob-1797496940706-dqgwpq-33b6f6ce.jpg',
    'DIP1': 'mcp-claude-artifacts-blob-1797496942806-mrjbph-4b9531c8.jpg',
    'DIP2': 'mcp-claude-artifacts-blob-1797496943691-h9oexa-8fda0eb1.jpg',
    'DIP3': 'mcp-claude-artifacts-blob-1797496944582-2ibgzm-86da71a2.jpg',
    'DIP4': 'mcp-claude-artifacts-blob-1797496945616-lc23wb-10450e02.jpg',
    'LOGO_DARK': 'mcp-claude-artifacts-blob-1797496946475-v79j19-6408605a.png',
}
NAMES = {
    'HOUSE_DAY': 'house-day', 'HOUSE_EVE': 'house-evening', 'LOGO': 'logo', 'LOGO_DARK': 'logo-light', 'WALK': 'garden-walk',
    'GLASS': 'mood-glass', 'DRIP': 'mood-drip', 'WRITE': 'mood-doctor-notes', 'DROP': 'mood-water-drop', 'SEED': 'mood-sprout',
    'PHONE': 'mood-phone-tea', 'FOREST': 'mood-forest-path', 'HANDS': 'mood-hands', 'HOMEVISIT': 'home-visit', 'ROOM': 'room',
    'OFFICE': 'psychologist-office', 'GROUP': 'group-therapy', 'DETOX': 'detox-room', 'DINING': 'dining-room', 'TERRACE': 'terrace',
    'DOC1': 'doctor-ihnatchenko', 'DOC2': 'doctor-maheria', 'DOC3': 'doctor-kaniuka', 'DOC4': 'doctor-maznychenko',
    'DIP1': 'cert-ihnatchenko', 'DIP2': 'diploma-maheria-1', 'DIP3': 'diploma-maheria-2', 'DIP4': 'diploma-maznychenko',
}
# real photos (Додатки.zip, old site, house without window bars) replace the design pictures
FILES.update({'HOUSE_DAY': '/home/claude/rc/real/house-day.jpg', 'HOUSE_EVE': '/home/claude/rc/real/house-evening.jpg', 'ROOM': '/home/claude/rc/real/room.jpg', 'DETOX': '/home/claude/rc/real/procedure-room.jpg', 'DINING': '/home/claude/rc/real/dining-room.jpg', 'GROUP': '/home/claude/rc/real/group-room.jpg', 'OFFICE': '/home/claude/rc/real/doctor-office.jpg', 'TERRACE': '/home/claude/rc/real/lounge.jpg', 'DOC2': '/home/claude/rc/real/doctor-maheria-real.jpg', 'DOC5': '/home/claude/rc/real/doctor-prysiazhniuk.jpg', 'DOC6': '/home/claude/rc/real/doctor-venovtseva.jpg', 'ROOM2': '/home/claude/rc/real/room-2.jpg', 'ROOM3': '/home/claude/rc/real/room-3.jpg', 'HALL': '/home/claude/rc/real/hall.jpg', 'BATH': '/home/claude/rc/real/bathroom.jpg', 'PROC2': '/home/claude/rc/real/procedure-room-2.jpg', 'DINING2': '/home/claude/rc/real/dining-room-2.jpg', 'LIC1': '/home/claude/rc/real/licence-1.jpg', 'LIC2': '/home/claude/rc/real/licence-2.jpg', 'DIPM1': '/home/claude/rc/real/dip-maheria-1.jpg', 'DIPP1': '/home/claude/rc/real/dip-prysiazhniuk-1.jpg', 'DIPP2': '/home/claude/rc/real/dip-prysiazhniuk-2.jpg', 'DIPP3': '/home/claude/rc/real/dip-prysiazhniuk-3.jpg', 'DIPP4': '/home/claude/rc/real/dip-prysiazhniuk-4.jpg', 'DIPP5': '/home/claude/rc/real/dip-prysiazhniuk-5.jpg', 'DIPP6': '/home/claude/rc/real/dip-prysiazhniuk-6.jpg', 'DIPV1': '/home/claude/rc/real/dip-venovtseva-1.jpg', 'DIPV2': '/home/claude/rc/real/dip-venovtseva-2.jpg', 'DIPV3': '/home/claude/rc/real/dip-venovtseva-3.jpg', 'DIPV4': '/home/claude/rc/real/dip-venovtseva-4.jpg', 'DIPV5': '/home/claude/rc/real/dip-venovtseva-5.jpg', 'DIPV6': '/home/claude/rc/real/dip-venovtseva-6.jpg', 'DIPV7': '/home/claude/rc/real/dip-venovtseva-7.jpg', 'DIPV8': '/home/claude/rc/real/dip-venovtseva-8.jpg', 'DIPV9': '/home/claude/rc/real/dip-venovtseva-9.jpg', 'DIPV10': '/home/claude/rc/real/dip-venovtseva-10.jpg', 'DIPV11': '/home/claude/rc/real/dip-venovtseva-11.jpg', 'DIPV12': '/home/claude/rc/real/dip-venovtseva-12.jpg'})
NAMES.update({'DETOX': 'procedure-room', 'GROUP': 'group-room', 'OFFICE': 'doctor-office', 'TERRACE': 'lounge', 'DOC5': 'doctor-prysiazhniuk', 'DOC6': 'doctor-venovtseva', 'ROOM2': 'room-2', 'ROOM3': 'room-3', 'HALL': 'hall', 'BATH': 'bathroom', 'PROC2': 'procedure-room-2', 'DINING2': 'dining-room-2', 'LIC1': 'license-moz-1285-p1', 'LIC2': 'license-moz-1285-p2', 'DIPM1': 'diploma-maheria-3', 'DIPP1': 'cert-prysiazhniuk-1', 'DIPP2': 'cert-prysiazhniuk-2', 'DIPP3': 'cert-prysiazhniuk-3', 'DIPP4': 'cert-prysiazhniuk-4', 'DIPP5': 'cert-prysiazhniuk-5', 'DIPP6': 'cert-prysiazhniuk-6', 'DIPV1': 'diploma-venovtseva-1', 'DIPV2': 'diploma-venovtseva-2', 'DIPV3': 'diploma-venovtseva-3', 'DIPV4': 'diploma-venovtseva-4', 'DIPV5': 'diploma-venovtseva-5', 'DIPV6': 'diploma-venovtseva-6', 'DIPV7': 'diploma-venovtseva-7', 'DIPV8': 'diploma-venovtseva-8', 'DIPV9': 'diploma-venovtseva-9', 'DIPV10': 'diploma-venovtseva-10', 'DIPV11': 'diploma-venovtseva-11', 'DIPV12': 'diploma-venovtseva-12'})
ID2KEY = {v: k for k, v in IMG.items()}
MAP_SRC = MAP_EMBED

PAGES_UA = {
    'service': 'pages/vyvedennia-z-zapoiu-vdoma.html', 'hub': 'pages/statsionar.html', 'prices': 'pages/tsiny.html',
    'doctors': 'pages/likari.html', 'doctor': 'pages/likar-ihnatchenko.html', 'blog': 'pages/blog.html',
    'doc1': 'pages/likar-ihnatchenko.html', 'doc2': 'pages/likar-maheria.html', 'doc3': 'pages/likar-kaniuka.html',
    'doc4': 'pages/likar-maznychenko.html', 'doc5': 'pages/likar-prysiazhniuk.html', 'doc6': 'pages/likar-venovtseva.html',
    'article': 'pages/blog-stattia.html', 'contacts': 'pages/kontakty.html', 'about': 'pages/pro-tsentr.html',
    'reviews': 'index.html#reviews',
}
# anchor text (start of the link's visible text) -> page key
LINKS_UA = [
    ('Виведення з запою вдома', 'service'), ('Наркологічний стаціонар', 'hub'), ('Стаціонар', 'hub'), ('Усе про стаціонар', 'hub'),
    ('Ціни', 'prices'), ('Усі ціни', 'prices'), ('Ціни на стаціонар', 'prices'), ('Усі послуги та ціни', 'prices'),
    ('Блог', 'blog'), ('Усі статті', 'blog'), ('Контакти', 'contacts'), ('Про центр', 'about'), ('Про RECOVERY', 'about'),
    ('Лікарі', 'doctors'), ('Усі спеціалісти', 'doctors'), ('Усі лікарі', 'doctors'),
    ('Профіль лікаря', 'doctor'), ('Детальніше про спеціаліста', 'doctor'), ('Профіль', 'doctor'),
    ('Ігнатченко Антон', 'doc1'), ('Канюка Ольга', 'doc3'), ('Магеря Богдан', 'doc2'), ('Мазниченко Тетяна', 'doc4'),
    ('Присяжнюк Юлія', 'doc5'), ('Веньовцева Наталія', 'doc6'),
    ('Відгуки', 'reviews'), ('Читати статтю', 'article'),
    ('Як зрозуміти, що близькій людині потрібен нарколог', 'article'),
    ('Умови проживання', 'about'), ('Уся фотогалерея', 'about'), ('Фотогалерея', 'about'),
]

META = {
    'home_uk': ('Наркологічна клініка у Києві — лікування алкоголізму та наркоманії вдома і в стаціонарі | RECOVERY',
                'Наркологічна клініка RECOVERY у Києві: виклик нарколога додому 24/7, виведення з запою, детокс, кодування, стаціонар і реабілітація. Анонімно. ☎ 093 170 53 02'),
    'home_ru': ('Наркологическая клиника в Киеве — лечение алкоголизма и наркомании на дому и в стационаре | RECOVERY',
                'Наркологическая клиника RECOVERY в Киеве: вызов нарколога на дом 24/7, вывод из запоя, детокс, кодирование, стационар и реабилитация. Анонимно. ☎ 093 170 53 02'),
    'service': ('Виведення з запою вдома в Києві — виклик нарколога 24/7 | RECOVERY', 'Виведення з запою вдома в Києві: нарколог приїде цілодобово, огляне і поставить крапельницю. Анонімно. Ціни, етапи, лікарі. ☎ 093 170 53 02'),
    'hub': ('Наркологічний стаціонар у Києві — лікування під наглядом 24/7 | RECOVERY', 'Наркологічний стаціонар RECOVERY у Києві: окремий будинок із садом, нагляд лікаря 24/7, детокс, лікування алкоголізму та наркоманії. Анонімно.'),
    'prices': ('Ціни на лікування алкоголізму та наркоманії в Києві | RECOVERY', 'Ціни на виклик нарколога, виведення з запою, стаціонар, кодування та реабілітацію в центрі RECOVERY у Києві.'),
    'doctors': ('Лікарі та психологи наркологічного центру | RECOVERY', 'Нарколог, невролог і психологи центру RECOVERY у Києві: досвід, спеціалізація, запис на консультацію.'),
    'doc2': ('Магеря Богдан Олегович — завідувач відділення, педагог-психолог | RECOVERY', 'Магеря Б. О., завідувач відділення і провідний педагог-психолог центру RECOVERY: досвід, освіта, дипломи, запис на консультацію.'),
    'doc3': ('Канюка Ольга Павлівна — лікар-невролог, рефлексотерапевт | RECOVERY', 'Лікар-невролог першої категорії Канюка О. П.: відновлення нервової системи, рефлексо- та фізіотерапія в центрі RECOVERY.'),
    'doc4': ('Мазниченко Тетяна Віталіївна — практичний психолог | RECOVERY', 'Практичний психолог Мазниченко Т. В.: гештальт- та емоційно-фокусована терапія в центрі RECOVERY.'),
    'doc5': ('Присяжнюк Юлія Михайлівна — психолог, сімейний терапевт | RECOVERY', 'Психолог, гештальт- і арт-терапевт Присяжнюк Ю. М.: сімейна терапія, робота з наркотичною та ігровою залежністю, супровід родин. Дипломи і сертифікати.'),
    'doc6': ('Веньовцева Наталія Юріївна — лікар-психіатр, к. мед. н. | RECOVERY', 'Лікар-психіатр першої категорії, психотерапевт, кандидат медичних наук Веньовцева Н. Ю.: досвід, освіта, дипломи і сертифікати.'),
    'doctor': ('Ігнатченко Антон Володимирович — лікар-нарколог | RECOVERY', 'Лікар-нарколог Ігнатченко А. В.: досвід, освіта, сертифікати, запис на консультацію в центрі RECOVERY.'),
    'blog': ('Блог про лікування залежностей | RECOVERY', 'Статті лікарів і психологів RECOVERY про алкогольну, наркотичну та ігрову залежність і допомогу рідним.'),
    'article': ('Як зрозуміти, що близькій людині потрібен нарколог | RECOVERY', 'Ознаки залежності, як почати розмову без скандалу і що робити, якщо людина відмовляється від допомоги.'),
    'contacts': ('Контакти наркологічного центру RECOVERY у Києві', 'Адреса, телефони, графік роботи і карта наркологічного центру RECOVERY у Києві. Цілодобово, анонімно.'),
    'about': ('Про центр RECOVERY — умови проживання, лікарі, ліцензія', 'Приватний наркологічний і реабілітаційний центр RECOVERY у Києві: принципи роботи, умови проживання, команда, ліцензія.'),
}


def esc(s):
    return s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def compact(html):
    def clamp_min(val, big, small, small_min):
        def f(m):
            n = int(m.group(1))
            if n >= 40 and big:
                return f'clamp(calc({n}px * var({big}, 1)),'
            if n >= small_min and small:
                return f'clamp(calc({n}px * var({small}, 1)),'
            return m.group(0)
        return re.sub(r'clamp\((\d+)px,', f, val)

    def plain(val, var, nmin):
        # px tokens that are not inside parentheses
        return re.sub(r'(?<![\w.(-])(\d+)px(?![^()]*\))',
                      lambda m: f'calc({m.group(1)}px * var({var}, 1))' if int(m.group(1)) >= nmin else m.group(0), val)

    def decl(m):
        prop, val = m.group(1), m.group(2)
        if prop in ('padding', 'padding-top', 'padding-bottom'):
            return f'{prop}: {plain(clamp_min(val, "--sk", "--ck", 20), "--ck", 24)}'
        if prop in ('gap', 'row-gap', 'column-gap'):
            return f'{prop}: {plain(clamp_min(val, "--gk", "--gk", 20), "--gk", 20)}'
        if prop == 'margin-top':
            return f'{prop}: {clamp_min(val, "--sk", None, 999)}'
        return m.group(0)
    return re.sub(r'(?<![\w-])(padding|padding-top|padding-bottom|gap|row-gap|column-gap|margin-top): ([^;"]+)', decl, html)


def wire(html, prefix, lang):
    # images
    html = re.sub(r'/_blob/([a-f0-9]{32})', lambda m: f'{prefix}assets/img/{NAMES[ID2KEY[m.group(1)]]}' + ('.png' if 'LOGO' in ID2KEY[m.group(1)] else '.jpg'), html)
    # DC holes -> plain attributes for main.js
    html = html.replace('class="{{rootCls}}"', 'class="page"')
    for k in ('rev', 'gal'):
        html = html.replace(f'ref="{{{{{k}Ref}}}}"', f'data-track="{k}"')
        html = html.replace(f'onClick="{{{{{k}Prev}}}}"', f'data-scroll="{k}" data-dir="-1"')
        html = html.replace(f'onClick="{{{{{k}Next}}}}"', f'data-scroll="{k}" data-dir="1"')
    assert '{{' not in html, re.findall(r'.{40}\{\{.{40}', html)[:3]
    # live Google map instead of the design placeholder
    def mapf(m):
        style = m.group(1)
        size = re.search(r'(aspect-ratio: [^;]+|height: [^;]+);', style).group(1)
        rad = re.search(r'border-radius: ([^;]+);', style).group(1)
        return (f'<iframe class="map-frame" src="{MAP_SRC}" title="{"Карта: вул. Григорія Гуляницького, 29б, Київ" if lang == "uk" else "Карта: ул. Григория Гуляницкого, 29б, Киев"}" '
                f'style="{size}; border-radius: {rad}" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe>')
    html, nmap = re.subn(r'<div data-picture-slot style="(width: 100%; [^"]*)">Карта Google Maps[^<]*</div>', mapf, html)
    html = html.replace('class="txt-fill"', 'class="fill-text"')
    # phones: section spacing (--sk), card paddings (--ck) and gaps (--gk) scale down — values in style.css
    html = compact(html)
    # language switch + logo
    html = html.replace('href="V6ru.dc.html"', f'href="{prefix}ru/index.html"').replace('href="V6.dc.html"', f'href="{prefix}index.html"')
    html = html.replace('href="#top" aria-label="RECOVERY', f'href="{prefix}{"ru/" if lang == "ru" else ""}index.html" aria-label="RECOVERY')
    # explicit links to inner pages set in the generator: href="#p-<page key>"
    html = re.sub(r'href="#p-(\w+)"', lambda m: f'href="{prefix}{PAGES_UA[m.group(1)]}"' if lang == 'uk' and m.group(1) in PAGES_UA else 'href="#"', html)
    if lang == 'uk':
        art, home = f'{prefix}{PAGES_UA["article"]}', f'{prefix}index.html'
        html = re.sub(r'(<h[23][^>]*>\s*<a href=")#(")', lambda m: m.group(1) + art + m.group(2), html)   # article titles
        html = html.replace('<a href="#" class="zm"', f'<a href="{art}" class="zm"')                      # article images
        html = html.replace('href="#blog-cat"', f'href="{prefix}{PAGES_UA["blog"]}"')
        html = html.replace('<a href="#blog" aria-haspopup', f'<a href="{prefix}{PAGES_UA["blog"]}" aria-haspopup')
        for cls in ('nl', 'mn-link'):
            html = html.replace(f'<a href="#contacts" class="{cls}"', f'<a href="{prefix}{PAGES_UA["contacts"]}" class="{cls}"')
            html = html.replace(f'<a href="#prices" class="{cls}"', f'<a href="{prefix}{PAGES_UA["prices"]}" class="{cls}"')
    else:
        html = html.replace('href="#blog-cat"', 'href="#blog"')
    if lang == 'uk':
        def rep(m):
            attrs, inner = m.group(1), m.group(2)
            text = re.sub(r'<[^>]+>', '', inner).strip()
            for label, key in LINKS_UA:
                if text == label or (text.startswith(label) and len(label) > 12):
                    return f'<a href="{prefix}{PAGES_UA[key]}"{attrs}>{inner}</a>'
            return m.group(0)
        html = re.sub(r'<a href="#"([^>]*)>(.*?)</a>', rep, html, flags=re.S)
        html = re.sub(r'<a href="#prices"([^>]*)>Ціни</a>', lambda m: f'<a href="{prefix}{PAGES_UA["prices"]}"{m.group(1)}>Ціни</a>', html)
        # anchors to sections that this page does not have: form → contacts page, the rest → homepage section
        ids = set(re.findall(r'\sid="([^"]+)"', html))
        def anchor(m):
            a = m.group(1)
            if a in ids:
                return m.group(0)
            if a in ('contacts', 'consult'):
                return f'href="{prefix}{PAGES_UA["contacts"]}"'
            return f'href="{prefix}index.html#{a}"'
        html = re.sub(r'href="#([A-Za-z][\w-]*)"', anchor, html)
    return html


def page_doc(lang, key, body, prefix, canonical, alt=None):
    title, desc = META[key]
    hl = ''
    if alt:
        hl = (f'<link rel="alternate" hreflang="uk" href="https://recovery.clinic/">\n'
              f'<link rel="alternate" hreflang="ru" href="https://recovery.clinic/ru/">\n'
              f'<link rel="alternate" hreflang="x-default" href="https://recovery.clinic/">\n')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
{hl}<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:locale" content="{"uk_UA" if lang == "uk" else "ru_UA"}">
<meta name="theme-color" content="#102218">
<script>document.documentElement.classList.add('js')</script>
{FONTS}
<link rel="stylesheet" href="{prefix}assets/css/style.css">
</head>
<body>
{body}
<script src="{prefix}assets/js/vendor/lenis.min.js" defer></script>
<script src="{prefix}assets/js/main.js" defer></script>
</body>
</html>
'''


def main():
    if os.path.exists(OUT):
        for f in os.listdir(OUT):
            if f != '.git':
                p = os.path.join(OUT, f)
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for d in ('assets/css', 'assets/js', 'assets/img', 'pages', 'ru', 'design/canvas', 'design/generator'):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    # images
    for k, f in FILES.items():
        ext = '.png' if 'LOGO' in k else '.jpg'
        shutil.copy(f if f.startswith('/') else D + f, os.path.join(OUT, 'assets/img', NAMES[k] + ext))
    # css / js
    css = CSS.replace('body{margin:0;background:#0B1810}', 'body{margin:0;background:#F3EFE6}') + sitelayer.SITE_CSS
    open(os.path.join(OUT, 'assets/css/style.css'), 'w').write('/* RECOVERY — стилі макета. Основні стилі блоків — інлайн у розмітці. */\n' + css.strip() + '\n')
    open(os.path.join(OUT, 'assets/js/main.js'), 'w').write(sitelayer.MAIN_JS)
    os.makedirs(os.path.join(OUT, 'assets/js/vendor'), exist_ok=True)
    shutil.copy('/home/claude/rc/vendor/node_modules/lenis/dist/lenis.min.js', os.path.join(OUT, 'assets/js/vendor/lenis.min.js'))
    shutil.copy('/home/claude/rc/vendor/node_modules/lenis/LICENSE', os.path.join(OUT, 'assets/js/vendor/lenis.LICENSE.txt'))
    # homepage UA / RU (full page, not split)
    for lang, path, prefix, key, canon in (('uk', 'index.html', '', 'home_uk', 'https://recovery.clinic/'), ('ru', 'ru/index.html', '../', 'home_ru', 'https://recovery.clinic/ru/')):
        body = build.page(lang)
        open(os.path.join(OUT, path), 'w').write(page_doc(lang, key, wire(body, prefix, lang), prefix, canon, alt=True))
    # templates (UA)
    keys = {'T1service': 'service', 'T2hub': 'hub', 'T3prices': 'prices', 'T4doctors': 'doctors', 'T5doctor': 'doctor',
            'T6blog': 'blog', 'T7article': 'article', 'T8contacts': 'contacts', 'T9about': 'about'}
    for stem, title, fn in pages.TEMPLATES:
        key = keys[stem]
        body = build.wrap_part('uk', '\n'.join(fn()), True)
        slug = PAGES_UA[key].split('/')[-1].replace('.html', '')
        open(os.path.join(OUT, PAGES_UA[key]), 'w').write(page_doc('uk', key, wire(body, '../', 'uk'), '../', f'https://recovery.clinic/{slug}/'))
    for k in ('DOC2', 'DOC3', 'DOC4', 'DOC5', 'DOC6'):
        key = k.lower()
        body = build.wrap_part('uk', '\n'.join(pages.doctor_page(k)), True)
        slug = PAGES_UA[key].split('/')[-1].replace('.html', '')
        open(os.path.join(OUT, PAGES_UA[key]), 'w').write(page_doc('uk', key, wire(body, '../', 'uk'), '../', f'https://recovery.clinic/{slug}/'))
    # design sources
    src_dir = '/home/claude/rc/canvas/project'
    for f in os.listdir(src_dir):
        shutil.copy(os.path.join(src_dir, f), os.path.join(OUT, 'design/canvas', f))
    gdir = os.path.dirname(os.path.abspath(__file__))
    for f in os.listdir(gdir):
        if f.endswith('.py'):
            shutil.copy(os.path.join(gdir, f), os.path.join(OUT, 'design/generator', f))


if __name__ == '__main__':
    main()
    print('ok')
