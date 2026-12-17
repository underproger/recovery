# -*- coding: utf-8 -*-
import re, sys, os, json
from common import *
from sec1 import header, hero, marquee, formats, addictions, manifesto, mega_panel, lang_switch, MEGA
from sec2 import why, why_a, steps, test_band, stationary, team, prices
from sec4 import reviews as g_reviews, leadform
from sec3 import reviews, family, faq, seo_text, blog, contacts, final_cta, footer, mobile_bar

OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/rc/canvas/project'
HEIGHTS = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
os.makedirs(OUT, exist_ok=True)

MARK = re.compile(r'⟪(.*?)‖(.*?)⟫', re.S)


def resolve(s, lang):
    s = MARK.sub(lambda m: m.group(1) if lang == 'uk' else m.group(2), s)
    assert '⟪' not in s and '‖' not in s and '⟫' not in s, 'unresolved marker'
    return s


LOGIC = r"""class Component extends DCLogic {
  componentDidMount() {
    // Scroll-linked motion only where the page really scrolls (Play / full view), never on the static canvas.
    this._chk = () => {
      const d = document.documentElement;
      const on = d.scrollHeight > window.innerHeight + 40;
      if (on !== !!(this.state && this.state.motion)) this.setState({ motion: on });
    };
    this._chk();
    this._t = setTimeout(this._chk, 900);
    window.addEventListener('resize', this._chk);
  }
  componentWillUnmount() {
    clearTimeout(this._t);
    window.removeEventListener('resize', this._chk);
  }
  renderVals() {
    if (!this._rf) this._rf = { rev: { current: null }, gal: { current: null } };
    const by = (r, d) => () => {
      const el = r.current;
      if (!el) return;
      const first = el.firstElementChild;
      const step = first ? first.getBoundingClientRect().width + 18 : el.clientWidth * 0.8;
      el.scrollBy({ left: d * step, behavior: 'smooth' });
    };
    return {
      rootCls: this.state && this.state.motion ? 'rc-motion' : '',
      revRef: this._rf.rev, galRef: this._rf.gal,
      revPrev: by(this._rf.rev, -1), revNext: by(this._rf.rev, 1),
      galPrev: by(this._rf.gal, -1), galNext: by(this._rf.gal, 1)
    };
  }
}"""

LOGIC_STATIC = """class Component extends DCLogic {
  renderVals() { return { rootCls: '' }; }
}"""


def doc(lang, title, body, h, logic=LOGIC, bodybg='#0B1810'):
    props = json.dumps({"$preview": {"width": 1920, "height": h}})
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>{CSS.replace('body{margin:0;background:#0B1810}', 'body{margin:0;background:' + bodybg + '}')}</style>
</helmet>
{body}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{logic}
</script>
</body>
</html>
'''


def section_list(lang):
    return [
        ('header', header(lang)), ('hero', hero()), ('marquee', marquee()), ('formats', formats()),
        ('help', addictions()), ('manifesto', manifesto()), ('why', why()), ('consult', leadform()), ('steps', steps()), ('test', test_band()),
        ('stationary', stationary()), ('team', team()), ('prices', prices()), ('reviews', g_reviews()), ('family', family()),
        ('faq', faq()), ('seo', seo_text()), ('blog', blog()), ('contacts', contacts()), ('cta', final_cta()),
        ('footer', footer()),
    ]


ROOT = f'<div class="{{{{rootCls}}}}" style="background: {IVORY}; color: {INK}; {FB}; font-size: 17px; line-height: 1.5; overflow-x: clip">'


def wrap_part(lang, html, first=False):
    body = ROOT + '\n' + html + ('\n' + mobile_bar() if first else '') + '\n</div>'
    body = body.replace('@@LANGSW@@', lang_switch(lang)).replace('@@LANGSW_LIGHT@@', lang_switch(lang, False))
    return resolve(body, lang)


def page(lang):
    secs = section_list(lang)
    html = '\n'.join(h if n in ('header', 'footer') else h for n, h in secs)
    return wrap_part(lang, html, True)


def parts(lang, groups):
    secs = dict(section_list(lang))
    out = []
    for i, g in enumerate(groups):
        out.append(wrap_part(lang, '\n'.join(secs[n] for n in g), i == 0))
    return out


def menu_page():
    lang = 'uk'
    others = ''
    for k in ('home', 'amb', 'rehab', 'about'):
        others += (f'<div style="{WRAP}; padding-top: 72px; padding-bottom: 0"><p style="display: inline-flex; align-items: center; gap: 10px; padding: 10px 18px; border-radius: 999px; background: {FOREST}; color: {IVORY}; font-size: 14px; font-weight: 600">'
                   f'{MEGA[k]["nav"]} {icon("chev", 14, 1.8)}</p></div>'
                   f'<div style="margin-top: -1px">{mega_panel(k, static=True)}</div>')
    body = (f'<div style="background: {IVORY}; color: {INK}; {FB}; font-size: 17px; line-height: 1.5; overflow-x: clip; padding-bottom: 96px">'
            + header(lang, open_key='stat') +
            f'<div style="{WRAP}; padding-top: 96px"><p style="{FD}; font-size: 40px; font-weight: 500; letter-spacing: -.03em; color: {INK}">⟪Інші розділи мегаменю‖Другие разделы мегаменю⟫</p>'
            f'<p style="margin-top: 10px; font-size: 17px; color: {MUTED}">⟪Відкриваються при наведенні на пункт меню (у режимі перегляду).‖Открываются при наведении на пункт меню (в режиме просмотра).⟫</p></div>'
            + others + '</div>')
    body = body.replace('@@LANGSW@@', lang_switch(lang)).replace('@@LANGSW_LIGHT@@', lang_switch(lang, False))
    return resolve(body, lang)


def why_a_page():
    body = ROOT + why_a() + '</div>'
    return resolve(body, 'uk')


GROUPS = [['header', 'hero', 'marquee', 'formats', 'help', 'manifesto'],
          ['why', 'consult', 'steps', 'test', 'stationary'],
          ['team', 'prices', 'reviews', 'family', 'faq'],
          ['seo', 'blog', 'contacts', 'cta', 'footer']]

if __name__ == '__main__':
    files = {}
    for lang, stem, title in (('uk', 'V6', 'RECOVERY — версія 6, головна (UA)'), ('ru', 'V6ru', 'RECOVERY — версия 6, главная (RU)')):
        for i, html in enumerate(parts(lang, GROUPS)):
            name = f'{stem}.dc.html' if i == 0 else f'{stem}-{i + 1}.dc.html'
            last = GROUPS[i][-1]
            bg = {'why': SAGE, 'family': SAGE, 'footer': NIGHT, 'cta': FOREST, 'reviews': FOREST, 'steps': FOREST}.get(last, IVORY)
            files[name] = doc(lang, f'{title} · {i + 1}/{len(GROUPS)}', html, HEIGHTS.get(name, 8000), LOGIC, bg)
    files['V6menu.dc.html'] = doc('uk', 'RECOVERY — версія 6, мегаменю', menu_page(), HEIGHTS.get('V6menu.dc.html', 3000), LOGIC_STATIC, '#F3EFE6')
    files['V6why-a.dc.html'] = doc('uk', 'RECOVERY — блок «Чому RECOVERY», варіант A', why_a_page(), HEIGHTS.get('V6why-a.dc.html', 2000), LOGIC_STATIC, '#E6EBDA')
    import pages
    for stem, title, fn in pages.TEMPLATES:
        ps = fn()
        for i, html in enumerate(ps):
            name = f'{stem}.dc.html' if i == 0 else f'{stem}-{i + 1}.dc.html'
            suffix = f' · {i + 1}/{len(ps)}' if len(ps) > 1 else ''
            files[name] = doc('uk', f'RECOVERY — шаблон: {title}{suffix}', wrap_part('uk', html, i == 0), HEIGHTS.get(name, 8000), LOGIC, NIGHT if i == len(ps) - 1 else {'T1service.dc.html': SAGE}.get(name, IVORY))
    for f in os.listdir(OUT):
        if f.endswith('.dc.html'):
            os.remove(os.path.join(OUT, f))
    for name, html in files.items():
        with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
            f.write(html)
        print(name, len(html.encode('utf-8')))
