# -*- coding: utf-8 -*-
# Google-style reviews, mid-page lead form and CTA strips.
from common import *
from dicons import dicon

G_STAR = '#FBBC04'
G_TEXT = '#202124'
G_GREY = '#5F6368'
G_LINE = '#DADCE0'


def stars(size=18, n=5):
    return ''.join(
        f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" style="flex: none"><path fill="{G_STAR}" d="M12 2.8l2.8 6 6.5.7-4.9 4.4 1.4 6.4L12 17l-5.8 3.3 1.4-6.4-4.9-4.4 6.5-.7z"/></svg>'
        for _ in range(n))


def cta_strip(title, sub, dark=False, btn_label='⟪Безкоштовна консультація‖Бесплатная консультация⟫', ic='phone24'):
    if dark:
        bg, fg, mut, tile, kind = 'rgba(243,239,230,.07)', IVORY, 'rgba(243,239,230,.74)', 'rgba(243,239,230,.1)', 'lime'
        ring = 'inset 0 0 0 1px rgba(243,239,230,.14)'
    else:
        bg, fg, mut, tile, kind = PAPER, INK, MUTED, SAGE, 'g'
        ring = 'inset 0 0 0 1px rgba(19,24,15,.08)'
    return f'''<div class="sr cta-strip" style="margin-top: clamp(32px, 3vw, 48px); display: flex; flex-wrap: wrap; align-items: center; gap: 24px 40px; padding: clamp(22px, 2vw, 32px) clamp(22px, 2.4vw, 40px); border-radius: 30px; background: {bg}; box-shadow: {ring}; color: {fg}">
      <span class="hide-s" style="width: 76px; height: 76px; flex: none; border-radius: 24px; background: {tile}; color: {fg}; display: grid; place-items: center">{dicon(ic, 46)}</span>
      <div style="flex: 1 1 380px; display: flex; flex-direction: column; gap: 6px">
        <p style="{FD}; font-size: clamp(22px, 1.7vw, 30px); font-weight: 500; letter-spacing: -.025em; line-height: 1.15">{title}</p>
        <p style="font-size: 16px; line-height: 1.5; color: {mut}">{sub}</p>
      </div>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 26px">
        {btn(btn_label, "#consult", kind)}
        {phone_link(dark, 19)}
      </div>
    </div>'''


# ---------------- GOOGLE-STYLE REVIEWS ----------------
G_REVIEWS = [
    ('⟪Олена К.‖Елена К.⟫', 'О', '#1967D2', '⟪Місцевий експерт · 24 відгуки‖Местный эксперт · 24 отзыва⟫', '⟪2 тижні тому‖2 недели назад⟫',
     '⟪Чоловік пив два тижні поспіль, ми не знали, що робити. Лікар приїхав уночі, все пояснив спокійно й без осуду. Через місяць програми — зовсім інша людина.‖Муж пил две недели подряд, мы не знали, что делать. Врач приехал ночью, всё объяснил спокойно и без осуждения. Через месяц программы — совсем другой человек.⟫',
     '⟪Дякуємо, що довірили нам найважливіше. Бажаємо вашій родині сил і тверезих днів!‖Спасибо, что доверили нам самое важное. Желаем вашей семье сил и трезвых дней!⟫'),
    ('⟪Андрій‖Андрей⟫', 'А', '#0B8043', '⟪3 відгуки‖3 отзыва⟫', '⟪місяць тому‖месяц назад⟫',
     '⟪Найбільше боявся, що про лікування дізнаються на роботі. Тут усе анонімно, а психолог допоміг зрозуміти, чому я взагалі почав пити.‖Больше всего боялся, что о лечении узнают на работе. Здесь всё анонимно, а психолог помог понять, почему я вообще начал пить.⟫',
     ''),
    ('⟪Дмитро‖Дмитрий⟫', 'Д', '#7B5EA7', '⟪1 відгук‖1 отзыв⟫', '⟪3 місяці тому‖3 месяца назад⟫',
     '⟪Ставки забрали в мене гроші й сім’ю. Групи та особиста терапія повернули контроль. Уже пів року без ігор.‖Ставки забрали у меня деньги и семью. Группы и личная терапия вернули контроль. Уже полгода без игр.⟫',
     '⟪Дякуємо за відгук! Ми завжди на зв’язку, якщо знадобиться підтримка.‖Спасибо за отзыв! Мы всегда на связи, если понадобится поддержка.⟫'),
    ('⟪Ірина‖Ирина⟫', 'І', '#B06000', '⟪6 відгуків‖6 отзывов⟫', '⟪5 місяців тому‖5 месяцев назад⟫',
     '⟪Боялася стаціонару, уявляла лікарню. А тут будинок, сад, тиша і люди, які щодня питали, як я почуваюся.‖Боялась стационара, представляла больницу. А здесь дом, сад, тишина и люди, которые каждый день спрашивали, как я себя чувствую.⟫',
     ''),
    ('⟪Наталія М.‖Наталья М.⟫', 'Н', '#C5221F', '⟪2 відгуки‖2 отзыва⟫', '⟪тиждень тому‖неделю назад⟫',
     '⟪Син відмовлявся від будь-якої допомоги. Психолог спочатку працював зі мною — і через три тижні син сам погодився на лікування.‖Сын отказывался от любой помощи. Психолог сначала работал со мной — и через три недели сын сам согласился на лечение.⟫',
     ''),
]


def reviews():
    cards = ''
    for name, ini, col, meta, when, text, reply in G_REVIEWS:
        cards += f'''<figure style="flex: none; width: clamp(300px, 26vw, 470px); display: flex; flex-direction: column; gap: 16px; padding: 26px 26px 28px; border-radius: 20px; background: #FFFFFF; border: 1px solid {G_LINE}; color: {G_TEXT}; {FB}">
        <figcaption style="display: flex; align-items: center; gap: 14px">
          <span aria-hidden="true" style="width: 46px; height: 46px; flex: none; border-radius: 50%; background: {col}; color: #FFFFFF; display: grid; place-items: center; font-size: 20px; font-weight: 600">{ini}</span>
          <span style="display: flex; flex-direction: column; gap: 2px; min-width: 0; flex: 1">
            <span style="font-size: 16px; font-weight: 600">{name}</span>
            <span style="font-size: 13px; color: {G_GREY}">{meta}</span>
          </span>
          <span data-picture-slot="contain" style="width: 26px; height: 26px; flex: none; border-radius: 50%; background: #F1F3F4; color: {G_GREY}; display: grid; place-items: center; font-size: 12px; font-weight: 700">G</span>
        </figcaption>
        <div style="display: flex; align-items: center; gap: 10px">
          <span role="img" aria-label="⟪Оцінка 5 з 5‖Оценка 5 из 5⟫" style="display: inline-flex; gap: 1px">{stars(18)}</span>
          <span style="font-size: 13.5px; color: {G_GREY}">{when}</span>
        </div>
        <blockquote style="font-size: 16px; line-height: 1.6; color: {G_TEXT}">{text}</blockquote>
      </figure>'''
    summary = f'''<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 18px 28px; padding: 20px 26px; border-radius: 24px; background: #FFFFFF; color: {G_TEXT}; {FB}">
          <div style="display: flex; align-items: center; gap: 14px">
            <span data-picture-slot="contain" style="width: 96px; height: 34px; border-radius: 8px; background: #F1F3F4; color: {G_GREY}; display: grid; place-items: center; font-size: 12px; font-weight: 600">⟪Лого Google‖Лого Google⟫</span>
            <span style="display: flex; flex-direction: column; gap: 2px">
              <span style="display: inline-flex; align-items: center; gap: 10px"><span style="font-size: 30px; font-weight: 600; letter-spacing: -.02em">[4,9]</span><span style="display: inline-flex; gap: 1px">{stars(20)}</span></span>
              <span style="font-size: 13.5px; color: {G_GREY}">⟪На основі [__] відгуків‖На основе [__] отзывов⟫</span>
            </span>
          </div>
          <a href="#" class="btn" style="display: inline-flex; align-items: center; height: 44px; padding: 0 20px; border-radius: 999px; background: #1A73E8; color: #FFFFFF; font-size: 15px; font-weight: 600">⟪Написати відгук‖Написать отзыв⟫</a>
        </div>'''
    return f'''<section id="reviews" aria-labelledby="reviews-title" style="background: {FOREST}; color: {IVORY}; {SEC}; overflow: hidden; border-radius: clamp(28px, 3vw, 48px)">
  <div style="{WRAP}">
    <div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 36px 60px">
      <div style="display: flex; flex-direction: column; gap: 28px; max-width: 1000px">
        {eyebrow("⟪Відгуки в Google‖Отзывы в Google⟫", True)}
        <h2 id="reviews-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {IVORY}; text-wrap: balance">⟪Історії людей, які‖Истории людей, которые⟫ {em("⟪повернулися до життя‖вернулись к жизни⟫", True)}</h2>
      </div>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px">
        <div style="display: flex; gap: 10px">
          <button type="button" onClick="{{{{revPrev}}}}" aria-label="⟪Попередній відгук‖Предыдущий отзыв⟫" class="btn" style="width: 60px; height: 60px; border-radius: 50%; border: 1px solid rgba(243,239,230,.3); background: transparent; color: {IVORY}; display: grid; place-items: center">{icon("arrowL", 22)}</button>
          <button type="button" onClick="{{{{revNext}}}}" aria-label="⟪Наступний відгук‖Следующий отзыв⟫" class="btn" style="width: 60px; height: 60px; border-radius: 50%; border: 0; background: {LIME}; color: {FOREST}; display: grid; place-items: center">{icon("arrowR", 22)}</button>
        </div>
      </div>
    </div>
  </div>
  <div ref="{{{{revRef}}}}" class="hs sr" style="margin-top: clamp(48px, 5vw, 72px); display: flex; align-items: stretch; gap: 16px; overflow-x: auto; padding-left: max(clamp(20px, 4vw, 64px), calc((100% - 1800px) / 2 + 64px)); padding-right: clamp(20px, 4vw, 64px); scroll-padding-left: max(clamp(20px, 4vw, 64px), calc((100% - 1800px) / 2 + 64px))">{cards}</div>
  <div style="{WRAP}">
    <div style="margin-top: 24px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px 24px">
      <a href="#" class="lnk lnk-all on-dark" style="display: inline-flex; align-items: center; gap: 10px; font-weight: 600; color: {LIME}">⟪Усі відгуки на Google Картах‖Все отзывы на Google Картах⟫<span class="ar">{icon("arrowR", 18)}</span></a>
      <p style="font-size: 14px; color: rgba(243,239,230,.62)">⟪Тексти в макеті — приклади. На сайті — віджет зі справжніми відгуками з Google.‖Тексты в макете — примеры. На сайте — виджет с настоящими отзывами из Google.⟫</p>
    </div>
    {cta_strip("⟪Ваша історія теж може змінитися‖Ваша история тоже может измениться⟫", "⟪Почніть із безкоштовної анонімної консультації — нарколог на зв’язку цілодобово.‖Начните с бесплатной анонимной консультации — нарколог на связи круглосуточно.⟫", True, ic="heart")}
  </div>
</section>'''


# ---------------- OPEN LEAD FORM (mid-page) ----------------
def leadform():
    pts = [('eye', '⟪Анонімно — без імені, якщо не хочете‖Анонимно — без имени, если не хотите⟫'),
           ('shield', '⟪Безкоштовно і ні до чого не зобов’язує‖Бесплатно и ни к чему не обязывает⟫'),
           ('phone24', '⟪Цілодобово, навіть уночі та у вихідні‖Круглосуточно, даже ночью и в выходные⟫'),
           ('family', '⟪Для пацієнта або для рідних‖Для пациента или для родных⟫')]
    li = ''.join(f'<li style="display: flex; align-items: center; gap: 16px"><span style="width: 52px; height: 52px; flex: none; border-radius: 16px; background: rgba(243,239,230,.08); color: {IVORY}; display: grid; place-items: center">{dicon(ic, 32)}</span><span style="font-size: 17px; line-height: 1.45; color: rgba(243,239,230,.9)">{t}</span></li>' for ic, t in pts)
    avatars = ''.join(
        f'<img src="{src(k)}" alt="" style="width: 50px; height: 50px; border-radius: 50%; object-fit: cover; object-position: top; border: 3px solid {FOREST}; margin-left: {"0" if i == 0 else "-14px"}">'
        for i, k in enumerate(('DOC1', 'DOC2', 'DOC3', 'DOC4')))
    field = f'width: 100%; height: 62px; padding: 0 20px; border-radius: 18px; border: 1px solid rgba(19,24,15,.18); background: #FFFFFF; color: {INK}; font-size: 17px'
    lab = f'font-size: 14px; font-weight: 600; color: {INK}'
    opts = ''.join(f'<option>{o}</option>' for o in (
        '⟪Запій / виведення з запою‖Запой / вывод из запоя⟫', '⟪Алкоголізм‖Алкоголизм⟫', '⟪Наркоманія‖Наркомания⟫',
        '⟪Ігроманія‖Игромания⟫', '⟪Потрібен стаціонар‖Нужен стационар⟫', '⟪Інше‖Другое⟫'))
    pill = (f'display: inline-flex; align-items: center; height: 48px; padding: 0 20px; border-radius: 999px; '
            f'border: 1px solid rgba(19,24,15,.2); background: #FFFFFF; color: {INK}; font-size: 15.5px; font-weight: 600; cursor: pointer; position: relative')
    return f'''<section id="consult" aria-labelledby="consult-title" style="{SEC}">
  <div class="lf-wrap" style="{WRAP}">
    <div class="sr lf-box" style="position: relative; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); border-radius: clamp(28px, 3vw, 44px); overflow: hidden; box-shadow: 0 60px 120px -60px rgba(16,34,24,.45)">
      <div class="lf-pane" style="display: flex; flex-direction: column; gap: 32px; padding: clamp(32px, 4vw, 72px); background: {FOREST}; color: {IVORY}">
        {eyebrow("⟪Безкоштовна консультація‖Бесплатная консультация⟫", True)}
        <h2 id="consult-title" style="{FD}; font-weight: 500; font-size: clamp(36px, 3.6vw, 68px); line-height: 1.02; letter-spacing: -.035em; text-wrap: balance">⟪Порадьтеся з наркологом —‖Посоветуйтесь с наркологом —⟫ {em("⟪це безкоштовно‖это бесплатно⟫", True)}</h2>
        <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: rgba(243,239,230,.76); max-width: 560px">⟪Залиште номер — лікар передзвонить, вислухає без осуду, оцінить ситуацію і підкаже безпечний наступний крок.‖Оставьте номер — врач перезвонит, выслушает без осуждения, оценит ситуацию и подскажет безопасный следующий шаг.⟫</p>
        <ul style="display: flex; flex-direction: column; gap: 14px">{li}</ul>
        <div class="lf-who" style="margin-top: auto; display: flex; align-items: center; gap: 16px; padding-top: 24px; border-top: 1px solid rgba(243,239,230,.14)">
          <div style="display: flex; flex: none">{avatars}</div>
          <p style="font-size: 15px; line-height: 1.45; color: rgba(243,239,230,.8)">⟪Відповідає черговий лікар-нарколог або психолог центру‖Отвечает дежурный врач-нарколог или психолог центра⟫</p>
        </div>
      </div>
      <form class="lf-pane" aria-labelledby="consult-form-title" style="display: flex; flex-direction: column; gap: 22px; padding: clamp(32px, 4vw, 72px); background: {PAPER}; color: {INK}">
        <h3 id="consult-form-title" style="{FD}; font-size: clamp(28px, 2.2vw, 40px); font-weight: 500; letter-spacing: -.03em; line-height: 1.05">⟪Залиште заявку‖Оставьте заявку⟫</h3>
        <fieldset style="border: 0; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 10px">
          <legend style="{lab}; padding: 0; margin-bottom: 10px">⟪Кому потрібна допомога?‖Кому нужна помощь?⟫</legend>
          <div style="display: flex; flex-wrap: wrap; gap: 8px">
            <label class="pill" style="{pill}"><input type="radio" name="who" checked>⟪Мені‖Мне⟫</label>
            <label class="pill" style="{pill}"><input type="radio" name="who">⟪Близькій людині‖Близкому человеку⟫</label>
          </div>
        </fieldset>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr)); gap: 16px">
          <label style="display: flex; flex-direction: column; gap: 8px"><span style="{lab}">⟪Ім’я‖Имя⟫</span><input type="text" name="name" autocomplete="given-name" placeholder="⟪Можна не вказувати‖Можно не указывать⟫" style="{field}"></label>
          <label style="display: flex; flex-direction: column; gap: 8px"><span style="{lab}">⟪Телефон‖Телефон⟫</span><input type="tel" name="phone" autocomplete="tel" placeholder="+38 (0__) ___ __ __" style="{field}"></label>
        </div>
        <label style="display: flex; flex-direction: column; gap: 8px"><span style="{lab}">⟪Що турбує‖Что беспокоит⟫</span><select name="topic" class="sel" style="{field}; appearance: none">{opts}</select></label>
        <button type="button" class="btn btn-g lf-btn" style="margin-top: 6px; align-self: flex-start; display: inline-flex; align-items: center; justify-content: space-between; gap: 18px; height: 70px; padding: 0 10px 0 30px; border-radius: 999px; border: 0; background: {GREEN}; color: #FFFFFF; font-weight: 700; font-size: 17px">⟪Отримати безкоштовну консультацію‖Получить бесплатную консультацию⟫<span class="ic" style="width: 50px; height: 50px; border-radius: 50%; background: #FFFFFF; color: {GREEN}; display: grid; place-items: center">{icon("arrow", 20, 1.8)}</span></button>
        <p style="display: flex; align-items: center; gap: 10px; font-size: 14px; color: {MUTED}">{icon("shield", 18)}⟪Передзвонимо анонімно. Дані не передаються третім особам.‖Перезвоним анонимно. Данные не передаются третьим лицам.⟫</p>
        <p style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px; padding-top: 18px; border-top: 1px solid {LINE}; font-size: 15px; color: {MUTED}">⟪Або зателефонуйте:‖Или позвоните:⟫ <a href="{PHONE1_TEL}" style="{FD}; font-size: 22px; font-weight: 500; color: {INK}">{PHONE1}</a></p>
      </form>
      <div class="hide-m" style="position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); z-index: 2">
        {spin_badge("⟪Безкоштовно • Анонімно • 24/7 • ‖Бесплатно • Анонимно • 24/7 • ⟫", 136, LIME, FOREST, "arrow", "#consult", "⟪Безкоштовна консультація‖Бесплатная консультация⟫")}
      </div>
    </div>
  </div>
</section>'''
