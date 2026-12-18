# -*- coding: utf-8 -*-
# Inner page templates (UA). Each returns a list of parts (HTML strings), each part ≤ 8000px tall on the canvas.
from common import *
from dicons import dicon
from sec1 import header, messengers
from sec3 import footer, final_cta
from sec4 import leadform, cta_strip
from sec5 import *


def H():
    return header('uk')


# =====================================================================
# 1. SERVICE PAGE — Виведення з запою вдома
# =====================================================================
def service_page():
    right = f'''<div style="position: relative">
      {hero_img("HOMEVISIT", "Нарколог консультує родину вдома", float_card("7 000 грн", "Виїзд, огляд і крапельниця", "left: 24px; bottom: 24px"))}
      <div class="hide-s" style="position: absolute; right: -10px; top: -40px">{spin_badge("Виїзд 24/7 • Анонімно • Київ • ", 150)}</div>
    </div>'''
    hero = inner_hero(
        ['Головна', 'Послуги вдома', 'Виведення з запою вдома'], 'Послуги вдома',
        f'Виведення з запою вдома {em("в Києві")}',
        'Нарколог приїде цілодобово, огляне, поставить крапельницю і залишить рекомендації. Анонімно, без черг і зайвих очей — у звичних домашніх умовах.',
        [('phone24', 'Виїзд 24/7'), ('eye', 'Анонімно'), ('doctor', 'Досвідчений нарколог'), ('pin', 'По всьому Києву')],
        right, 'Викликати нарколога',
        extra=byline())

    toc = ['Коротко про послугу', 'Вдома чи в стаціонарі', 'Коли телефонувати 103', 'Як проходить виведення', 'Що входить у крапельницю',
           'Вартість', 'Лікарі', 'Порада рідним', 'Запитання та відповіді']
    toc_html = ''.join(f'<li><a href="#" class="ml" style="display: flex; align-items: center; justify-content: space-between; gap: 12px; padding: 12px 14px; border-radius: 14px; color: {INK}; font-size: 16px; font-weight: 500"><span style="display: flex; gap: 14px"><span style="color: {GREEN}; {FD}">{i + 1:02d}</span>{t}</span><span class="ar" style="color: {GREEN}">{icon("arrowR", 16)}</span></a></li>' for i, t in enumerate(toc))
    facts = [('pin', 'Де', 'Вдома у пацієнта, по всьому Києву'), ('clock', 'Коли', 'Цілодобово, без вихідних і свят'),
             ('drip', 'Тривалість', 'Процедура 1–2 години, лікар приїде протягом години'), ('doc', 'Вартість', '7 000 грн — виїзд, огляд і крапельниця')]
    fh = ''
    for ic, k, v in facts:
        ico = dicon(ic, 30) if ic in ('pin', 'drip') else icon(ic, 22)
        fh += (f'<div style="display: flex; gap: 16px; padding: 18px 0; border-top: 1px solid {LINE}">'
               f'<span style="width: 48px; height: 48px; flex: none; border-radius: 16px; background: {PAPER}; color: {INK}; display: grid; place-items: center">{ico}</span>'
               f'<div style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 14px; color: {MUTED}">{k}</span><span style="font-size: 18px; font-weight: 600; color: {INK}">{v}</span></div></div>')
    summary = f'''<section style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 24px">
    <div class="sr" style="padding: clamp(28px, 3vw, 48px); border-radius: 32px; background: {IVORY}">
      <h2 style="{FD}; font-size: clamp(30px, 2.4vw, 44px); font-weight: 500; letter-spacing: -.03em; margin-bottom: 12px">Коротко про послугу</h2>
      {fh}
    </div>
    <nav aria-label="Зміст сторінки" class="sr" style="padding: clamp(28px, 3vw, 48px); border-radius: 32px; background: {PAPER}">
      <h2 style="{FD}; font-size: clamp(30px, 2.4vw, 44px); font-weight: 500; letter-spacing: -.03em; margin-bottom: 16px">Зміст</h2>
      <ol style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap: 2px 12px">{toc_html}</ol>
    </nav>
  </div>
</section>'''

    home_ok = ['Запій триває кілька днів', 'Немає важких хронічних хвороб серця, печінки чи судинної системи', 'Раніше не було судом і галюцинацій після відміни алкоголю', 'Поруч є людина, яка може побути з пацієнтом']
    stat_ok = ['Тривалий запій або кілька запоїв поспіль', 'Раніше були судоми, марення чи галюцинації', 'Є серйозні супутні хвороби', 'Немає кому доглянути вдома або обстановка заважає лікуванню']
    danger = ['Людина втратила свідомість або її неможливо розбудити', 'Судоми', 'Біль у грудях, задишка, сильне серцебиття', 'Сплутана свідомість, марення, галюцинації', 'Блювання з кров’ю']
    compare = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Як обрати формат", f"Вдома чи {em('в стаціонарі?')}")}
    <div style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 16px">
      <article class="sr" style="padding: clamp(28px, 3vw, 48px); border-radius: 32px; background: {PAPER}">
        <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 14px"><span style="width: 64px; height: 64px; border-radius: 20px; background: {SAGE}; display: grid; place-items: center">{dicon("homevisit", 40)}</span><h3 style="{FD}; font-size: 30px; font-weight: 500; letter-spacing: -.03em">Вдома зазвичай достатньо, якщо</h3></div>
        {check_list(home_ok)}
      </article>
      <article class="sr" style="padding: clamp(28px, 3vw, 48px); border-radius: 32px; background: {FOREST}; color: {IVORY}">
        <div style="display: flex; align-items: center; gap: 16px; margin-bottom: 14px"><span style="width: 64px; height: 64px; border-radius: 20px; background: rgba(243,239,230,.1); display: grid; place-items: center">{dicon("bed", 40)}</span><h3 style="{FD}; font-size: 30px; font-weight: 500; letter-spacing: -.03em">Краще стаціонар, якщо</h3></div>
        {check_list(stat_ok, True)}
        <div style="margin-top: 22px">{link_more("Наркологічний стаціонар", True)}</div>
      </article>
    </div>
    <div class="sr danger-box" style="margin-top: 16px; display: flex; flex-wrap: wrap; align-items: center; gap: 24px 48px; padding: clamp(26px, 2.6vw, 40px); border-radius: 32px; background: #FBE9E5; color: #5C1A10">
      <div style="flex: 1 1 520px; display: flex; flex-direction: column; gap: 14px">
        <h3 style="{FD}; font-size: clamp(24px, 2vw, 34px); font-weight: 500; letter-spacing: -.025em">Коли не чекати нарколога і телефонувати 103</h3>
        <ul style="display: flex; flex-wrap: wrap; gap: 8px">{''.join(f'<li class="danger-chip" style="display: inline-flex; align-items: center; height: 40px; padding: 0 16px; border-radius: 999px; background: #FFFFFF; font-size: 15px; font-weight: 500">{d}</li>' for d in danger)}</ul>
      </div>
      <a href="tel:103" class="btn btn-103" style="display: inline-flex; align-items: center; gap: 12px; height: 64px; padding: 0 30px; border-radius: 999px; background: #A3261A; color: #FFFFFF; font-weight: 700; font-size: 18px">{icon("phone", 20)}Подзвонити 103</a>
    </div>
  </div>
</section>'''

    steps = [('phone24', 'Дзвінок', 'Розповідаєте про стан людини. Уточнюємо адресу й називаємо час приїзду.'),
             ('homevisit', 'Приїзд лікаря', 'Нарколог приїжджає з усім необхідним — без розголосу і в будь-який час.'),
             ('stetho', 'Огляд', 'Тиск, пульс, стан серця і нервової системи, стаж і тривалість запою.'),
             ('drip', 'Крапельниця', 'Детокс-розчини та препарати, підібрані під стан пацієнта.'),
             ('clipboard', 'Рекомендації', 'План на найближчі дні та варіанти подальшого лікування.')]
    process = f'''<section style="background: {FOREST}; color: {IVORY}; {SEC_I}; border-radius: clamp(28px, 3vw, 48px)">
  <div style="{WRAP}">
    {head("Етапи", f"Як проходить {em('виведення з запою', True)}", True)}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{steps_row(steps, True)}</div>
    {cta_strip("Потрібен нарколог зараз?", "Лікар виїжджає цілодобово. Розмова анонімна і ні до чого не зобов’язує.", True, "Викликати нарколога")}
  </div>
</section>'''

    comp = [('detox', 'Детоксикаційні розчини', 'Виводять продукти розпаду алкоголю та відновлюють водний баланс.'),
            ('heart', 'Підтримка серця і судин', 'Препарати, що стабілізують тиск і серцевий ритм.'),
            ('shield', 'Захист печінки', 'Гепатопротектори, які знижують токсичне навантаження.'),
            ('head', 'Заспокійливі та сон', 'Знімають тривогу, тремор і допомагають заснути.'),
            ('sprout', 'Вітаміни та мікроелементи', 'Поповнюють дефіцит, який виникає під час запою.')]
    cc = ''.join(f'<li class="sr comp-item" style="display: flex; gap: 18px; padding: 22px 0; border-top: 1px solid {LINE}"><span style="width: 60px; height: 60px; flex: none; border-radius: 18px; background: {SAGE}; display: grid; place-items: center">{dicon(ic, 38)}</span><div style="display: flex; flex-direction: column; gap: 4px"><h3 style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em">{t}</h3><p style="font-size: 16px; line-height: 1.55; color: {MUTED}">{d}</p></div></li>' for ic, t, d in comp)
    drip = f'''<section style="{SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 40px 96px; align-items: start">
    <div class="stk" style="display: flex; flex-direction: column; gap: 24px; position: sticky; top: 130px">
      {eyebrow("Склад")}
      <h2 class="sr" style="{FD}; font-weight: 500; font-size: clamp(36px, 3.8vw, 72px); line-height: 1.02; letter-spacing: -.035em">Що входить {em("у крапельницю")}</h2>
      <p style="font-size: 18px; line-height: 1.6; color: {MUTED}">Склад лікар підбирає після огляду — з урахуванням тиску, стану серця, печінки та хронічних хвороб. Універсальної «крапельниці від запою» немає.</p>
      <div style="display: flex; align-items: center; gap: 14px; padding: 18px 20px; border-radius: 20px; background: {SAGE}; font-size: 15.5px; line-height: 1.5; color: {INK}">{dicon("shield", 34)}Не ставте крапельниці самостійно і не запрошуйте «медсестру з оголошення» — це небезпечно без огляду лікаря.</div>
    </div>
    <ul class="comp-list" style="display: flex; flex-direction: column; border-bottom: 1px solid {LINE}">{cc}</ul>
  </div>
</section>'''

    prices = f'''<section id="prices" style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}">
    {head("Вартість", f"Ціни на виведення з запою {em('вдома')}", right=link_more("Усі ціни"))}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{price_table("Виведення з запою вдома", "homevisit", [
        ("Виїзд нарколога: огляд і крапельниця", "Комплексна послуга: виклик нарколога додому, виведення з запою, крапельниця від алкоголю", "7 000 грн"),
        ("Кодування вдома", "Після огляду, за відсутності протипоказань", "12 500 грн")],
        note="Лікар приїде протягом години, процедура триває 1–2 години. Ціни не є публічною офертою — остаточну вартість лікар підтверджує після огляду.")}</div>
  </div>
</section>'''

    p1 = '\n'.join([H(), hero, summary, compare, process, drip, prices])

    doctors = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Хто приїде", f"Лікарі, які {em('проводять детокс')}", right=link_more("Усі лікарі"))}
    <div style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 620px), 1fr)); gap: 16px">{doc_card_h("DOC1")}{doc_card_h("DOC3")}</div>
  </div>
</section>'''

    do = ['Будьте поруч, забезпечте тишу і спокій', 'Давайте воду невеликими ковтками, якщо людина може пити', 'Підготуйте ліки, які людина приймає постійно', 'Запишіть, скільки триває запій і що вживалося']
    dont = ['Не давайте алкоголь «щоб полегшало»', 'Не давайте снодійні та заспокійливі без лікаря', 'Не залишайте людину саму', 'Не сваріть і не з’ясовуйте стосунки зараз']
    family = f'''<section style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}">
    {head("Порада рідним", f"Поки чекаєте {em('на лікаря')}")}
    <div style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 16px">
      <article class="sr" style="padding: clamp(26px, 2.6vw, 44px); border-radius: 32px; background: {IVORY}"><h3 style="{FD}; font-size: 28px; font-weight: 500; letter-spacing: -.025em; margin-bottom: 10px">Що варто зробити</h3>{check_list(do)}</article>
      <article class="sr" style="padding: clamp(26px, 2.6vw, 44px); border-radius: 32px; background: {IVORY}"><h3 style="{FD}; font-size: 28px; font-weight: 500; letter-spacing: -.025em; margin-bottom: 10px">Чого не робити</h3>{check_list(dont, False, "plus")}</article>
      <article class="sr" style="display: flex; flex-direction: column; gap: 18px; padding: clamp(26px, 2.6vw, 44px); border-radius: 32px; background: {FOREST}; color: {IVORY}">
        <span style="width: 72px; height: 72px; border-radius: 22px; background: rgba(243,239,230,.1); display: grid; place-items: center">{dicon("eye", 46)}</span>
        <h3 style="{FD}; font-size: 28px; font-weight: 500; letter-spacing: -.025em">Анонімно — без винятків</h3>
        <p style="font-size: 16.5px; line-height: 1.6; color: rgba(243,239,230,.8)">Лікар приїжджає без розпізнавальних знаків. Дані про лікування — лікарська таємниця і не передаються роботодавцю чи іншим особам.</p>
      </article>
    </div>
  </div>
</section>'''

    faq = faq_block([
        ('Скільки коштує виведення з запою вдома?', 'Вартість залежить від стану, тривалості запою та складу крапельниці. Орієнтовні ціни — у таблиці вище, точну суму лікар назве після огляду.'),
        ('Як швидко приїде нарколог?', 'Виїжджаємо цілодобово по всьому Києву. Час приїзду залежить від району і назвемо його під час дзвінка.'),
        ('Скільки триває крапельниця?', 'Зазвичай кілька годин — точний час залежить від складу і стану пацієнта. Весь цей час лікар поруч.'),
        ('Що робити, якщо людина відмовляється від допомоги?', 'Лікування можливе лише за згодою пацієнта. Лікар або психолог поговорить з людиною і допоможе дійти до рішення без тиску.'),
        ('Чи можна викликати нарколога для родича?', 'Так, більшість дзвінків — від рідних. Розкажіть про ситуацію, і ми підкажемо, як підготуватися до візиту.'),
        ('Коли після домашнього детоксу потрібен стаціонар?', 'Якщо стан не покращується, з’являються судоми, марення або є важкі супутні хвороби. Лікар скаже про це під час огляду.'),
    ], 'Запитання про <span style="' + FS + '; font-size: 1.14em; color: ' + GREEN + '">виведення з запою</span>', 'FAQ')

    sources = f'''<section style="background: {PAPER}; {SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 40px 96px">
    <div style="display: flex; flex-direction: column; gap: 22px">
      {eyebrow("Автори та джерела")}
      <h2 class="sr" style="{FD}; font-weight: 500; font-size: clamp(32px, 3vw, 56px); line-height: 1.05; letter-spacing: -.035em">Хто підготував матеріал</h2>
      {byline()}
      <p style="font-size: 15px; line-height: 1.6; color: {MUTED}">Опубліковано: [дата] · <a href="#" class="ul" style="color: {INK}">Редакційна політика</a></p>
    </div>
    <ol style="display: flex; flex-direction: column; gap: 4px; counter-reset: s">{''.join(f'<li style="display: flex; gap: 16px; padding: 16px 0; border-top: 1px solid {LINE}; font-size: 16px; line-height: 1.5; color: {INK}"><span style="{FD}; color: {GREEN}">{i + 1:02d}</span>{t}</li>' for i, t in enumerate(["Клінічний протокол МОЗ України щодо розладів унаслідок вживання алкоголю — [додати посилання]", "Рекомендації ВООЗ щодо алкоголю та здоров’я — [додати посилання]", "[Джерело 3: настанова або огляд]", "[Джерело 4]"]))}</ol>
  </div>
</section>'''

    related = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Інша допомога", f"Пов’язані {em('послуги')}")}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{service_cards([
        ("drip", "Крапельниця від алкоголю вдома", "Входить у виїзд нарколога: огляд і крапельниця.", "7 000 грн"),
        ("shield", "Кодування вдома", "Після огляду, за відсутності протипоказань.", "12 500 грн"),
        ("glass", "Кодування в центрі", "Методи «Довженко», «Масло», «Еспераль».", "від 8 000 грн"),
        ("bed", "Наркологічний стаціонар", "Лікування під цілодобовим наглядом.", "від 7 100 грн")], 340)}</div>
  </div>
</section>'''

    p2 = '\n'.join([doctors, family, reviews_sec(), leadform(), faq, sources, related, footer()])
    return [p1, p2]


# =====================================================================
# 2. HUB — Наркологічний стаціонар
# =====================================================================
def hub_page():
    right = f'''<div style="position: relative">{hero_img("ROOM", "Кімната для пацієнтів у стаціонарі", float_card("від 7 100 грн", "Проживання, нагляд, лікування"))}</div>'''
    hero = inner_hero(['Головна', 'Стаціонар'], 'Стаціонар', f'Наркологічний стаціонар {em("у Києві")}',
                      'Лікування під цілодобовим наглядом лікаря в окремому будинку з садом. Детокс, терапія, психолог і відпочинок — в одному спокійному місці.',
                      [('phone24', 'Прийом цілодобово'), ('eye', 'Анонімно'), ('stetho', 'Нагляд лікаря 24/7'), ('tree', 'Будинок із садом')],
                      right, 'Дізнатися про вільні місця')
    services = f'''<section style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}">
    {head("Послуги стаціонару", f"Лікування {em('в стаціонарі')}", right=link_more("Ціни на стаціонар"))}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{service_cards([
        ("bedclock", "Виведення з запою в стаціонарі", "При тривалому запої та ризику ускладнень.", "від 7 100 грн"),
        ("detox", "Детоксикація в стаціонарі", "Алкогольна та наркотична — під наглядом 24/7.", "від 7 100 грн"),
        ("glass", "Лікування алкоголізму", "Детокс, терапія, психолог і план профілактики зриву.", "від 7 100 грн"),
        ("capsule", "Лікування наркоманії", "Безпечне зняття абстиненції та робота з тягою.", "від 7 100 грн"),
        ("shield", "Кодування від алкоголізму", "Після детоксу та огляду, за відсутності протипоказань.", "від 8 000 грн"),
        ("sprout", "Комплексне лікування, місяць", "Повний пансіон: лікування, терапія, догляд і харчування.", "від 60 000 грн")])}</div>
  </div>
</section>'''
    feats = ['Цілодобовий медичний нагляд', 'Затишні кімнати для пацієнтів', 'Збалансоване харчування', 'Сад і тераса для прогулянок', 'Групові та індивідуальні заняття', 'Тиша, приватність і безпека']
    cond = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Умови", f"Будинок, а не {em('лікарняна палата')}", right=link_more("Уся фотогалерея"))}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{gallery_bento([("HOUSE_EVE", "Будинок центру"), ("ROOM", "Палата"), ("DETOX", "Процедурний кабінет"), ("DINING", "Їдальня"), ("TERRACE", "Зона відпочинку"), ("GROUP", "Зал для групових занять")])}</div>
    <ul class="sr" style="margin-top: 28px; display: flex; flex-wrap: wrap; gap: 10px">{''.join(f'<li style="display: inline-flex; align-items: center; gap: 10px; height: 46px; padding: 0 18px 0 8px; border-radius: 999px; background: {PAPER}; font-size: 15.5px; font-weight: 500"><span style="width: 30px; height: 30px; border-radius: 50%; background: {SAGE}; color: {GREEN_D}; display: grid; place-items: center">{icon("check", 15, 2)}</span>{f}</li>' for f in feats)}</ul>
  </div>
</section>'''
    steps = [('phone24', 'Консультація', 'Дзвінок або заявка: оцінюємо ситуацію і домовляємося про час.'),
             ('stetho', 'Огляд і план', 'Лікар оглядає пацієнта і складає індивідуальний план лікування.'),
             ('bed', 'Лікування', 'Детокс, медикаменти, психолог і відновлення під наглядом 24/7.'),
             ('path', 'Виписка і підтримка', 'Рекомендації, контрольні консультації і профілактика зриву.')]
    process = f'''<section style="background: {FOREST}; color: {IVORY}; {SEC_I}; border-radius: clamp(28px, 3vw, 48px)">
  <div style="{WRAP}">
    {head("Госпіталізація", f"Як проходить {em('лікування', True)}", True)}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{steps_row(steps, True)}</div>
    {cta_strip("Є вільні місця?", "Зателефонуйте — уточнимо наявність місць і умови госпіталізації.", True, "Дізнатися про місця")}
  </div>
</section>'''
    when = ['Тривалий запій або повторні запої', 'Важка абстиненція, були судоми чи галюцинації', 'Залежність від наркотиків або ліків', 'Вдома немає умов або підтримки для лікування', 'Попередні спроби лікування вдома не допомогли']
    bring = ['Документ, що посвідчує особу (за бажанням — анонімно)', 'Змінний одяг і зручне взуття', 'Засоби особистої гігієни', 'Ліки, які людина приймає постійно', 'Медичні документи, якщо є']
    wb = f'''<section style="{SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 16px">
    <article class="sr" style="padding: clamp(28px, 3vw, 48px); border-radius: 32px; background: {PAPER}">
      <h2 style="{FD}; font-size: clamp(30px, 2.4vw, 44px); font-weight: 500; letter-spacing: -.03em; margin-bottom: 14px">Коли потрібен стаціонар</h2>{check_list(when)}
    </article>
    <article class="sr" style="padding: clamp(28px, 3vw, 48px); border-radius: 32px; background: {SAGE}">
      <h2 style="{FD}; font-size: clamp(30px, 2.4vw, 44px); font-weight: 500; letter-spacing: -.03em; margin-bottom: 14px">Що взяти з собою</h2>{check_list(bring)}
    </article>
  </div>
</section>'''
    p1 = '\n'.join([H(), hero, services, cond, process, wb])

    loc = f'''<section style="background: {PAPER}; {SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 24px 64px; align-items: stretch">
    <div style="display: flex; flex-direction: column; gap: 22px">
      {eyebrow("Розташування")}
      <h2 class="sr" style="{FD}; font-weight: 500; font-size: clamp(32px, 3vw, 56px); line-height: 1.05; letter-spacing: -.035em">Стаціонар у Києві</h2>
      <p style="font-size: 18px; line-height: 1.6; color: {MUTED}">{ADDR.split("‖")[0].replace("⟪", "")}</p>
      <p style="font-size: 16px; line-height: 1.6; color: {MUTED}">Прийом цілодобово. Можемо організувати транспортування пацієнта до центру — уточнюйте під час дзвінка.</p>
      {ctas("Зателефонувати")}
    </div>
    <div class="span2">{map_block()}</div>
  </div>
</section>'''
    faq = faq_block([
        ('Скільки коштує лікування в стаціонарі?', 'Перебування з лікуванням: загальна палата — від 7 100 грн, двомісна — від 9 000 грн, одномісна VIP — від 15 000 грн. У вартість включено палату, медикаменти, лікування, цілодобовий догляд і харчування. Комплексне лікування на місяць (повний пансіон) — від 60 000 грн. Точну вартість лікар розраховує індивідуально.'),
        ('Скільки триває лікування в стаціонарі?', 'Детокс — від кількох днів, реабілітаційна програма — від кількох тижнів. Термін визначає лікар після огляду.'),
        ('Чи можна відвідувати пацієнта?', 'Так, за погодженням з лікарем — щоб візити не заважали лікуванню. [Уточнити правила центру].'),
        ('Чи анонімне лікування в стаціонарі?', 'Так. Інформація про лікування — лікарська таємниця, а поселення можливе без зайвих документів.'),
        ('Чи можна госпіталізувати людину без її згоди?', 'Ні. Лікування можливе лише за згодою пацієнта. Психолог допоможе родині мотивувати людину.'),
    ], 'Запитання про <span style="' + FS + '; font-size: 1.14em; color: ' + GREEN + '">стаціонар</span>', 'FAQ', IVORY)
    seo = [('Що лікують у наркологічному стаціонарі', 'Тривалі запої, важку абстиненцію, залежність від алкоголю, наркотиків і ліків. У стаціонарі можна безпечно провести детокс і одразу почати терапію.'),
           ('Чим стаціонар відрізняється від лікування вдома', 'Цілодобовий нагляд, швидка реакція на ускладнення і середовище без тригерів. Це важливо при тривалому вживанні та супутніх хворобах.'),
           ('Як проходить госпіталізація', 'Після дзвінка лікар оцінює стан, узгоджує дату і час. У день заїзду — огляд, план лікування і знайомство з командою.'),
           ('Що після виписки', 'Пацієнт отримує рекомендації, план профілактики зриву і може продовжити реабілітацію або амбулаторну терапію.')]
    seo_html = ''.join(f'<div style="display: flex; flex-direction: column; gap: 12px; padding-top: 22px; border-top: 1px solid {LINE}"><h3 style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em">{h}</h3><p style="font-size: 16px; line-height: 1.7; color: {MUTED}">{t}</p></div>' for h, t in seo)
    seo_sec = f'''<section style="background: {PAPER}; {SEC_I}">
  <div style="{WRAP}">
    {head("Про стаціонар", f"Наркологічний стаціонар RECOVERY {em('— докладно')}")}
    <div style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 36px 48px">{seo_html}</div>
    {cta_strip("Не знаєте, з чого почати?", "Зателефонуйте — лікар безкоштовно оцінить ситуацію і підкаже, чи потрібен стаціонар.")}
  </div>
</section>'''
    p2 = '\n'.join([loc, reviews_sec(), faq, seo_sec, footer()])
    return [p1, p2]


# =====================================================================
# 3. PRICES
# =====================================================================
def prices_page():
    cats = [('alc', 'Алкоголізм'), ('cod', 'Кодування'), ('drug', 'Наркоманія'), ('stat', 'Стаціонар'), ('psy', 'Психіатрія'), ('home', 'Вдома')]
    chips = ''.join(chip(t, '#p-' + k) for k, t in cats)
    hero = f'''<section aria-labelledby="page-title" style="padding-top: clamp(28px, 3vw, 48px); padding-bottom: clamp(48px, 4vw, 72px)">
  <div style="{WRAP}">
    {crumbs(['Головна', 'Ціни'])}
    <div style="margin-top: clamp(32px, 3vw, 56px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 32px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 26px">
        {eyebrow("Ціни")}
        <h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 5vw, 96px); line-height: .98; letter-spacing: -.045em">Ціни на лікування {em("залежностей")}</h1>
      </div>
      <div style="display: flex; flex-direction: column; gap: 22px">
        <p style="font-size: 19px; line-height: 1.6; color: {MUTED}">Орієнтовна вартість послуг центру. Точну суму лікар називає після огляду — до початку лікування, без доплат «по ходу».</p>
        <div style="display: flex; flex-wrap: wrap; gap: 8px">{chips}</div>
      </div>
    </div>
  </div>
</section>'''
    tables = [('alc', 'Лікування алкоголізму', 'glass', [('Консультація нарколога', 'У медичному центрі', 'від 2\xa0500 грн'), ('Виведення із запою амбулаторно', 'Лікування синдрому відміни алкоголю', 'від 5\xa0500 грн'), ('Загальна палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 7\xa0100 грн'), ('Двомісна палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 9\xa0000 грн'), ('Одномісна VIP-палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 15\xa0000 грн')], False), ('cod', 'Кодування від алкоголю', 'shield', [('Кодування за методом «Довженко»', 'Психотерапевтичний метод', '8\xa0000 грн'), ('Кодування «Масло»', 'Депо масляного розчину дисульфіраму', '11\xa0300 грн'), ('Імплант хірургічний «Еспераль»', 'Підшивка', '17\xa0300 грн')], False), ('drug', 'Лікування наркоманії', 'capsule', [('Консультація нарколога', 'У медичному центрі', 'від 2\xa0500 грн'), ('Тест на наркотики в організмі', 'Експрес-діагностика', 'від 1\xa0700 грн'), ('Загальна палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 7\xa0100 грн'), ('Двомісна палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 9\xa0000 грн'), ('Одномісна VIP-палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 15\xa0000 грн')], False), ('stat', 'Стаціонар: комплексно', 'bed', [('Комплексне лікування в стаціонарі, 1 місяць', 'Повний пансіон — системне лікування', 'від 60\xa0000 грн'), ('Індивідуальний пост', 'Персональний догляд біля пацієнта', 'від 2\xa0000 грн'), ('Кодування від наркотиків', 'Імплантація блокатора «Налтрексон»', 'від 22\xa0300 грн')], True), ('psy', 'Психіатрія та психотерапія', 'head', [('Консультація лікаря-психіатра', 'У медичному центрі', '2\xa0100 грн'), ('Консультація психіатра, к.м.н.', 'Веньвцева Н. Ю.', '2\xa0500 грн'), ('Консультація лікаря-невролога', 'У медичному центрі', 'від 2\xa0500 грн'), ('Сеанс психотерапії', 'Індивідуальна сесія', 'від 2\xa0500 грн'), ('Амбулаторне лікування психічних розладів', 'Без госпіталізації', '4\xa0600 грн'), ('Загальна палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 7\xa0100 грн'), ('Двомісна палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 9\xa0000 грн'), ('Одномісна VIP-палата з лікуванням*', 'Перебування, медикаменти, догляд, харчування', 'від 15\xa0000 грн')], False), ('home', 'Вдома', 'homevisit', [('Виїзд нарколога: огляд і крапельниця', 'Виклик додому, виведення з запою, крапельниця. Лікар приїде протягом години, процедура 1–2 години', '7\xa0000 грн'), ('Кодування вдома', 'Після огляду, без протипоказань', '12\xa0500 грн')], False)]
    tb = ''.join(price_table(t, ic, rows, dark, 'p-' + k) for k, t, ic, rows, dark in tables)
    tb += ('<p class="sr" style="grid-column: 1 / -1; font-size: 15px; line-height: 1.6; color: ' + MUTED + '">* У вартість включено: перебування у палаті, медикаменти, лікування, цілодобовий догляд, харчування. '
           'Точна вартість лікування розраховується індивідуально — лікар називає її після огляду, до початку лікування.</p>')
    body = f'''<section style="padding-bottom: clamp(72px, 6vw, 112px)">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 620px), 1fr)); gap: 16px; align-items: start">{tb}</div>
  <div style="{WRAP}">
    <div class="sr" style="margin-top: 16px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 14px">
      {''.join(f'<div style="display: flex; flex-direction: column; gap: 14px; padding: 26px; border-radius: 26px; background: {SAGE}"><span style="width: 56px; height: 56px; border-radius: 18px; background: {PAPER}; display: grid; place-items: center">{dicon(ic, 34)}</span><h3 style="{FD}; font-size: 21px; font-weight: 500; letter-spacing: -.02em">{t}</h3><p style="font-size: 15px; line-height: 1.55; color: {MUTED}">{d}</p></div>' for ic, t, d in [("stetho", "Стан пацієнта", "Тривалість вживання, супутні хвороби, вираженість абстиненції."), ("drip", "Препарати", "Склад крапельниць і терапії підбирається індивідуально."), ("bed", "Формат", "Вдома, амбулаторно чи стаціонар — і тривалість курсу."), ("license", "Без доплат", "Суму узгоджуємо до початку лікування. Ціни не є публічною офертою.")])}
    </div>
  </div>
</section>'''
    faq = faq_block([
        ('Чи потрібно платити за консультацію по телефону?', 'Ні, консультація по телефону безкоштовна й анонімна.'),
        ('Чому на сайті ціна «від»?', 'Остаточна вартість залежить від стану пацієнта і складу лікування. Лікар називає її після огляду.'),
        ('Як можна оплатити?', '[Уточнити способи оплати: готівка, картка, рахунок для юросіб].'),
        ('Чи можна оплатити реабілітацію частинами?', '[Уточнити умови центру].'),
    ], 'Запитання про <span style="' + FS + '; font-size: 1.14em; color: ' + GREEN + '">оплату</span>', 'FAQ', PAPER)
    return ['\n'.join([H(), hero, body, leadform(), faq, footer()])]


# =====================================================================
# 4. DOCTORS LIST
# =====================================================================
def doctors_page():
    filters = ''.join(
        (f'<span style="display: inline-flex; align-items: center; height: 44px; padding: 0 18px; border-radius: 999px; background: {FOREST}; color: {IVORY}; font-size: 15px; font-weight: 600">{t}</span>' if i == 0 else chip(t, '#'))
        for i, t in enumerate(['Усі спеціалісти', 'Наркологи', 'Психологи', 'Неврологи']))
    hero = f'''<section aria-labelledby="page-title" style="padding-top: clamp(28px, 3vw, 48px); padding-bottom: clamp(48px, 4vw, 72px)">
  <div style="{WRAP}">
    {crumbs(['Головна', 'Про центр', 'Лікарі'])}
    <div style="margin-top: clamp(32px, 3vw, 56px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 32px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 26px">{eyebrow("Команда")}<h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 5vw, 96px); line-height: .98; letter-spacing: -.045em">Лікарі та психологи {em("центру")}</h1></div>
      <div style="display: flex; flex-direction: column; gap: 22px"><p style="font-size: 19px; line-height: 1.6; color: {MUTED}">Нарколог, невролог і психологи працюють однією командою: кожного пацієнта ведуть разом — від детоксу до реабілітації і підтримки після курсу.</p><div style="display: flex; flex-wrap: wrap; gap: 8px">{filters}</div></div>
    </div>
  </div>
</section>'''
    cards = f'''<section style="padding-bottom: clamp(72px, 6vw, 112px)">
  <div class="doc-grid" style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 760px), 1fr)); gap: 16px">{''.join(doc_card_h(k) for k in DOC_ORDER)}</div>
</section>'''
    team = [('group', 'Командний підхід', 'Нарколог, невролог і психолог обговорюють кожного пацієнта і коригують план разом.'),
            ('target', 'Індивідуальний план', 'Лікування підбираємо під стан, стаж вживання і супутні хвороби.'),
            ('license', 'Сертифіковані фахівці', 'Дипломи та сертифікати кожного лікаря — на сторінці спеціаліста.')]
    how = f'''<section style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}">
    {head("Як ми працюємо", f"Одна команда — {em('один план лікування')}")}
    <div class="hg-3" style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 360px), 1fr)); gap: 1px; background: rgba(19,24,15,.16); border: 1px solid rgba(19,24,15,.16); border-radius: 32px; overflow: hidden">
      {''.join(f'<article class="wb" style="display: flex; flex-direction: column; gap: 22px; padding: 36px; background: {SAGE}"><span class="wi" style="width: 84px; height: 84px; border-radius: 26px; background: {PAPER}; display: grid; place-items: center">{dicon(ic, 52)}</span><h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em">{t}</h3><p style="font-size: 16px; line-height: 1.55; color: {MUTED}">{d}</p></article>' for ic, t, d in team)}
    </div>
    {cta_strip("Не знаєте, до кого звернутися?", "Опишіть ситуацію — підберемо спеціаліста і час консультації.")}
  </div>
</section>'''
    return ['\n'.join([H(), hero, cards, how, final_cta(), footer()])]


# =====================================================================
# 5. DOCTOR PROFILE
# =====================================================================
# per-specialist content of the profile page; DOC1 keeps the template's placeholders where data is still missing
DOCP = {
    'DOC1': dict(first='Ігнатченко Антон', patr='Володимирович', crumb='Ігнатченко А. В.',
                 lead='Лікар-нарколог центру RECOVERY. Працює з алкогольною та наркотичною залежністю, проводить детокс вдома і в стаціонарі, допомагає при психосоматичних розладах.',
                 stats=[('Стаж', '8+ років'), ('Категорія', '[___]'), ('Приймає', 'вдома · у центрі · у стаціонарі')],
                 chips=['Алкогольна залежність', 'Наркотична залежність', 'Виведення з запою', 'Детоксикація', 'Психосоматика'],
                 about=[], edu=[('[Рік]', '[Назва медичного університету], спеціальність «Лікувальна справа»'), ('[Рік]', 'Інтернатура за спеціальністю «Психіатрія, наркологія» — [заклад]'),
           ('[Рік]', 'Курси підвищення кваліфікації: [тема]'), ('[Рік]', 'Сертифікат: [назва]')],
                 helps=[('glass', 'Алкогольна залежність'), ('capsule', 'Наркотична залежність'), ('nobottle', 'Виведення з запою'), ('detox', 'Детоксикація'), ('head', 'Психосоматика'), ('homevisit', 'Виїзд додому')], articles=True),
    'DOC2': dict(first='Магеря Богдан', patr='Олегович', crumb='Магеря Б. О.',
                 lead='Завідувач відділення і провідний педагог-психолог центру RECOVERY. Працює з мотивацією на відмову від вживання і співзалежністю, веде групову та індивідуальну роботу.',
                 stats=[('Досвід', '15 років із залежними'), ('Посада', 'Завідувач відділення'), ('Формат', 'індивідуально · у групі')],
                 chips=['Мотивація', 'Співзалежність', 'Групова терапія', 'Індивідуальна робота'],
                 about=[],
                 edu=[('2007', 'Національний педагогічний університет імені М. П. Драгоманова — бакалавр філософії'),
                      ('2008', 'НПУ імені М. П. Драгоманова, спеціальність «Релігієзнавство» — філософ, викладач релігієзнавства'),
                      ('2014', 'Перепідготовка за спеціальністю «Психологія» в Інституті перепідготовки та підвищення кваліфікації НПУ імені М. П. Драгоманова — кваліфікація «психолог»')],
                 helps=[('target', 'Мотивація на тверезість'), ('family', 'Співзалежність'), ('group', 'Групова терапія'), ('chat', 'Індивідуальні консультації'), ('path', 'Реабілітація'), ('heart', 'Підтримка рідних')],
                 articles=True),
    'DOC3': dict(first='Канюка Ольга', patr='Павлівна', crumb='Канюка О. П.',
                 lead='Лікар-невролог першої категорії і рефлексотерапевт центру RECOVERY. Відновлює нервову систему після токсичного впливу, лікує біль, проводить рефлексо- та фізіотерапію.',
                 stats=[('Стаж', '25 років'), ('Категорія', 'Перша'), ('Напрям', 'Неврологія')],
                 chips=['Неврологія', 'Рефлексотерапія', 'Фізіотерапія', 'Лікування болю'],
                 about=[], edu=[],
                 helps=[('head', 'Відновлення нервової системи'), ('detox', 'Наслідки токсичного впливу'), ('heart', 'Лікування болю'), ('sprout', 'Рефлексотерапія'), ('stetho', 'Фізіотерапія')],
                 articles=False),
    'DOC4': dict(first='Мазниченко Тетяна', patr='Віталіївна', crumb='Мазниченко Т. В.',
                 lead='Практичний психолог центру RECOVERY. Працює в гештальт- та емоційно-фокусованій терапії: з емоціями, стосунками і емоційним болем.',
                 stats=[('Стаж', '13+ років'), ('Підходи', 'Гештальт · ЕФТ')],
                 chips=['Гештальт-терапія', 'Емоційно-фокусована терапія', 'Стосунки'],
                 about=[], edu=[],
                 helps=[('chat', 'Гештальт-терапія'), ('heart', 'Емоційно-фокусована терапія'), ('family', 'Стосунки'), ('head', 'Робота з емоційним болем')],
                 articles=False),
    'DOC5': dict(first='Присяжнюк Юлія', patr='Михайлівна', crumb='Присяжнюк Ю. М.',
                 lead='Психолог, гештальт-терапевт, арт-терапевт, сімейний системний терапевт, сімейний психолог і психотерапевт. Досвід роботи — з 2008 року.',
                 stats=[('Досвід', 'з 2008 року'), ('Працює з', 'родинами, дітьми, підлітками')],
                 chips=['Гештальт-терапія', 'Арт-терапія', 'Сімейна системна терапія', 'Ігрова залежність'],
                 about=['Працює з сім’ями, парами, батьками і дітьми. Індивідуально — з дорослими, дітьми від 6 років і підлітками.',
                        'Має досвід роботи з наркотичною залежністю, лудоманією, залежністю від цифрових ігор, а також з родинами залежних.',
                        'Супроводжує залежних і їхніх рідних під час реабілітації та після неї.'],
                 edu=[],
                 helps=[('family', 'Сімейна терапія'), ('heart', 'Робота з парами'), ('sprout', 'Діти від 6 років і підлітки'), ('capsule', 'Наркотична залежність'), ('dice', 'Лудоманія та ігрова залежність'), ('path', 'Супровід під час і після реабілітації')],
                 articles=False),
    'DOC6': dict(first='Веньовцева Наталія', patr='Юріївна', crumb='Веньовцева Н. Ю.',
                 lead='Лікар-психіатр першої категорії, психолог, психотерапевт, кандидат медичних наук. Досвід роботи — понад 13 років.',
                 stats=[('Досвід', '13+ років'), ('Категорія', 'Перша'), ('Ступінь', 'Кандидат мед. наук')],
                 chips=['Психіатрія', 'Психотерапія', 'Медична психологія', 'Залежності'],
                 about=['Займається діагностикою та лікуванням широкого спектра психічних розладів, зокрема пов’язаних із вживанням психоактивних речовин.',
                        'Підбирає лікування індивідуально і застосовує нові підходи до терапії.',
                        'Забезпечує медико-психологічний супровід пацієнтів центру на всіх етапах лікування.'],
                 edu=[('2008', 'Національний медичний університет імені О. О. Богомольця, «Медична психологія» — лікар, диплом з відзнакою'),
                      ('2009', 'НМУ імені О. О. Богомольця, «Медична психологія» — магістр, диплом з відзнакою'),
                      ('2010', 'НМУ імені О. О. Богомольця, «Лікувальна справа» — лікар, диплом з відзнакою'),
                      ('2016', 'Кандидат медичних наук за спеціальністю «Медична психологія» — Харківська медична академія післядипломної освіти МОЗ України')],
                 helps=[('head', 'Психічні розлади'), ('capsule', 'Розлади через вживання ПАР'), ('stetho', 'Діагностика'), ('clipboard', 'Індивідуальний план лікування'), ('chat', 'Психотерапія'), ('path', 'Супровід на всіх етапах')],
                 articles=False),
}


def doctor_page(k='DOC1'):
    P = DOCP[k]
    n, r, e, t = DOCS[k]
    chips_ = ''.join(f'<span style="display: inline-flex; align-items: center; height: 40px; padding: 0 16px; border-radius: 999px; background: {PAPER}; box-shadow: inset 0 0 0 1px {LINE}; font-size: 14.5px; font-weight: 500">{c}</span>' for c in P["chips"])
    stats = P['stats']
    st = ''.join(f'<div style="display: flex; flex-direction: column; gap: 4px; padding: 18px 22px; border-radius: 20px; background: {PAPER}"><span style="font-size: 13.5px; color: {MUTED}">{k}</span><span style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em">{v}</span></div>' for k, v in stats)
    hero = f'''<section aria-labelledby="page-title" style="padding-top: clamp(28px, 3vw, 48px); {PAD_B}">
  <div style="{WRAP}">
    {crumbs(['Головна', 'Лікарі', P['crumb']])}
    <div style="margin-top: clamp(32px, 3vw, 56px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 480px), 1fr)); gap: 40px 80px; align-items: center">
      <div style="aspect-ratio: 4 / 5; max-height: 760px; border-radius: 36px; overflow: hidden; background: {SAGE}">{img(k, n, "width: 100%; height: 100%; object-fit: cover; object-position: top")}</div>
      <div style="display: flex; flex-direction: column; gap: 26px">
        {eyebrow(r)}
        <h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 4.6vw, 88px); line-height: .98; letter-spacing: -.045em">{P["first"]} {em(P["patr"])}</h1>
        <p style="font-size: 19px; line-height: 1.6; color: {MUTED}">{P["lead"]}</p>
        <div class="g2m" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 180px), 1fr)); gap: 10px">{st}</div>
        {f'<div style="display: flex; flex-wrap: wrap; gap: 8px">{chips_}</div>' if P["chips"] else ""}
        {ctas("Записатися до лікаря")}
      </div>
    </div>
  </div>
</section>'''
    edu = P['edu']
    eh = ''.join(f'<li class="sr" style="display: grid; grid-template-columns: 120px minmax(0, 1fr); gap: 24px; padding: 22px 0; border-top: 1px solid {LINE}"><span style="{FD}; font-size: 22px; color: {GREEN}">{y}</span><span style="font-size: 17px; line-height: 1.55">{tt}</span></li>' for y, tt in edu)
    hh = ''.join(f'<a href="{h}" class="ml" style="display: flex; align-items: center; gap: 16px; padding: 14px; border-radius: 20px; background: {PAPER}; color: {INK}"><span class="mi" style="width: 60px; height: 60px; flex: none; border-radius: 18px; background: {SAGE}; display: grid; place-items: center">{dicon(ic, 38)}</span><span style="font-size: 17px; font-weight: 600">{tt}</span></a>' for ic, tt, h in [(x[0], x[1], x[2] if len(x) > 2 else "#") for x in P["helps"]])
    H2 = f'{FD}; font-weight: 500; font-size: clamp(32px, 3vw, 56px); line-height: 1.05; letter-spacing: -.035em'
    about = ''.join(f'<p style="font-size: 18px; line-height: 1.65">{x}</p>' for x in P['about'])
    if about:
        left = (f'{eyebrow("Про спеціаліста")}<h2 class="sr" style="{H2}">Досвід і {em("підхід")}</h2><div style="display: flex; flex-direction: column; gap: 16px">{about}</div>'
                + (f'<h3 style="{FD}; margin-top: 12px; font-size: 28px; font-weight: 500; letter-spacing: -.025em">Освіта</h3><ol style="border-bottom: 1px solid {LINE}">{eh}</ol>' if edu else ''))
    else:
        left = f'{eyebrow("Освіта")}<h2 class="sr" style="{H2}">Освіта і кваліфікація</h2><ol style="border-bottom: 1px solid {LINE}">{eh}</ol>' if edu else ''
    dl = DOC_DIPS.get(k) or []
    zg = f'data-zoom="dip-{k.lower()}"'
    dips = ''.join(f'<div class="card-up hv zm" style="aspect-ratio: 3 / 4; border-radius: 18px; overflow: hidden; background: #FFFFFF; box-shadow: 0 20px 40px -24px rgba(16,34,24,.4)">{img(d, f"Диплом / сертифікат — {n}", "width: 100%; height: 100%; object-fit: contain; padding: 12px", attrs=zg)}</div>' for d in dl)
    docs_sec = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Документи", f"Дипломи та {em('сертифікати')}")}
    <div class="sr g2m" style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr)); gap: 16px">{dips}</div>
  </div>
</section>''' if dl else ''
    arts = f'''<section style="background: {PAPER}; {SEC_I}">
  <div style="{WRAP}">
    {head("Публікації", f"Статті, які {em('написав або перевірив лікар')}", right=link_more("Усі статті"))}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{article_cards(ARTICLES[1:4])}</div>
  </div>
</section>''' if P['articles'] else ''
    body = f'''<section style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 56px 96px; align-items: start">
    {f'<div style="display: flex; flex-direction: column; gap: 24px">{left}</div>' if left else ''}
    <div style="display: flex; flex-direction: column; gap: 24px">
      {eyebrow("Напрями")}
      <h2 class="sr" style="{H2}">З чим допомагає</h2>
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 10px">{hh}</div>
    </div>
  </div>
</section>
{docs_sec}
{arts}'''
    others = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Команда", f"Інші {em('спеціалісти')}", right=link_more("Усі лікарі"))}
    <div style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: 16px">
      {''.join(f'<a href="#p-{x.lower()}" class="hv card-up" style="display: flex; align-items: center; gap: 20px; padding: 16px; border-radius: 28px; background: {PAPER}; color: {INK}"><span class="zm" style="width: 120px; height: 140px; flex: none; border-radius: 20px; background: {SAGE}">{img(x, DOCS[x][0], "width: 100%; height: 100%; object-fit: cover; object-position: top")}</span><span style="display: flex; flex-direction: column; gap: 6px"><span style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em; line-height: 1.15">{DOCS[x][0]}</span><span style="font-size: 14.5px; font-weight: 600; color: {GREEN_D}">{DOCS[x][1]}</span><span style="font-size: 14px; color: {MUTED}">{DOCS[x][2]}</span></span></a>' for x in DOC_ORDER if x != k)}
    </div>
  </div>
</section>'''
    return ['\n'.join([H(), hero, body, others, leadform(), footer()])]


# =====================================================================
# 6. BLOG LIST
# =====================================================================
def blog_page():
    rub = ['Усі', 'Алкогольна залежність', 'Наркотична залежність', 'Ігроманія', 'Близьким', 'Реабілітація', 'Наркологія']
    rubs = ''.join((f'<span style="display: inline-flex; align-items: center; height: 44px; padding: 0 18px; border-radius: 999px; background: {FOREST}; color: {IVORY}; font-size: 15px; font-weight: 600">{t}</span>' if i == 0 else chip(t, '#')) for i, t in enumerate(rub))
    hero = f'''<section aria-labelledby="page-title" style="padding-top: clamp(28px, 3vw, 48px); padding-bottom: clamp(28px, 2.6vw, 44px)">
  <div style="{WRAP}">
    {crumbs(['Головна', 'Блог'])}
    <div style="margin-top: clamp(32px, 3vw, 56px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 32px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 26px">{eyebrow("Блог")}<h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 5vw, 96px); line-height: .98; letter-spacing: -.045em">Блог про лікування {em("залежностей")}</h1></div>
      <div style="display: flex; flex-direction: column; gap: 18px">
        <p style="font-size: 19px; line-height: 1.6; color: {MUTED}">Статті лікарів і психологів центру для пацієнтів та їхніх рідних. Кожен матеріал перевіряє лікар.</p>
        <label style="display: flex; align-items: center; gap: 12px; height: 60px; padding: 0 22px; border-radius: 999px; background: {PAPER}; box-shadow: inset 0 0 0 1px {LINE}; color: {MUTED}">{icon("search", 20)}<input type="search" aria-label="Пошук по блогу" placeholder="Пошук статей" style="flex: 1; border: 0; background: transparent; font-size: 17px; color: {INK}; outline: none"></label>
      </div>
    </div>
    <div style="margin-top: 28px; display: flex; flex-wrap: wrap; gap: 8px">{rubs}</div>
  </div>
</section>'''
    k, cat, t, ex, rt = ARTICLES[0]
    featured = f'''<section style="padding-bottom: clamp(28px, 2.6vw, 44px)">
  <div style="{WRAP}">
    <article class="hv sr" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); border-radius: 36px; overflow: hidden; background: {FOREST}; color: {IVORY}">
      <a href="#" class="zm" style="display: block; min-height: 460px">{img(k, "", "width: 100%; height: 100%; object-fit: cover")}</a>
      <div style="display: flex; flex-direction: column; justify-content: center; gap: 22px; padding: clamp(32px, 4vw, 72px)">
        <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; font-size: 14px; color: rgba(243,239,230,.7)"><span style="display: inline-flex; align-items: center; height: 32px; padding: 0 12px; border-radius: 999px; background: {LIME}; color: {FOREST}; font-weight: 700">Головне</span>{cat} · {rt} читання</div>
        <h2 style="{FD}; font-size: clamp(32px, 3vw, 56px); font-weight: 500; letter-spacing: -.035em; line-height: 1.05"><a href="#" class="ul" style="color: {IVORY}">{t}</a></h2>
        <p style="font-size: 18px; line-height: 1.6; color: rgba(243,239,230,.8)">{ex}</p>
        <div style="display: flex; align-items: center; gap: 12px"><img src="{src("DOC2")}" alt="" style="width: 44px; height: 44px; border-radius: 50%; object-fit: cover; object-position: top"><span style="font-size: 14.5px; color: rgba(243,239,230,.8)">Автор: Магеря Б. О. · Перевірено: Ігнатченко А. В.</span></div>
      </div>
    </article>
  </div>
</section>'''
    grid = f'''<section style="padding-bottom: clamp(72px, 6vw, 112px)">
  <div style="{WRAP}">
    {article_cards(ARTICLES[1:7], 420, slider=False)}
    <nav aria-label="Сторінки блогу" style="margin-top: clamp(48px, 4vw, 72px); display: flex; justify-content: center; gap: 8px">
      {''.join((f'<span aria-current="page" style="width: 52px; height: 52px; border-radius: 50%; background: {FOREST}; color: {IVORY}; display: grid; place-items: center; font-weight: 600">{p}</span>' if p == '1' else f'<a href="#" class="chip" style="width: 52px; height: 52px; border-radius: 50%; border: 1px solid rgba(19,24,15,.2); color: {INK}; display: grid; place-items: center; font-weight: 600">{p}</a>') for p in ['1', '2', '3', '…', '8'])}
      <a href="#" aria-label="Наступна сторінка" class="btn" style="width: 52px; height: 52px; border-radius: 50%; background: {GREEN}; color: #fff; display: grid; place-items: center">{icon("arrowR", 20)}</a>
    </nav>
    {cta_strip("Прочитали і впізнали ситуацію?", "Консультація нарколога або психолога — безкоштовно й анонімно, цілодобово.", ic="chat")}
  </div>
</section>'''
    return ['\n'.join([H(), hero, featured, grid, footer()])]


# =====================================================================
# 7. ARTICLE
# =====================================================================
def article_page():
    toc = ['Перші ознаки проблеми', 'Коли потрібен нарколог', 'Як почати розмову', 'Чого не варто робити', 'Коли телефонувати 103']
    tl = ''.join(f'<li><a href="#" class="ml" style="display: flex; gap: 12px; padding: 10px 12px; border-radius: 12px; color: {INK}; font-size: 15.5px"><span style="color: {GREEN}; {FD}">{i + 1:02d}</span>{t}</a></li>' for i, t in enumerate(toc))
    P = f'font-size: 19px; line-height: 1.75; color: #2A3026'
    H2s = f'{FD}; font-size: clamp(28px, 2.2vw, 40px); font-weight: 500; letter-spacing: -.03em; line-height: 1.1; margin-top: 24px'
    signs = ['П’є частіше і більше, ніж раніше, і не може зупинитися', 'Приховує вживання, бреше, де був і скільки випив', 'Зранку «лікується» алкоголем, щоб прийти до тями', 'Проблеми на роботі, з грошима, з близькими', 'Тремор, безсоння, тривога, коли не п’є', 'Обіцяє кинути, але зриви повторюються']
    li = ''.join(f'<li style="display: flex; gap: 14px; padding: 14px 0; border-top: 1px solid {LINE}; {P}"><span style="width: 28px; height: 28px; flex: none; margin-top: 4px; border-radius: 50%; background: {SAGE}; color: {GREEN_D}; display: grid; place-items: center">{icon("check", 15, 2)}</span>{s}</li>' for s in signs)
    article = f'''<section aria-labelledby="page-title" style="padding-top: clamp(28px, 3vw, 48px); padding-bottom: clamp(40px, 4vw, 64px)">
  <div style="{WRAP}">
    {crumbs(['Головна', 'Блог', 'Близьким', 'Як зрозуміти, що близькій людині потрібен нарколог'])}
    <div style="margin-top: clamp(32px, 3vw, 56px); max-width: 1240px; display: flex; flex-direction: column; gap: 26px">
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; font-size: 14.5px; color: {MUTED}"><span style="display: inline-flex; align-items: center; height: 34px; padding: 0 14px; border-radius: 999px; background: {SAGE}; color: {GREEN_D}; font-weight: 600">Близьким</span>6 хв читання</div>
      <h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.045em; text-wrap: balance">Як зрозуміти, що близькій людині {em("потрібен нарколог")}</h1>
      <p style="font-size: clamp(19px, 1.4vw, 23px); line-height: 1.6; color: {MUTED}; max-width: 900px">Ознаки, на які варто звернути увагу, як почати розмову без скандалу і що робити, якщо людина відмовляється від допомоги.</p>
      {byline(('DOC2', 'Магеря Богдан', 'педагог-психолог'), ('DOC1', 'Ігнатченко Антон', 'лікар-нарколог'))}
    </div>
    <div style="margin-top: clamp(36px, 3vw, 56px); height: clamp(340px, 34vw, 620px); border-radius: 36px; overflow: hidden">{img("HOMEVISIT", "Лікар розмовляє з родиною пацієнта", "width: 100%; height: 100%; object-fit: cover")}</div>
  </div>
</section>
<section style="padding-bottom: clamp(72px, 6vw, 112px)">
  <div style="{WRAP}; display: flex; flex-wrap: wrap; gap: 40px 96px">
    <aside class="stk" style="flex: 1 1 320px; max-width: 420px; align-self: flex-start; position: sticky; top: 130px; display: flex; flex-direction: column; gap: 16px">
      <nav aria-label="Зміст статті" style="padding: 24px; border-radius: 26px; background: {PAPER}"><p style="font-size: 13px; font-weight: 600; letter-spacing: .16em; text-transform: uppercase; color: {GREEN_D}; margin-bottom: 10px">Зміст</p><ol>{tl}</ol></nav>
      <div style="display: flex; flex-direction: column; gap: 14px; padding: 26px; border-radius: 26px; background: {FOREST}; color: {IVORY}">
        <span style="width: 60px; height: 60px; border-radius: 18px; background: rgba(243,239,230,.1); display: grid; place-items: center">{dicon("chat", 38)}</span>
        <p style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em; line-height: 1.2">Порадьтеся з психологом безкоштовно</p>
        <p style="font-size: 15px; line-height: 1.5; color: rgba(243,239,230,.78)">Анонімно, цілодобово, для пацієнта або рідних.</p>
        {btn("Отримати консультацію", "#consult", "lime", "s")}
      </div>
    </aside>
    <article style="flex: 999 1 640px; min-width: 0; max-width: 880px; display: flex; flex-direction: column; gap: 22px">
      <p style="{P}">Залежність рідко з’являється раптово. Зазвичай рідні помічають тривожні сигнали задовго до того, як людина сама визнає проблему. Чим раніше звернутися по допомогу, тим простіше і безпечніше лікування.</p>
      <h2 style="{H2s}">Перші ознаки проблеми</h2>
      <p style="{P}">Одна ознака ще не означає залежність. Але якщо ви бачите кілька з них одночасно і вони повторюються, варто порадитися з фахівцем:</p>
      <ul style="border-bottom: 1px solid {LINE}">{li}</ul>
      <h2 style="{H2s}">Коли потрібен нарколог</h2>
      <p style="{P}">Нарколог потрібен, якщо людина не може зупинитися сама, запої тривають кілька днів, з’являються тремор, безсоння і тривога без алкоголю. Лікар оцінить стан, проведе детокс і порадить, що робити далі — вдома, амбулаторно чи в стаціонарі.</p>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 20px 32px; padding: 30px; border-radius: 28px; background: {SAGE}">
        <span style="width: 72px; height: 72px; flex: none; border-radius: 22px; background: {PAPER}; display: grid; place-items: center">{dicon("phone24", 46)}</span>
        <div style="flex: 1 1 300px; display: flex; flex-direction: column; gap: 6px"><p style="{FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em">Не впевнені, чи вже час?</p><p style="font-size: 16px; color: {MUTED}">Опишіть ситуацію — нарколог безкоштовно і анонімно підкаже наступний крок.</p></div>
        {btn("Зателефонувати", PHONE1_TEL, "g", "s", "phone")}
      </div>
      <h2 style="{H2s}">Як почати розмову</h2>
      <p style="{P}">Обирайте момент, коли людина твереза і спокійна. Говоріть про свої почуття і конкретні ситуації, а не про «характер». Запропонуйте конкретний крок — наприклад, одну консультацію, яка ні до чого не зобов’язує.</p>
      <blockquote style="padding: 8px 0 8px 28px; box-shadow: inset 3px 0 0 {GREEN}; {FS}; font-size: clamp(26px, 2vw, 34px); line-height: 1.3; color: {INK}">«Я хвилююся за тебе і хочу, щоб ти просто поговорив із лікарем. Нічого більше».</blockquote>
      <h2 style="{H2s}">Чого не варто робити</h2>
      <p style="{P}">Не погрожуйте, не соромте і не влаштовуйте розмову, коли людина п’яна. Не ховайте алкоголь і не «лікуйте» таємно таблетками — це небезпечно. Лікування можливе лише за згодою, і психолог допоможе родині дійти до неї.</p>
      <h2 style="{H2s}">Коли телефонувати 103</h2>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 18px 28px; padding: 28px; border-radius: 28px; background: #FBE9E5; color: #5C1A10">
        <p style="flex: 1 1 360px; font-size: 18px; line-height: 1.6">Якщо людина без свідомості, у неї судоми, біль у грудях, марення чи галюцинації — не чекайте нарколога, викликайте швидку.</p>
        <a href="tel:103" class="btn" style="display: inline-flex; align-items: center; gap: 12px; height: 58px; padding: 0 26px; border-radius: 999px; background: #A3261A; color: #FFFFFF; font-weight: 700">{icon("phone", 18)}Подзвонити 103</a>
      </div>
      <div style="margin-top: 20px; display: flex; flex-wrap: wrap; align-items: center; gap: 20px; padding: 28px; border-radius: 28px; background: {PAPER}">
        <a href="#p-doc2" style="flex: none"><img src="{src("DOC2")}" alt="" style="display: block; width: 88px; height: 88px; border-radius: 50%; object-fit: cover; object-position: top"></a>
        <div style="flex: 1 1 320px; display: flex; flex-direction: column; gap: 6px"><span style="font-size: 13.5px; color: {MUTED}">Автор статті</span><a href="#p-doctor" class="ul" style="align-self: flex-start; {FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em; color: {INK}">Магеря Богдан Олегович</a><span style="font-size: 15.5px; color: {MUTED}">Завідувач відділення, педагог-психолог. 15 років працює із залежними та їхніми родинами.</span></div>
        <a href="#p-doc2" class="lnk" style="display: inline-flex; align-items: center; gap: 8px; font-weight: 600; color: {INK}">Профіль<span class="ar" style="color: {GREEN}">{icon("arrowR", 16)}</span></a>
      </div>
    </article>
  </div>
</section>'''
    faq = faq_block([
        ('Чи можна лікувати людину без її згоди?', 'Ні. Лікування можливе лише за згодою пацієнта. Психолог допоможе родині мотивувати людину без тиску.'),
        ('Куди звернутися, якщо людина відмовляється?', 'Почніть із консультації для себе: психолог підкаже, як говорити і що робити далі.'),
        ('Чи анонімна консультація для рідних?', 'Так, консультація анонімна і безкоштовна по телефону.'),
    ], 'Часті <span style="' + FS + '; font-size: 1.14em; color: ' + GREEN + '">запитання</span>', 'FAQ', PAPER)
    related = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Читайте також", f"Схожі {em('статті')}", right=link_more("Усі статті"))}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{article_cards([ARTICLES[5], ARTICLES[3], ARTICLES[2]])}</div>
  </div>
</section>'''
    return ['\n'.join([H(), article, faq, related, footer()])]


# =====================================================================
# 8. CONTACTS
# =====================================================================
def contacts_page():
    def card(ic, label, val, dark=False):
        bg = FOREST if dark else PAPER
        fg = IVORY if dark else INK
        mut = 'rgba(243,239,230,.7)' if dark else MUTED
        return (f'<article class="card-up sr" style="display: flex; flex-direction: column; gap: 22px; padding: 30px; border-radius: 30px; background: {bg}; color: {fg}">'
                f'<span style="width: 72px; height: 72px; border-radius: 22px; background: {"rgba(243,239,230,.1)" if dark else SAGE}; display: grid; place-items: center">{dicon(ic, 46)}</span>'
                f'<div style="display: flex; flex-direction: column; gap: 8px"><span style="font-size: 14px; color: {mut}">{label}</span>{val}</div></article>')
    big = f'{FD}; font-size: clamp(24px, 1.8vw, 30px); font-weight: 500; letter-spacing: -.02em'
    cards = ''.join([
        card('phone24', 'Телефон, цілодобово', f'<a href="{PHONE1_TEL}" style="{big}; color: {IVORY}">{PHONE1}</a>', True),
        card('pin', 'Адреса', f'<span style="{big}">м. Київ, вул. Григорія Гуляницького, 29б</span><a href="{ROUTE_URL}" target="_blank" rel="noopener" class="lnk" style="margin-top: 6px; display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; color: {GREEN_D}">Прокласти маршрут<span class="ar">{icon("arrow", 16)}</span></a>'),
        card('review', 'Email', f'<a href="mailto:{EMAIL}" style="{big}; color: {INK}">{EMAIL}</a>'),
        card('clipboard', 'Графік', f'<span style="{big}">Цілодобово, без вихідних</span>'),
    ])
    hero = f'''<section aria-labelledby="page-title" style="padding-top: clamp(28px, 3vw, 48px); {PAD_B}">
  <div style="{WRAP}">
    {crumbs(['Головна', 'Контакти'])}
    <div style="margin-top: clamp(32px, 3vw, 56px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 32px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 26px">{eyebrow("Контакти")}<h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 5vw, 96px); line-height: .98; letter-spacing: -.045em">Контакти центру {em("RECOVERY")}</h1></div>
      <div style="display: flex; flex-direction: column; gap: 22px"><p style="font-size: 19px; line-height: 1.6; color: {MUTED}">Телефонуйте або пишіть у месенджери в будь-який час. Розмова анонімна і ні до чого не зобов’язує.</p><div style="display: flex; align-items: center; gap: 16px"><span style="font-size: 15px; color: {MUTED}">Месенджери:</span>{messengers(False, 46)}</div></div>
    </div>
    <div class="g4c" style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: 16px">{cards}</div>
  </div>
</section>'''
    route = [('pin', 'Як доїхати', '[Опис маршруту: найближче метро, зупинки транспорту, орієнтири]'),
             ('house', 'Паркування', '[Чи є паркування біля центру]'),
             ('homevisit', 'Трансфер', 'Можемо організувати транспортування пацієнта до центру — уточнюйте під час дзвінка.')]
    mapsec = f'''<section style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}">
    {head("На карті", f"Як нас {em('знайти')}")}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{map_block("clamp(420px, 34vw, 620px)")}</div>
    <div style="margin-top: 16px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 380px), 1fr)); gap: 16px">
      {''.join(f'<div style="display: flex; gap: 18px; padding: 26px; border-radius: 26px; background: {IVORY}"><span style="width: 60px; height: 60px; flex: none; border-radius: 18px; background: {SAGE}; display: grid; place-items: center">{dicon(ic, 38)}</span><div style="display: flex; flex-direction: column; gap: 6px"><h3 style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em">{t}</h3><p style="font-size: 16px; line-height: 1.55; color: {MUTED}">{d}</p></div></div>' for ic, t, d in route)}
    </div>
  </div>
</section>'''
    req = f'''<section style="background: {PAPER}; {SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 32px 96px">
    <div style="display: flex; flex-direction: column; gap: 22px">{eyebrow("Реквізити")}<h2 class="sr" style="{FD}; font-weight: 500; font-size: clamp(32px, 3vw, 56px); line-height: 1.05; letter-spacing: -.035em">Юридична інформація</h2></div>
    <dl style="display: flex; flex-direction: column">{''.join(f'<div class="dl-row" style="display: grid; grid-template-columns: minmax(0, 220px) minmax(0, 1fr); gap: 6px 16px; padding: 18px 0; border-top: 1px solid {LINE}"><dt style="font-size: 15px; color: {MUTED}">{k}</dt><dd style="font-size: 17px; font-weight: 500">{v}</dd></div>' for k, v in [("Юридична особа", "ТОВ «Рікавері»"), ("Код ЄДРПОУ", "40202709"), ("Ліцензія", 'МОЗ України № 1285 від 17.07.2023 <button type="button" data-zoom-open="license" class="lnk" style="margin-left: 8px; padding: 0; border: 0; background: none; font: inherit; font-size: 15px; font-weight: 600; color: ' + GREEN_D + '; cursor: zoom-in">переглянути</button>'), ("Спеціальності за ліцензією", "наркологія, психіатрія, психотерапія, організація і управління охороною здоров’я; сестринська справа"), ("Юридична адреса", "03118, м. Київ, вул. Козацька, 88"), ("Адреса провадження", "м. Київ, вул. Григорія Гуляницького, 29б")])}</dl>
  </div>
</section>'''
    return ['\n'.join([H(), hero, mapsec, leadform(), req, footer()])]


# =====================================================================
# 9. ABOUT / CONDITIONS
# =====================================================================
def about_page():
    hero = f'''<section aria-labelledby="page-title" style="padding-top: clamp(28px, 3vw, 48px); {PAD_B}">
  <div style="{WRAP}">
    {crumbs(['Головна', 'Про центр'])}
    <div style="margin-top: clamp(32px, 3vw, 56px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 32px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 26px">{eyebrow("Про центр")}<h1 id="page-title" style="{FD}; font-weight: 500; font-size: clamp(44px, 5vw, 96px); line-height: .98; letter-spacing: -.045em">Центр, де лікують {em("без осуду")}</h1></div>
      <div style="display: flex; flex-direction: column; gap: 24px"><p style="font-size: 19px; line-height: 1.6; color: {MUTED}">RECOVERY — приватний наркологічний і реабілітаційний центр у Києві. Ми допомагаємо людям із залежністю та їхнім родинам: вдома, амбулаторно і в стаціонарі в окремому будинку з садом.</p>{ctas()}</div>
    </div>
    <div class="sr-clip" style="margin-top: clamp(48px, 4vw, 72px); position: relative; height: clamp(420px, 40vw, 760px); border-radius: 36px; overflow: hidden">{img("HOUSE_EVE", "Будинок центру RECOVERY ввечері", "width: 100%; height: 100%; object-fit: cover")}</div>
    <div class="hero-stats" style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 160px), 1fr)); gap: 32px 24px">
      {''.join(f'<div style="display: flex; flex-direction: column; gap: 12px; padding-top: 24px; border-top: 1px solid {LINE}"><p style="{FD}; font-size: clamp(52px, 4.6vw, 88px); font-weight: 400; line-height: .9; letter-spacing: -.05em">{n}</p><p style="font-size: 16px; color: {MUTED}">{t}</p></div>' for n, t in [("24/7", "На зв’язку і виїзд по Києву"), ("3", "Формати: вдома, амбулаторно, стаціонар"), ("4", "Спеціалісти в команді"), ("25", "Років — найбільший стаж лікаря")])}
    </div>
  </div>
</section>'''
    prin = [('heart', 'Без осуду', 'Залежність — хвороба. Говоримо спокійно і з повагою.'), ('eye', 'Анонімно', 'Лікарська таємниця для пацієнта і родини.'),
            ('group', 'Командою', 'Нарколог, невролог і психологи ведуть пацієнта разом.'), ('path', 'Надовго', 'Підтримка після курсу і профілактика зриву.')]
    principles = f'''<section style="background: {SAGE}; {SEC_I}">
  <div style="{WRAP}">
    {head("Принципи", f"На чому тримається {em('наша робота')}")}
    <div class="hg-4" style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 360px), 1fr)); gap: 1px; background: rgba(19,24,15,.16); border: 1px solid rgba(19,24,15,.16); border-radius: 32px; overflow: hidden">
      {''.join(f'<article class="wb" style="display: flex; flex-direction: column; gap: 22px; padding: 36px; background: {SAGE}"><span class="wi" style="width: 84px; height: 84px; border-radius: 26px; background: {PAPER}; display: grid; place-items: center">{dicon(ic, 52)}</span><h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em">{t}</h3><p style="font-size: 16px; line-height: 1.55; color: {MUTED}">{d}</p></article>' for ic, t, d in prin)}
    </div>
  </div>
</section>'''
    feats = ['Цілодобовий медичний нагляд', 'Затишні кімнати', 'Збалансоване харчування', 'Сад і тераса', 'Групові та індивідуальні заняття', 'Тиша і приватність']
    cond = f'''<section style="{SEC_I}">
  <div style="{WRAP}">
    {head("Умови проживання", f"Будинок, у якому {em('хочеться одужувати')}", right=link_more("Уся фотогалерея"))}
    <div style="margin-top: clamp(40px, 4vw, 64px)">{gallery_bento([("ROOM", "Двомісна палата"), ("DETOX", "Процедурний кабінет"), ("DINING", "Їдальня"), ("TERRACE", "Зона відпочинку"), ("GROUP", "Зал для групових занять"), ("OFFICE", "Кабінет лікаря")])}</div>
    <div style="margin-top: 16px">{gallery_bento([("ROOM2", "Палата"), ("HALL", "Хол"), ("ROOM3", "Палата"), ("BATH", "Санвузол із душем"), ("PROC2", "Процедурний кабінет"), ("DINING2", "Їдальня")])}</div>
    <ul class="sr" style="margin-top: 28px; display: flex; flex-wrap: wrap; gap: 10px">{''.join(f'<li style="display: inline-flex; align-items: center; gap: 10px; height: 46px; padding: 0 18px 0 8px; border-radius: 999px; background: {PAPER}; font-size: 15.5px; font-weight: 500"><span style="width: 30px; height: 30px; border-radius: 50%; background: {SAGE}; color: {GREEN_D}; display: grid; place-items: center">{icon("check", 15, 2)}</span>{f}</li>' for f in feats)}</ul>
    {cta_strip("Хочете побачити центр наживо?", "Домовтеся про візит — покажемо будинок, кімнати і познайомимо з лікарем.", ic="house", btn_label="Домовитися про візит")}
  </div>
</section>'''
    team = f'''<section style="background: {PAPER}; {SEC_I}">
  <div style="{WRAP}">
    {head("Команда", f"Лікарі та {em('психологи')}", right=link_more("Усі спеціалісти"))}
    <div class="team6" style="margin-top: clamp(40px, 4vw, 64px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr)); gap: 16px">
      {''.join(f'<a href="#p-{k.lower()}" class="hv" style="display: flex; flex-direction: column; gap: 16px; color: {INK}"><span class="zm" style="display: block; aspect-ratio: 4 / 5; border-radius: 28px; background: {SAGE}">{img(k, DOCS[k][0], "width: 100%; height: 100%; object-fit: cover; object-position: top")}</span><span style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em; line-height: 1.15">{DOCS[k][0]}</span><span style="font-size: 14.5px; font-weight: 600; color: {GREEN_D}">{DOCS[k][1]}</span></a>' for k in DOC_ORDER)}
    </div>
  </div>
</section>'''
    lic = f'''<section style="{SEC_I}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 40px 96px; align-items: center">
    <div style="display: flex; flex-direction: column; gap: 22px">{eyebrow("Документи")}<h2 class="sr" style="{FD}; font-weight: 500; font-size: clamp(32px, 3vw, 56px); line-height: 1.05; letter-spacing: -.035em">Ліцензія {em("МОЗ України")}</h2><p style="font-size: 18px; line-height: 1.6; color: {MUTED}">ТОВ «Рікавері» провадить медичну практику на підставі наказу МОЗ України № 1285 від 17.07.2023 «Про ліцензування медичної практики». Спеціальності: наркологія, психіатрія, психотерапія, організація і управління охороною здоров’я; сестринська справа.</p><p style="font-size: 18px; line-height: 1.6; color: {MUTED}">Дипломи і сертифікати кожного спеціаліста — на сторінках лікарів.</p></div>
    <div class="bslide bs-cert" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr)); gap: 14px">
      {''.join(f'<div class="hv zm" style="aspect-ratio: 3 / 4; border-radius: 18px; overflow: hidden; background: #fff; box-shadow: 0 20px 40px -24px rgba(16,34,24,.4)">{img(k, f"Ліцензія МОЗ України № 1285 від 17.07.2023 — с. {p}", "width: 100%; height: 100%; object-fit: contain; padding: 10px", attrs='data-zoom="license"')}</div>' for k, p in (("LIC1", 1), ("LIC2", 2)))}
    </div>
  </div>
</section>'''
    p1 = '\n'.join([H(), hero, principles, cond])
    p2 = '\n'.join([team, lic, reviews_sec(), final_cta(), footer()])
    return [p1, p2]


TEMPLATES = [
    ('T1service', 'Послуга — «Виведення з запою вдома»', service_page),
    ('T2hub', 'Розділ — «Наркологічний стаціонар»', hub_page),
    ('T3prices', 'Ціни', prices_page),
    ('T4doctors', 'Лікарі — список', doctors_page),
    ('T5doctor', 'Профіль лікаря', doctor_page),
    ('T6blog', 'Блог — список статей', blog_page),
    ('T7article', 'Стаття блогу', article_page),
    ('T8contacts', 'Контакти', contacts_page),
    ('T9about', 'Про центр і умови проживання', about_page),
]
