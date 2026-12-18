# -*- coding: utf-8 -*-
# Shared constants, icons and helpers for the RECOVERY V6 homepage generator.
# Bilingual copy is written as ⟪укр‖рус⟫ and resolved per language in build.py.

IMG = {
    'DOC5': 'aea93a8d880317426a1e44c4905a6649',
    'DOC6': 'a752bfbf42a626c13c054a7af2e7926f',
    'ROOM2': '3617561ea8dda28c19cd7a68f9af075d',
    'ROOM3': '656d04825f767f15977968385b9b5c75',
    'HALL': 'edfb4f33e65ac55732142da5d6fd64e3',
    'BATH': '3770ed0373956cb80ffa51694362ae75',
    'PROC2': '792100cf261fd061db70d77b9ddefeff',
    'DINING2': 'd0c436b503b0ec855a8fadc658d57946',
    'LIC1': '1c1e318d646ed3acc78cafc8a49e5798',
    'LIC2': '65e7b1bf900eb159badaba6bf81d5f1e',
    'DIPM1': 'b7d13cd2e823d0a6b93e6fd2d8a0f929',
    'DIPP1': '771efd3f0f1b45c72c68aa86acfac79e',
    'DIPP2': 'b278c3bccd6a228fe26aa2e9836a23b8',
    'DIPP3': '528d75b070fe63924219ee1f609ae598',
    'DIPP4': 'a993ae6796cd29ec1cb3ba7e357497a8',
    'DIPP5': '88cd90b9a93e1976131e65043c8b5cd4',
    'DIPP6': '83e4a12ec52245cd29fd69a83fba4b75',
    'DIPV1': 'ccd7f3e564bbc4a13ae9cbe0ac7a6a51',
    'DIPV2': '6641ecda989960158183f09a33626532',
    'DIPV3': '4d9d199d74ce67a8d39e600ced88fc97',
    'DIPV4': '3859d0385d565dc4bd7b95ce2360af97',
    'DIPV5': 'edb187cffcc8a26d27f99d13e22a290f',
    'DIPV6': 'd764c74354633359ae11d47bf5f99c4d',
    'DIPV7': 'e6101a9fe76272c1cd0ee38e1bc0083c',
    'DIPV8': 'a7acd1c4802ec51a1f9b40d5e515f68c',
    'DIPV9': 'bf1fddde000d488dcf1ab06cc8b7ee28',
    'DIPV10': 'ca7970580616d9ab05842d4ca4309962',
    'DIPV11': '868f4aad2c8540deb78b9bdaaa494d97',
    'DIPV12': '8ef630489e7a70ae0b9a6bdcb0c3063b',
    'HOUSE_DAY': '3ce68c1362d256b9e7ac4ad4171124ce',
    'HOUSE_EVE': '0f3d546a18d1fcd29ed4321a98ef31e7',
    'WALK': 'b2b4ff91d2ac96072bc6351a02ce57a8',
    'ROOM': 'd11a9ef198544fb8ecdbf30869062fb2',
    'OFFICE': '395203bffab1b538bbca225cf99eb3e0',
    'HOMEVISIT': '39c49514b0b8a671e51eee62528b68df',
    'TERRACE': 'ab6b096df4e47aed01177b23ef04b54b',
    'DETOX': 'e4004e8108a722bc81c21608572ca489',
    'GROUP': '4bb1693781424ea43dc7f6a285640baa',
    'DINING': '99bfb9c7801180208460dd1e37b3425e',
    'DOC1': '1ad8169619abae79d1a5c6c199f7781f',
    'DOC2': 'df91544cde9ba23ac534740635ebaa1a',
    'DOC3': '3f97dc90cdede426fce3c9f2bdb8ce12',
    'DOC4': '8e65892e6333516c285fa9400c37d6a9',
    'DIP1': '538a1602001edb9a926a28a16c169fb1',
    'DIP2': '84e00e412ff048d2467c88bfb377c989',
    'DIP3': '66c1c062a3b387de3a6e179411912649',
    'DIP4': '223a2ff2b9c0aec0fe9b9e9aac57aab3',
    'GLASS': 'a6bd057907be2132e943b66cd764f9b5',
    'DRIP': 'cf31f4edb73e6aa94f90603a3fffb421',
    'WRITE': '88e713922878bde2ecfd76d9c86b0206',
    'DROP': '324dad4975f0972df345decd8bb5ee82',
    'SEED': 'f565f32d42588f0d0b748a1aa0d18609',
    'PHONE': 'b919922fdded55a2a39f531c70491833',
    'FOREST': '97ef0a1fa418409a1104dfb21da412a2',
    'HANDS': 'dd97342af518423ba5efa50ed6479884',
    'LOGO': '56f658a6160053a7b9178924ffa0afaf',
    'LOGO_DARK': 'abfd34c8da88a5f848c187cdd4df168d',
}


def src(key):
    return '/_blob/' + IMG[key]


# ---------- palette ----------
IVORY = '#F3EFE6'
PAPER = '#FBF9F4'
SAGE = '#E6EBDA'
FOREST = '#102218'
FOREST2 = '#1B3324'
NIGHT = '#0B1810'
GREEN = '#4E7A25'
GREEN_D = '#3C611B'
LIME = '#C5E07A'
INK = '#13180F'
MUTED = '#5A6052'
LINE = 'rgba(19,24,15,.12)'
LINE_D = 'rgba(243,239,230,.16)'

FD = "font-family: 'Geologica', 'Onest', system-ui, sans-serif"
FB = "font-family: 'Onest', system-ui, -apple-system, 'Segoe UI', sans-serif"
FS = "font-family: 'Cormorant', Georgia, 'Times New Roman', serif; font-style: italic; font-weight: 500"

WRAP = 'width: 100%; max-width: 1800px; margin: 0 auto; padding-left: clamp(20px, 4vw, 64px); padding-right: clamp(20px, 4vw, 64px)'
SEC = 'padding-top: clamp(80px, 7vw, 136px); padding-bottom: clamp(80px, 7vw, 136px)'

PHONE1 = '093 170 53 02'
PHONE1_TEL = 'tel:+380931705302'
PHONE2 = '+38 (093) 170 53 02'
PHONE2_TEL = 'tel:+380931705302'
EMAIL = 'info@recovery.clinic'
# messengers (Viber / WhatsApp / Telegram) on +380 67 191 53 73
MSG_LINKS = {'tg': 'https://t.me/+380671915373', 'viber': 'viber://chat?number=%2B380671915373', 'wa': 'https://wa.me/380671915373'}
# the centre's house on the map (Google Maps pin moved onto the building)
GEO = '50.388678,30.459161'
ROUTE_URL = 'https://www.google.com/maps/dir/?api=1&amp;destination=' + GEO
MAP_EMBED = 'https://maps.google.com/maps?q=' + GEO + '&amp;hl=uk&amp;z=17&amp;output=embed'
ADDR = '⟪м. Київ, вул. Григорія Гуляницького, 29б‖г. Киев, ул. Григория Гуляницкого, 29б⟫'

# ---------- icons (24px grid, stroke) ----------
ICONS = {
    'arrow': '<path d="M7 17L17 7M9 7h8v8"/>',
    'arrowR': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'arrowL': '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    'phone': '<path d="M6.6 3.5l2.6.4 1.3 3.9-1.9 1.4a11 11 0 0 0 6.2 6.2l1.4-1.9 3.9 1.3.4 2.6a2 2 0 0 1-2 2.1A16.6 16.6 0 0 1 4.5 5.5a2 2 0 0 1 2.1-2z"/>',
    'chev': '<path d="M6 9l6 6 6-6"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'shield': '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    'home': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    'bed': '<path d="M3 18V7M3 13h18v5M21 18v-5a3 3 0 0 0-3-3h-7v3"/><circle cx="7" cy="10.5" r="1.8"/>',
    'clinic': '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/>',
    'leaf': '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19c3-4 6-7 10-9"/>',
    'users': '<circle cx="9" cy="8" r="3.2"/><path d="M3 19c.6-3.4 3-5.5 6-5.5s5.4 2.1 6 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M16 13.6c2.6.2 4.4 2 5 5.4"/>',
    'heart': '<path d="M12 20s-7.5-4.6-9.2-9.4C1.6 7 3.8 4 7 4c2.1 0 3.6 1.2 5 3 1.4-1.8 2.9-3 5-3 3.2 0 5.4 3 4.2 6.6C19.5 15.4 12 20 12 20z"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h10"/>',
    'star': '<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.8L12 16.8 6.8 19.6l1-5.8L3.5 9.7l5.9-.8z" fill="currentColor" stroke="none"/>',
    'tg': '<path d="M21 4L3 11l6 2 2 6 3-4 5 4z"/><path d="M9 13l12-9"/>',
    'viber': '<path d="M12 3c5 0 8 2.5 8 7.5S17 18 12 18l-4 3v-3.6C5.6 16.3 4 14 4 10.5 4 5.5 7 3 12 3z"/><path d="M10 8.5c.3 1.8 1.7 3.2 3.5 3.5"/>',
    'wa': '<path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.8z"/><path d="M9.5 9c.2 2 1.8 3.8 4 4.4"/>',
    'spark': '<path d="M12 2.5v19M2.5 12h19M5.3 5.3l13.4 13.4M18.7 5.3L5.3 18.7"/>',
    'test': '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 12l2 2 4-4"/>',
    'doc': '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
}


def icon(name, size=20, sw=1.6, extra=''):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" '
            f'style="flex: none{extra}">{ICONS[name]}</svg>')


# ---------- small building blocks ----------
def eyebrow(text, dark=False):
    col = LIME if dark else GREEN_D
    return (f'<p class="eb" style="display: inline-flex; align-items: center; gap: 14px; font-size: 13px; line-height: 1; '
            f'font-weight: 600; letter-spacing: .18em; text-transform: uppercase; color: {col}">'
            f'<span style="width: 36px; height: 1px; flex: none; background: {col}"></span>{text}</p>')


def h2(html, dark=False, size='clamp(40px, 4.6vw, 88px)', extra=''):
    col = IVORY if dark else INK
    return (f'<h2 class="sr" style="{FD}; font-weight: 500; font-size: {size}; line-height: 1; '
            f'letter-spacing: -.035em; color: {col}; text-wrap: balance{extra}">{html}</h2>')


def em(text, dark=False):
    col = LIME if dark else GREEN
    return f'<span style="{FS}; font-size: 1.14em; letter-spacing: -.01em; color: {col}">{text}</span>'


def btn(label, href='#contacts', kind='g', size='l', ico='arrow'):
    h = 64 if size == 'l' else 54
    d = 46 if size == 'l' else 38
    if kind == 'g':   # green
        bg, fg, ibg, ifg, cls = GREEN, '#FFFFFF', '#FFFFFF', GREEN, 'btn btn-g'
    elif kind == 'lime':
        bg, fg, ibg, ifg, cls = LIME, FOREST, FOREST, LIME, 'btn btn-l'
    elif kind == 'light':
        bg, fg, ibg, ifg, cls = IVORY, FOREST, GREEN, '#FFFFFF', 'btn btn-l'
    else:             # outline on light
        bg, fg, ibg, ifg, cls = 'transparent', INK, INK, IVORY, 'btn btn-o'
    border = f'; box-shadow: inset 0 0 0 1px rgba(19,24,15,.22)' if kind == 'o' else ''
    return (f'<a href="{href}" class="{cls}" style="display: inline-flex; align-items: center; gap: 14px; '
            f'height: {h}px; padding: 0 9px 0 28px; border-radius: 999px; background: {bg}; color: {fg}; '
            f'font-weight: 600; font-size: {16 if size == "l" else 15}px; white-space: nowrap{border}">{label}'
            f'<span class="ic" style="width: {d}px; height: {d}px; border-radius: 50%; background: {ibg}; color: {ifg}; '
            f'display: grid; place-items: center">{icon(ico, 18, 1.8)}</span></a>')


def phone_link(dark=False, size=22):
    col = IVORY if dark else INK
    ring = 'rgba(243,239,230,.24)' if dark else 'rgba(19,24,15,.18)'
    return (f'<a href="{PHONE1_TEL}" class="btn {"tel-d" if dark else "tel"}" style="display: inline-flex; align-items: center; gap: 14px; '
            f'color: {col}; font-weight: 600; font-size: {size}px; letter-spacing: -.01em; white-space: nowrap">'
            f'<span class="tel-i" style="width: 52px; height: 52px; flex: none; border-radius: 50%; box-shadow: inset 0 0 0 1px {ring}; '
            f'display: grid; place-items: center; color: {LIME if dark else GREEN}">{icon("phone", 20)}</span>'
            f'{PHONE1}</a>')


def chip(text, href='#', dark=False, cls='chip'):
    if dark:
        return (f'<a href="{href}" class="{cls}" style="display: inline-flex; align-items: center; height: 40px; '
                f'padding: 0 16px; border-radius: 999px; border: 1px solid rgba(243,239,230,.3); color: {IVORY}; '
                f'font-size: 14px; font-weight: 500; white-space: nowrap">{text}</a>')
    return (f'<a href="{href}" class="{cls}" style="display: inline-flex; align-items: center; height: 44px; '
            f'padding: 0 18px; border-radius: 999px; border: 1px solid rgba(19,24,15,.2); color: {INK}; '
            f'background: rgba(251,249,244,.6); font-size: 15px; font-weight: 500; white-space: nowrap">{text}</a>')


_RING=[0]


def spin_badge(text, size=180, bg=LIME, fg=FOREST, center_icon='arrow', href='#contacts', label='⟪Консультація‖Консультация⟫'):
    r = size / 2
    tr = r - 22
    _RING[0] += 1
    rid = f'ring{_RING[0]}'
    # the ring text always fits the circle exactly: size the font to the longest language variant
    import math, re as _re
    variants = _re.findall(r'⟪(.*?)‖(.*?)⟫', text)
    n = max([len(text)] if not variants else [len(_re.sub(r'⟪(.*?)‖(.*?)⟫', lambda m: m.group(k), text)) for k in (1, 2)])
    circ = 2 * math.pi * tr - 2
    fsz = round(min(13.5, circ / (n * 0.86)), 1)
    return (f'<a href="{href}" aria-label="{label}" class="btn" style="position: relative; display: grid; place-items: center; '
            f'width: {size}px; height: {size}px; border-radius: 50%; background: {bg}; color: {fg}">'
            f'<svg aria-hidden="true" class="spin" width="{size}" height="{size}" viewBox="0 0 {size} {size}" '
            f'style="position: absolute; inset: 0">'
            f'<defs><path id="{rid}" d="M {r},{r} m -{tr},0 a {tr},{tr} 0 1,1 {2*tr},0 a {tr},{tr} 0 1,1 -{2*tr},0"/></defs>'
            f'<text fill="{fg}" style="font-family: Onest, sans-serif; font-size: {fsz}px; font-weight: 600; text-transform: uppercase">'
            f'<textPath href="#{rid}" textLength="{circ:.1f}" lengthAdjust="spacing">{text}</textPath></text></svg>'
            f'<span style="width: {int(size*0.38)}px; height: {int(size*0.38)}px; border-radius: 50%; background: {fg}; color: {bg}; '
            f'display: grid; place-items: center">{icon(center_icon, 24, 1.8)}</span></a>')


def img(key, alt, style, cls='', attrs=''):
    c = f' class="{cls}"' if cls else ''
    a = f' {attrs}' if attrs else ''
    return f'<img src="{src(key)}" alt="{alt}"{c}{a} style="{style}">'


CSS = r"""
body{margin:0;background:#0B1810}
*{box-sizing:border-box}
h1,h2,h3,h4,p,ul,ol,figure,blockquote,dl,dd{margin:0}
ul,ol{padding:0;list-style:none}
img{display:block;max-width:100%}
a{color:#3C611B;text-decoration:none}a:hover{color:#13180F}
button{font:inherit;cursor:pointer}
input,select,textarea{font:inherit}
summary{cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}
::selection{background:#C5E07A;color:#102218}
:focus-visible{outline:2px solid #4E7A25;outline-offset:3px}

@keyframes r-up{from{transform:translateY(108%)}to{transform:none}}
@keyframes r-fade{from{opacity:0;transform:translateY(36px)}to{opacity:1;transform:none}}
@keyframes r-spin{to{transform:rotate(360deg)}}
@keyframes r-mq{to{transform:translateX(-50%)}}
@keyframes r-pulse{0%{box-shadow:0 0 0 0 rgba(197,224,122,.7)}70%{box-shadow:0 0 0 12px rgba(197,224,122,0)}100%{box-shadow:0 0 0 0 rgba(197,224,122,0)}}
@keyframes r-kb{from{transform:scale(1.14)}to{transform:scale(1)}}
@keyframes r-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes r-clip{from{clip-path:inset(9% 6% 9% 6% round 56px)}to{clip-path:inset(0 0 0 0 round 36px)}}
@keyframes r-px{from{transform:translateY(-6%) scale(1.14)}to{transform:translateY(6%) scale(1.14)}}
@keyframes r-hz{from{transform:scale(1)}to{transform:scale(1.12)}}
@keyframes r-prog{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes r-fill{from{background-position:100% 0}to{background-position:0 0}}

.ln{display:block;overflow:hidden;padding-bottom:.1em;margin-bottom:-.1em}
.ln>span{display:inline-block;animation:r-up 1.25s cubic-bezier(.16,1,.3,1) both;animation-delay:calc(var(--d,0) * 120ms + 120ms)}
.fd{animation:r-fade 1.1s cubic-bezier(.16,1,.3,1) both;animation-delay:calc(var(--d,0) * 120ms + 450ms)}
.kb{animation:r-kb 2.8s cubic-bezier(.16,1,.3,1) both}
.spin{animation:r-spin 24s linear infinite}
.mq{animation:r-mq 44s linear infinite}
.mq.slow{animation-duration:80s}
.mq.rev{animation-direction:reverse}
.pulse{animation:r-pulse 2.2s infinite}
.float{animation:r-float 6s ease-in-out infinite}

.btn{transition:background-color .35s,color .35s,transform .45s cubic-bezier(.16,1,.3,1),box-shadow .35s}
.btn:hover{transform:translateY(-2px)}
.btn-g:hover{background:#3C611B!important;color:#fff!important;box-shadow:0 18px 40px -16px rgba(60,97,27,.65)}
.btn-l:hover{background:#FFFFFF!important}
.btn-o:hover{background:#13180F!important;color:#F3EFE6!important}
.btn .ic{transition:transform .5s cubic-bezier(.16,1,.3,1)}
.btn:hover .ic{transform:rotate(-45deg)}
.lnk .ar{transition:transform .45s cubic-bezier(.16,1,.3,1)}
.lnk:hover .ar{transform:translateX(6px)}
.ul{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .45s cubic-bezier(.16,1,.3,1)}
.ul:hover{background-size:100% 1px}
.zm{overflow:hidden}
.zm img{transition:transform 1.4s cubic-bezier(.16,1,.3,1)}
.hv:hover .zm img{transform:scale(1.07)}
.chip{transition:background-color .3s,color .3s,border-color .3s}
.chip:hover{background:#13180F!important;color:#F3EFE6!important;border-color:#13180F!important}
.chip-d{transition:background-color .3s,color .3s,border-color .3s}
.chip-d:hover{background:#C5E07A!important;color:#102218!important;border-color:#C5E07A!important}
.big-tel{transition:color .4s}
.big-tel:hover{color:#C5E07A!important}
.dip{transition:transform .6s cubic-bezier(.16,1,.3,1)}
.dips:hover .dip{transform:rotate(0) translateY(-6px)!important}

.ni{position:static}
.ni-r{position:relative}
.ni>a .chev{transition:transform .35s}
.mega,.drop{opacity:0;visibility:hidden;transform:translateY(-10px);transition:opacity .35s,transform .5s cubic-bezier(.16,1,.3,1),visibility .35s;z-index:60}
.mega{position:absolute;left:0;right:0;top:100%}
.drop{position:absolute;left:0;top:100%;min-width:300px}
.ni:hover>.mega,.ni:focus-within>.mega,.ni:hover>.drop,.ni:focus-within>.drop{opacity:1;visibility:visible;transform:none}
.ni:hover>a .chev{transform:rotate(180deg)}
.ni:hover>a{color:#3C611B!important}
.ml{transition:background-color .3s,padding .45s cubic-bezier(.16,1,.3,1)}
.ml:hover{background:#EEF2E2!important;padding-left:24px!important}
.ml .ar{transition:transform .45s cubic-bezier(.16,1,.3,1),opacity .3s;opacity:.35}
.ml:hover .ar{transform:translateX(4px);opacity:1}
.burger{display:none!important}
.mbar{display:none!important}
@media (max-width:1680px){.hide-l{display:none!important}}
@media (max-width:1360px){.nav{display:none!important}.burger{display:inline-flex!important}}
@media (max-width:1240px){.hide-m{display:none!important}}
@media (max-width:760px){.hide-s{display:none!important}.mbar{display:flex!important}}

.fmts .fmt{transition:flex-grow .9s cubic-bezier(.16,1,.3,1)}
.fmts .fmt:hover{flex-grow:1.6}
.fmt .fmt-bg{transition:transform 1.6s cubic-bezier(.16,1,.3,1)}
.fmt:hover .fmt-bg{transform:scale(1.06)}
.fmt .fl{transition:padding .45s cubic-bezier(.16,1,.3,1),color .3s}
.fmt .fl:hover{padding-left:10px!important;color:#C5E07A!important}

.row{transition:background-color .55s,color .55s}
.row:hover{background:#102218!important;color:#F3EFE6!important}
.row:hover .row-mut{color:rgba(243,239,230,.74)!important}
.row:hover .row-num{color:#C5E07A!important}
.row:hover .row-chip{border-color:rgba(243,239,230,.32)!important;color:#F3EFE6!important}
.ml:hover .mi{background:#C5E07A!important;transform:rotate(-6deg)}
.mi{transition:background-color .35s,transform .5s cubic-bezier(.16,1,.3,1)}
.row .row-ic{transition:transform .9s cubic-bezier(.16,1,.3,1),background-color .5s,color .5s}
.row:hover .row-ic{transform:rotate(-8deg) scale(1.06);background:rgba(243,239,230,.08)!important;color:#F3EFE6!important}
.wb{transition:background-color .45s}
.wb:hover{background:#FBF9F4!important}
.wb .wi{transition:transform .7s cubic-bezier(.16,1,.3,1),background-color .4s}
.wb:hover .wi{transform:rotate(-8deg) scale(1.06);background:#C5E07A!important}
.row .row-img{transition:transform .9s cubic-bezier(.16,1,.3,1)}
.row:hover .row-img{transform:rotate(-4deg) scale(1.08)}
.row .row-go{transition:transform .6s cubic-bezier(.16,1,.3,1),background-color .4s,color .4s}
.row:hover .row-go{transform:rotate(-45deg);background:#C5E07A!important;color:#102218!important}

.card-up{transition:transform .6s cubic-bezier(.16,1,.3,1),box-shadow .6s}
.card-up:hover{transform:translateY(-6px);box-shadow:0 30px 60px -30px rgba(16,34,24,.35)}

details[open] .pl{transform:rotate(45deg);background:#4E7A25!important;color:#fff!important}
.pl{transition:transform .45s cubic-bezier(.16,1,.3,1),background-color .3s,color .3s}
details summary:hover h3{color:#3C611B!important}

.hs{scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain;scroll-behavior:smooth}
.hs::-webkit-scrollbar{display:none}
.hs>*{scroll-snap-align:start}
.prog{transform:scaleX(0);transform-origin:0 50%}

.pill{transition:background-color .3s,color .3s,border-color .3s}
.pill input{position:absolute;opacity:0;width:1px;height:1px;pointer-events:none}
.pill:hover{border-color:#13180F!important}
.pill:has(input:checked){background:#102218!important;color:#F3EFE6!important;border-color:#102218!important}
.pill:has(input:focus-visible){outline:2px solid #4E7A25;outline-offset:3px}
.span2{grid-column:span 2}
.rspan2{grid-row:span 2}
@media (max-width:900px){.span2{grid-column:auto}.rspan2{grid-row:auto}}

@supports (animation-timeline: view()){
  .rc-motion .sr{animation:r-fade linear both;animation-timeline:view();animation-range:entry 0% cover 22%}
  .rc-motion .sr2{animation:r-fade linear both;animation-timeline:view();animation-range:entry 10% cover 30%}
  .rc-motion .sr-clip{animation:r-clip linear both;animation-timeline:view();animation-range:entry 0% cover 42%}
  .rc-motion .px img{animation:r-px linear both;animation-timeline:view();animation-range:cover 0% cover 100%}
  .rc-motion .hero-zoom{animation:r-hz linear both;animation-timeline:scroll(root);animation-range:0 1100px}
  .rc-motion .prog{animation:r-prog linear both;animation-timeline:scroll(root)}
  .rc-motion .txt-fill{background:linear-gradient(90deg,#13180F 0 50%,rgba(19,24,15,.16) 50% 100%) 0 0/200% 100% no-repeat;-webkit-background-clip:text;background-clip:text;color:transparent!important;animation:r-fill linear both;animation-timeline:view();animation-range:cover 12% cover 58%}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant:ital,wght@1,500;1,600'
         '&amp;family=Geologica:wght@300;400;500;600&amp;family=Onest:wght@400;500;600;700&amp;display=swap">')


# ---------------- documents of each specialist (shown under the specialist, opened in the lightbox) ----------------
DOC_DIPS = {
    'DOC1': ['DIP1'],
    'DOC2': ['DIP2', 'DIP3', 'DIPM1'],
    'DOC3': [],
    'DOC4': ['DIP4'],
    'DOC5': [f'DIPP{i}' for i in range(1, 7)],
    'DOC6': [f'DIPV{i}' for i in range(1, 13)],
}


def docs_strip(k, name, label='Дипломи та сертифікати', bg=None, show=3):
    """Thumbnails + button for one specialist's diplomas; the rest of the set is in hidden imgs of the same lightbox group."""
    ds = DOC_DIPS.get(k) or []
    if not ds:
        return ''
    g = 'dip-' + k.lower()
    th = ''
    for j, d in enumerate(ds):
        alt = f'{label} — {name}'
        if j < show:
            rot = (-5, 3, -2)[j % 3]
            th += (f'<img src="{src(d)}" alt="{alt}" data-zoom="{g}" loading="lazy" class="dd-th" style="width: 44px; height: 58px; object-fit: cover; border-radius: 8px; '
                   f'background: #FFFFFF; box-shadow: 0 12px 22px -12px rgba(16,34,24,.55); transform: rotate({rot}deg); margin-left: {"0" if j == 0 else "-14px"}">')
        else:
            th += f'<img src="{src(d)}" alt="{alt}" data-zoom="{g}" loading="lazy" hidden style="display: none">'
    return (f'<div class="dd" style="display: flex; align-items: center; gap: 16px; padding: 12px 18px 12px 20px; border-radius: 20px; background: {bg or SAGE}">'
            f'<span style="display: flex; align-items: center; flex: none">{th}</span>'
            f'<button type="button" data-zoom-open="{g}" class="dd-btn" style="flex: 1; display: inline-flex; align-items: center; justify-content: space-between; gap: 10px; padding: 0; border: 0; background: none; font: inherit; font-size: 15px; font-weight: 600; color: {INK}; text-align: left; cursor: zoom-in">'
            f'<span>{label} <span style="color: {MUTED}; font-weight: 500; white-space: nowrap">· {len(ds)}</span></span><span class="ar" style="color: {GREEN}">{icon("arrowR", 16)}</span></button></div>')
