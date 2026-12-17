# -*- coding: utf-8 -*-
from common import *
from dicons import dicon


# ---------------- WHY (bento) ----------------
def why_a():
    avatars = ''.join(
        f'<img src="{src(k)}" alt="" style="width: 54px; height: 54px; border-radius: 50%; object-fit: cover; object-position: top; border: 3px solid {PAPER}; margin-left: {"0" if i == 0 else "-14px"}">'
        for i, k in enumerate(('DOC1', 'DOC2', 'DOC3', 'DOC4')))

    def small(ic, title, text, bg=PAPER, fg=INK, mut=MUTED, ibg=SAGE, ifg=GREEN_D):
        return f'''<article class="card-up sr" style="display: flex; flex-direction: column; justify-content: space-between; gap: 40px; padding: 32px; border-radius: 30px; background: {bg}; color: {fg}">
        <span style="width: 58px; height: 58px; border-radius: 18px; background: {ibg}; color: {ifg}; display: grid; place-items: center">{icon(ic, 26)}</span>
        <div style="display: flex; flex-direction: column; gap: 12px">
          <h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em; line-height: 1.1">{title}</h3>
          <p style="font-size: 16px; line-height: 1.55; color: {mut}">{text}</p>
        </div>
      </article>'''

    return f'''<section id="why" aria-labelledby="why-title" style="background: {SAGE}; {SEC}">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 28px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 28px">
        {eyebrow("⟪Переваги центру‖Преимущества центра⟫")}
        <h2 id="why-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Чому пацієнти обирають‖Почему пациенты выбирают⟫ {em("RECOVERY")}</h2>
      </div>
      <p class="sr" style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: {MUTED}; max-width: 560px">⟪Ми поєднали медичну допомогу, психотерапію та домашні умови — щоб лікування було безпечним, а відновлення не нагадувало лікарню.‖Мы объединили медицинскую помощь, психотерапию и домашние условия — чтобы лечение было безопасным, а восстановление не напоминало больницу.⟫</p>
    </div>
    <div style="margin-top: clamp(48px, 5vw, 80px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); grid-auto-rows: minmax(300px, auto); gap: 16px">
      <article class="span2 rspan2 hv sr" style="position: relative; min-height: 620px; border-radius: 30px; overflow: hidden; color: {IVORY}; display: flex; flex-direction: column; justify-content: flex-end; padding: clamp(28px, 3vw, 48px)">
        <span class="zm px" style="position: absolute; inset: 0; display: block">{img("WALK", "⟪Пацієнт гуляє садом центру‖Пациент гуляет по саду центра⟫", "width: 100%; height: 100%; object-fit: cover")}</span>
        <span style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,24,16,0) 40%, rgba(11,24,16,.82) 100%)"></span>
        <div style="position: relative; display: flex; flex-direction: column; gap: 16px; max-width: 620px">
          <h3 style="{FD}; font-size: clamp(32px, 2.8vw, 52px); font-weight: 500; letter-spacing: -.035em; line-height: 1.02">⟪Окремий будинок із садом‖Отдельный дом с садом⟫</h3>
          <p style="font-size: 18px; line-height: 1.55; color: rgba(243,239,230,.86)">⟪Жодних лікарняних коридорів і чужих очей. Тиша, свіже повітря і прогулянки садом — теж частина відновлення.‖Никаких больничных коридоров и чужих глаз. Тишина, свежий воздух и прогулки по саду — тоже часть восстановления.⟫</p>
        </div>
      </article>
      {small("shield", "⟪Повна анонімність‖Полная анонимность⟫", "⟪Лікарська таємниця. Звернутися можна без зайвих документів і пояснень.‖Врачебная тайна. Обратиться можно без лишних документов и объяснений.⟫")}
      <article class="card-up sr" style="display: flex; flex-direction: column; justify-content: space-between; gap: 40px; padding: 32px; border-radius: 30px; background: {FOREST}; color: {IVORY}">
        <p style="{FD}; font-size: clamp(72px, 6vw, 112px); font-weight: 400; letter-spacing: -.06em; line-height: .85; color: {LIME}">24/7</p>
        <p style="font-size: 17px; line-height: 1.55; color: rgba(243,239,230,.84)">⟪Нарколог на зв’язку і виїзд по Києву цілодобово, без вихідних і свят.‖Нарколог на связи и выезд по Киеву круглосуточно, без выходных и праздников.⟫</p>
      </article>
      <article class="card-up sr" style="display: flex; flex-direction: column; justify-content: space-between; gap: 40px; padding: 32px; border-radius: 30px; background: {PAPER}; color: {INK}">
        <div style="display: flex">{avatars}</div>
        <div style="display: flex; flex-direction: column; gap: 12px">
          <h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em; line-height: 1.1">⟪Одна команда‖Одна команда⟫</h3>
          <p style="font-size: 16px; line-height: 1.55; color: {MUTED}">⟪Нарколог, невролог і психологи ведуть пацієнта разом — від детоксу до реабілітації.‖Нарколог, невролог и психологи ведут пациента вместе — от детокса до реабилитации.⟫</p>
        </div>
      </article>
      {small("leaf", "⟪Індивідуальна програма‖Индивидуальная программа⟫", "⟪План складаємо після огляду і коригуємо за динамікою стану.‖План составляем после осмотра и корректируем по динамике состояния.⟫")}
      <article class="span2 card-up sr" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); border-radius: 30px; overflow: hidden; background: {PAPER}; color: {INK}">
        <div style="display: flex; flex-direction: column; justify-content: space-between; gap: 40px; padding: 32px">
          <span style="width: 58px; height: 58px; border-radius: 18px; background: {SAGE}; color: {GREEN_D}; display: grid; place-items: center">{icon("heart", 26)}</span>
          <div style="display: flex; flex-direction: column; gap: 12px">
            <h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em; line-height: 1.1">⟪Підтримка після курсу‖Поддержка после курса⟫</h3>
            <p style="font-size: 16px; line-height: 1.55; color: {MUTED}">⟪Контрольні консультації, профілактика зриву і допомога родині — ви не залишаєтеся сам на сам.‖Контрольные консультации, профилактика срыва и помощь семье — вы не остаётесь один на один.⟫</p>
          </div>
        </div>
        {img("SEED", "⟪Паросток у долонях‖Росток в ладонях⟫", "width: 100%; height: 100%; min-height: 260px; max-height: 340px; object-fit: cover")}
      </article>
      {small("doc", "⟪Ліцензія МОЗ України‖Лицензия МОЗ Украины⟫", "⟪Медична діяльність за ліцензією № 1285 від 17.07.2023. Сертифіковані лікарі та психологи.‖Медицинская деятельность по лицензии № 1285 от 17.07.2023. Сертифицированные врачи и психологи.⟫")}
      <article class="card-up hv sr" style="display: flex; flex-direction: column; border-radius: 30px; overflow: hidden; background: {PAPER}; color: {INK}">
        <span class="zm" style="display: block; height: 170px">{img("DINING", "⟪Їдальня центру‖Столовая центра⟫", "width: 100%; height: 100%; object-fit: cover")}</span>
        <div style="display: flex; flex-direction: column; gap: 12px; padding: 26px 32px 32px">
          <h3 style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.025em; line-height: 1.1">⟪Побут і харчування‖Быт и питание⟫</h3>
          <p style="font-size: 16px; line-height: 1.55; color: {MUTED}">⟪Збалансоване харчування і затишні кімнати — усе, щоб відновити сили.‖Сбалансированное питание и уютные комнаты — всё, чтобы восстановить силы.⟫</p>
        </div>
      </article>
    </div>
  </div>
</section>'''


# ---------------- WHY — variant B (icon grid with hairlines) ----------------
WHY_B = [
    ('eye', '⟪Повна анонімність‖Полная анонимность⟫', '⟪Лікарська таємниця. Звернутися можна без зайвих документів і пояснень.‖Врачебная тайна. Обратиться можно без лишних документов и объяснений.⟫'),
    ('tree', '⟪Будинок із садом‖Дом с садом⟫', '⟪Тиша, свіже повітря й прогулянки замість лікарняних коридорів.‖Тишина, свежий воздух и прогулки вместо больничных коридоров.⟫'),
    ('phone24', '⟪Нарколог 24/7‖Нарколог 24/7⟫', '⟪На зв’язку і виїзд по Києву цілодобово, без вихідних і свят.‖На связи и выезд по Киеву круглосуточно, без выходных и праздников.⟫'),
    ('group', '⟪Одна команда‖Одна команда⟫', '⟪Нарколог, невролог і психологи ведуть пацієнта разом — від детоксу до реабілітації.‖Нарколог, невролог и психологи ведут пациента вместе — от детокса до реабилитации.⟫'),
    ('target', '⟪Індивідуальна програма‖Индивидуальная программа⟫', '⟪План складаємо після огляду і коригуємо за динамікою стану.‖План составляем после осмотра и корректируем по динамике состояния.⟫'),
    ('path', '⟪Підтримка після курсу‖Поддержка после курса⟫', '⟪Контрольні консультації та профілактика зриву — ви не залишаєтеся сам на сам.‖Контрольные консультации и профилактика срыва — вы не остаётесь один на один.⟫'),
    ('license', '⟪Ліцензія МОЗ‖Лицензия МОЗ⟫', '⟪Медична діяльність за ліцензією № 1285 від 17.07.2023, сертифіковані фахівці.‖Медицинская деятельность по лицензии № 1285 от 17.07.2023, сертифицированные специалисты.⟫'),
    ('plate', '⟪Комфорт і харчування‖Комфорт и питание⟫', '⟪Затишні кімнати та збалансоване харчування, щоб відновити сили.‖Уютные комнаты и сбалансированное питание, чтобы восстановить силы.⟫'),
]


def why():
    cells = ''
    for i, (ic, t, d) in enumerate(WHY_B):
        cells += f'''<article class="wb" style="display: flex; flex-direction: column; gap: 28px; padding: clamp(28px, 2.4vw, 40px); background: {SAGE}">
        <div style="display: flex; align-items: flex-start; justify-content: space-between; gap: 16px">
          <span class="wi" style="width: 88px; height: 88px; border-radius: 28px; background: {PAPER}; color: {INK}; display: grid; place-items: center">{dicon(ic, 54)}</span>
          <span style="{FD}; font-size: 15px; font-weight: 500; color: {MUTED}">0{i + 1}</span>
        </div>
        <div style="display: flex; flex-direction: column; gap: 10px">
          <h3 style="{FD}; font-size: clamp(22px, 1.6vw, 28px); font-weight: 500; letter-spacing: -.025em; line-height: 1.12; color: {INK}">{t}</h3>
          <p style="font-size: 16px; line-height: 1.55; color: {MUTED}">{d}</p>
        </div>
      </article>'''
    return f'''<section id="why" aria-labelledby="why-title" style="background: {SAGE}; {SEC}">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 28px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 28px">
        {eyebrow("⟪Переваги центру‖Преимущества центра⟫")}
        <h2 id="why-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Чому пацієнти обирають‖Почему пациенты выбирают⟫ {em("RECOVERY")}</h2>
      </div>
      <div class="sr" style="display: flex; flex-direction: column; gap: 24px; align-items: flex-start">
        <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: {MUTED}; max-width: 560px">⟪Ми поєднали медичну допомогу, психотерапію та домашні умови — щоб лікування було безпечним, а відновлення не нагадувало лікарню.‖Мы объединили медицинскую помощь, психотерапию и домашние условия — чтобы лечение было безопасным, а восстановление не напоминало больницу.⟫</p>
        {btn("⟪Отримати консультацію‖Получить консультацию⟫", "#contacts", "g", "s")}
      </div>
    </div>
    <div class="sr why-grid hg-8" style="margin-top: clamp(48px, 5vw, 80px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 360px), 1fr)); gap: 1px; background: rgba(19,24,15,.16); border: 1px solid rgba(19,24,15,.16); border-radius: 32px; overflow: hidden">{cells}</div>
  </div>
</section>'''


# ---------------- STEPS (sticky stack) ----------------
STEPS = [
    ('⟪Дзвінок або заявка‖Звонок или заявка⟫', '⟪Розповідаєте ситуацію анонімно. Пояснимо варіанти й домовимося про час — навіть уночі.‖Рассказываете ситуацию анонимно. Объясним варианты и договоримся о времени — даже ночью.⟫', 'PHONE'),
    ('⟪Огляд нарколога‖Осмотр нарколога⟫', '⟪Оцінюємо стан, стаж вживання й супутні хвороби. Обираємо безпечний формат: вдома, амбулаторно чи стаціонар.‖Оцениваем состояние, стаж употребления и сопутствующие болезни. Выбираем безопасный формат: на дому, амбулаторно или стационар.⟫', 'WRITE'),
    ('⟪Детокс і стабілізація‖Детокс и стабилизация⟫', '⟪Знімаємо інтоксикацію та абстиненцію під наглядом лікаря, відновлюємо сон, апетит і сили.‖Снимаем интоксикацию и абстиненцию под наблюдением врача, восстанавливаем сон, аппетит и силы.⟫', 'DRIP'),
    ('⟪Терапія і реабілітація‖Терапия и реабилитация⟫', '⟪Індивідуальна та групова психотерапія, робота з тягою і причинами вживання, кодування за показаннями.‖Индивидуальная и групповая психотерапия, работа с тягой и причинами употребления, кодирование по показаниям.⟫', 'SEED'),
    ('⟪Підтримка після курсу‖Поддержка после курса⟫', '⟪Контрольні консультації, план профілактики зриву і підтримка родини. Ми поруч і після виписки.‖Контрольные консультации, план профилактики срыва и поддержка семьи. Мы рядом и после выписки.⟫', 'FOREST'),
]


def steps():
    cards = ''
    for i, (t, d, im) in enumerate(STEPS):
        cards += f'''<article class="stk st-card" style="position: sticky; top: {130 + i * 28}px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 28px; align-items: stretch; padding: clamp(28px, 2.6vw, 44px); border-radius: 34px; background: {IVORY if i % 2 == 0 else PAPER}; color: {INK}; box-shadow: 0 -30px 60px -40px rgba(0,0,0,.55)">
        <div class="st-txt" style="display: flex; flex-direction: column; justify-content: space-between; gap: 40px; min-height: 220px">
          <div style="display: flex; align-items: center; justify-content: space-between; gap: 12px">
            <span style="{FD}; font-size: 15px; font-weight: 600; letter-spacing: .16em; text-transform: uppercase; color: {GREEN_D}">⟪Крок‖Шаг⟫ 0{i + 1}</span>
            <span style="{FD}; font-size: 15px; color: {MUTED}">0{i + 1} / 05</span>
          </div>
          <div style="display: flex; flex-direction: column; gap: 14px">
            <h3 style="{FD}; font-size: clamp(30px, 2.4vw, 44px); font-weight: 500; letter-spacing: -.035em; line-height: 1.04">{t}</h3>
            <p style="font-size: 17px; line-height: 1.6; color: {MUTED}">{d}</p>
          </div>
        </div>
        <img class="st-img" src="{src(im)}" alt="" style="width: 100%; height: clamp(220px, 17vw, 300px); object-fit: cover; border-radius: 24px">
      </article>'''
    return f'''<section id="steps" aria-labelledby="steps-title" style="background: {FOREST}; color: {IVORY}; {SEC}">
  <div style="{WRAP}; display: flex; flex-wrap: wrap; gap: 48px 80px">
    <div class="stk" style="flex: 1 1 440px; min-width: 0; align-self: flex-start; position: sticky; top: 130px; display: flex; flex-direction: column; gap: 28px">
      {eyebrow("⟪5 кроків‖5 шагов⟫", True)}
      <h2 id="steps-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {IVORY}; text-wrap: balance">⟪Як проходить‖Как проходит⟫ {em("⟪лікування‖лечение⟫", True)}</h2>
      <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: rgba(243,239,230,.74); max-width: 520px">⟪Від першого дзвінка до життя без залежності. Ви завжди знаєте, що відбувається зараз і що буде далі.‖От первого звонка до жизни без зависимости. Вы всегда знаете, что происходит сейчас и что будет дальше.⟫</p>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px; margin-top: 8px">
        {btn("⟪Зробити перший крок‖Сделать первый шаг⟫", "#contacts", "lime")}
        {phone_link(True, 20)}
      </div>
    </div>
    <div class="st-list" style="flex: 999 1 640px; min-width: 0; display: flex; flex-direction: column; gap: 28px">{cards}</div>
  </div>
</section>'''


# ---------------- TEST BAND ----------------
def test_band():
    return f'''<section aria-labelledby="test-title" style="background: {LIME}; color: {FOREST}; padding: clamp(64px, 6vw, 110px) 0; overflow: hidden">
  <div style="{WRAP}; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 40px 80px">
    <div style="flex: 1 1 560px; display: flex; flex-direction: column; gap: 22px">
      <p style="align-self: flex-start; display: inline-flex; align-items: center; gap: 10px; padding: 9px 16px; border-radius: 999px; background: rgba(16,34,24,.1); font-size: 14px; font-weight: 600">{icon("test", 18)}⟪Тест AUDIT · 2 хвилини‖Тест AUDIT · 2 минуты⟫</p>
      <h2 id="test-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(36px, 4vw, 76px); line-height: 1; letter-spacing: -.04em; text-wrap: balance">⟪Чи є у вас проблема з алкоголем?‖Есть ли у вас проблема с алкоголем?⟫</h2>
      <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.55; max-width: 640px; color: rgba(16,34,24,.82)">⟪10 запитань міжнародного тесту ВООЗ. Анонімно, результат одразу — і рекомендація, що робити далі.‖10 вопросов международного теста ВОЗ. Анонимно, результат сразу — и рекомендация, что делать дальше.⟫</p>
    </div>
    <div style="display: flex; align-items: center; gap: 28px">
      {btn("⟪Пройти тест анонімно‖Пройти тест анонимно⟫", "#", "o")}
      <span class="hide-s">{spin_badge("⟪Тест AUDIT • Анонімно • 2 хв • ‖Тест AUDIT • Анонимно • 2 мин • ⟫", 168, FOREST, LIME, "arrow", "#", "⟪Пройти тест‖Пройти тест⟫")}</span>
    </div>
  </div>
</section>'''


# ---------------- STATIONARY + GALLERY ----------------
GALLERY = [
    ('HOUSE_EVE', '⟪Будинок центру ввечері‖Дом центра вечером⟫', 860),
    ('ROOM', '⟪Кімната для пацієнтів‖Комната для пациентов⟫', 640),
    ('DETOX', '⟪Кімната для детоксу‖Комната для детокса⟫', 640),
    ('GROUP', '⟪Групова терапія‖Групповая терапия⟫', 640),
    ('DINING', '⟪Їдальня‖Столовая⟫', 640),
    ('TERRACE', '⟪Тераса в саду‖Терраса в саду⟫', 640),
    ('OFFICE', '⟪Кабінет психолога‖Кабинет психолога⟫', 640),
]


def stationary():
    feats = ['⟪Цілодобовий медичний нагляд‖Круглосуточное медицинское наблюдение⟫',
             '⟪Затишні кімнати для пацієнтів‖Уютные комнаты для пациентов⟫',
             '⟪Збалансоване харчування‖Сбалансированное питание⟫',
             '⟪Сад і тераса для прогулянок‖Сад и терраса для прогулок⟫',
             '⟪Групові та індивідуальні заняття‖Групповые и индивидуальные занятия⟫',
             '⟪Тиша, приватність і безпека‖Тишина, приватность и безопасность⟫']
    fl = ''.join(f'<li style="display: flex; align-items: center; gap: 14px; padding: 16px 0; border-top: 1px solid {LINE}; font-size: 17px; font-weight: 500; color: {INK}"><span style="width: 30px; height: 30px; flex: none; border-radius: 50%; background: {SAGE}; color: {GREEN_D}; display: grid; place-items: center">{icon("check", 16, 2)}</span>{f}</li>' for f in feats)
    gal = ''
    for k, cap, w in GALLERY:
        gal += (f'<figure class="hv" style="flex: none; width: min(86vw, {w}px); display: flex; flex-direction: column; gap: 14px">'
                f'<span class="zm" style="display: block; height: clamp(320px, 30vw, 560px); border-radius: 28px">{img(k, cap, "width: 100%; height: 100%; object-fit: cover", attrs='data-zoom="gal"')}</span>'
                f'<figcaption style="display: flex; justify-content: space-between; gap: 12px; font-size: 15px; color: {MUTED}"><span style="color: {INK}; font-weight: 500">{cap}</span><span>RECOVERY</span></figcaption></figure>')
    return f'''<section id="stationary" aria-labelledby="stat-title" style="{SEC}">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 40px 80px; align-items: start">
      <div style="display: flex; flex-direction: column; gap: 28px">
        {eyebrow("⟪Умови стаціонару‖Условия стационара⟫")}
        <h2 id="stat-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Стаціонар у приватному будинку,‖Стационар в частном доме,⟫ {em("⟪а&nbsp;не в палаті‖а&nbsp;не в палате⟫")}</h2>
        <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: {MUTED}; max-width: 600px">⟪Пацієнт живе в будинку з садом під цілодобовим наглядом лікаря. Детокс, терапія та відпочинок — в одному спокійному місці.‖Пациент живёт в доме с садом под круглосуточным наблюдением врача. Детокс, терапия и отдых — в одном спокойном месте.⟫</p>
        <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px">{btn("⟪Дізнатися про вільні місця‖Узнать о свободных местах⟫", "#consult", "g")}{phone_link(False, 20)}</div>
      </div>
      <ul class="sr" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); column-gap: 40px">{fl}</ul>
    </div>
  </div>
  <div class="hpin" data-pin="gal"><div class="hpin-in">
  <div style="{WRAP}">
    <div class="gal-ctrl" style="margin-top: clamp(48px, 5vw, 80px); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 20px">
      <div class="more-top"><a href="#" class="lnk lnk-all" style="display: inline-flex; align-items: center; gap: 10px; font-weight: 600; font-size: 17px; color: {INK}">⟪Уся фотогалерея‖Вся фотогалерея⟫<span class="ar" style="color: {GREEN}">{icon("arrowR", 20)}</span></a></div>
      <div style="display: flex; gap: 10px">
        <button type="button" onClick="{{{{galPrev}}}}" aria-label="⟪Попереднє фото‖Предыдущее фото⟫" class="btn" style="width: 60px; height: 60px; border-radius: 50%; border: 1px solid rgba(19,24,15,.2); background: transparent; color: {INK}; display: grid; place-items: center">{icon("arrowL", 22)}</button>
        <button type="button" onClick="{{{{galNext}}}}" aria-label="⟪Наступне фото‖Следующее фото⟫" class="btn" style="width: 60px; height: 60px; border-radius: 50%; border: 0; background: {INK}; color: {IVORY}; display: grid; place-items: center">{icon("arrowR", 22)}</button>
      </div>
    </div>
  </div>
  <div ref="{{{{galRef}}}}" class="hs" style="margin-top: 28px; display: flex; gap: 18px; overflow-x: auto; padding-left: max(clamp(20px, 4vw, 64px), calc((100% - 1800px) / 2 + 64px)); padding-right: clamp(20px, 4vw, 64px); scroll-padding-left: max(clamp(20px, 4vw, 64px), calc((100% - 1800px) / 2 + 64px))">{gal}</div>
  </div></div>
</section>'''


# ---------------- TEAM ----------------
TEAM = [
    ('DOC1', '⟪Ігнатченко Антон‖Игнатченко Антон⟫', '⟪Володимирович‖Владимирович⟫', '⟪Лікар-нарколог‖Врач-нарколог⟫', '⟪Стаж 8+ років‖Стаж 8+ лет⟫',
     '⟪Алкогольна та наркотична залежність, наркологічна і психіатрична допомога, психосоматика.‖Алкогольная и наркотическая зависимость, наркологическая и психиатрическая помощь, психосоматика.⟫'),
    ('DOC2', '⟪Магеря Богдан‖Магеря Богдан⟫', '⟪Олегович‖Олегович⟫', '⟪Завідувач відділення, провідний педагог-психолог‖Заведующий отделением, ведущий педагог-психолог⟫', '⟪15 років із залежними‖15 лет с зависимыми⟫',
     '⟪Мотивація на відмову від вживання, співзалежність, групова та індивідуальна робота.‖Мотивация на отказ от употребления, созависимость, групповая и индивидуальная работа.⟫'),
    ('DOC3', '⟪Канюка Ольга‖Канюка Ольга⟫', '⟪Павлівна‖Павловна⟫', '⟪Лікар-невролог першої категорії, рефлексотерапевт‖Врач-невролог первой категории, рефлексотерапевт⟫', '⟪Стаж 25 років‖Стаж 25 лет⟫',
     '⟪Відновлення нервової системи після токсичного впливу, лікування болю, рефлексо- та фізіотерапія.‖Восстановление нервной системы после токсического воздействия, лечение боли, рефлексо- и физиотерапия.⟫'),
    ('DOC4', '⟪Мазниченко Тетяна‖Мазниченко Татьяна⟫', '⟪Віталіївна‖Витальевна⟫', '⟪Практичний психолог‖Практический психолог⟫', '⟪Стаж 13+ років‖Стаж 13+ лет⟫',
     '⟪Гештальт- та емоційно-фокусована терапія: емоції, стосунки, робота з емоційним болем.‖Гештальт- и эмоционально-фокусированная терапия: эмоции, отношения, работа с эмоциональной болью.⟫'),
]


def team():
    cards = ''
    for i, (k, name, patr, role, exp, bio) in enumerate(TEAM):
        cards += f'''<article class="hv sr" style="display: flex; flex-direction: column; gap: 22px">
        <a href="#p-doctor" class="zm tm-ph" style="display: block; position: relative; aspect-ratio: 4 / 5; border-radius: 30px; background: {SAGE}">
          {img(k, f"{name} {patr}", "width: 100%; height: 100%; object-fit: cover; object-position: top")}
          <span style="position: absolute; left: 16px; top: 16px; display: inline-flex; align-items: center; gap: 8px; padding: 9px 14px; border-radius: 999px; background: rgba(251,249,244,.9); backdrop-filter: blur(8px); font-size: 13.5px; font-weight: 600; color: {INK}"><span style="width: 7px; height: 7px; border-radius: 50%; background: {GREEN}"></span>{exp}</span>
        </a>
        <div style="display: flex; flex-direction: column; gap: 10px">
          <h3 style="{FD}; font-size: 28px; font-weight: 500; letter-spacing: -.03em; line-height: 1.1; color: {INK}"><a href="#p-doctor" style="color: inherit">{name}<br><span style="color: {MUTED}">{patr}</span></a></h3>
          <p style="font-size: 15.5px; font-weight: 600; color: {GREEN_D}">{role}</p>
          <p style="font-size: 15.5px; line-height: 1.55; color: {MUTED}">{bio}</p>
          <a href="#p-doctor" class="lnk" style="margin-top: 4px; display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; color: {INK}">⟪Детальніше про спеціаліста‖Подробнее о специалисте⟫<span class="ar" style="color: {GREEN}">{icon("arrowR", 16)}</span></a>
        </div>
      </article>'''
    dips = ''.join(
        f'<img class="dip" data-zoom="dip" src="{src(k)}" alt="⟪Диплом спеціаліста‖Диплом специалиста⟫" style="width: 76px; height: 102px; object-fit: cover; border-radius: 10px; box-shadow: 0 16px 30px -16px rgba(16,34,24,.5); transform: rotate({r}deg); margin-left: {"0" if j == 0 else "-14px"}; background: #fff">'
        for j, (k, r) in enumerate((('DIP1', -6), ('DIP2', 3), ('DIP3', -2), ('DIP4', 5))))
    return f'''<section id="team" aria-labelledby="team-title" style="background: {PAPER}; {SEC}">
  <div style="{WRAP}">
    <div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 28px 60px">
      <div style="display: flex; flex-direction: column; gap: 28px; max-width: 1100px">
        {eyebrow("⟪Спеціалісти‖Специалисты⟫")}
        <h2 id="team-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Лікарі та психологи‖Врачи и психологи⟫ {em("⟪центру‖центра⟫")}</h2>
      </div>
      <div class="more-top" style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 32px"><a href="#" class="lnk lnk-all" style="display: inline-flex; align-items: center; gap: 10px; font-weight: 600; font-size: 17px; color: {INK}">⟪Усі спеціалісти‖Все специалисты⟫<span class="ar" style="color: {GREEN}">{icon("arrowR", 20)}</span></a>{btn("⟪Записатися до лікаря‖Записаться к врачу⟫", "#consult", "g")}</div>
    </div>
    <div style="margin-top: clamp(48px, 5vw, 80px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 40px 20px">{cards}</div>
    <div class="dips sr" style="margin-top: clamp(48px, 4vw, 72px); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 28px 48px; padding: clamp(22px, 2.4vw, 32px) clamp(20px, 2.6vw, 40px); border-radius: 30px; background: {IVORY}">
      <div style="display: flex; align-items: center; padding-left: 8px">{dips}</div>
      <div style="flex: 1 1 360px; display: flex; flex-direction: column; gap: 6px">
        <p style="{FD}; font-size: 24px; font-weight: 500; letter-spacing: -.02em; color: {INK}">⟪Дипломи та сертифікати‖Дипломы и сертификаты⟫</p>
        <p style="font-size: 16px; color: {MUTED}">⟪Документи кожного спеціаліста — на сторінці лікаря.‖Документы каждого специалиста — на странице врача.⟫</p>
      </div>
      {btn("⟪Переглянути документи‖Посмотреть документы⟫", "#", "o", "s").replace('<a ', '<a data-zoom-open="dip" ', 1)}
    </div>
  </div>
</section>'''


# ---------------- PRICES ----------------
PRICES = [
    ('home', '⟪Вдома‖На дому⟫', '⟪Виїзд нарколога по Києву‖Выезд нарколога по Киеву⟫',
     [('⟪Виклик нарколога додому‖Вызов нарколога на дом⟫', '⟪від [___] грн‖от [___] грн⟫'), ('⟪Виведення з запою вдома‖Вывод из запоя на дому⟫', '⟪від [___] грн‖от [___] грн⟫'),
      ('⟪Крапельниця від алкоголю‖Капельница от алкоголя⟫', '⟪від [___] грн‖от [___] грн⟫'), ('⟪Кодування вдома‖Кодирование на дому⟫', '⟪від [___] грн‖от [___] грн⟫')], False),
    ('clinic', '⟪Амбулаторно‖Амбулаторно⟫', '⟪Процедури в центрі за записом‖Процедуры в центре по записи⟫',
     [('⟪Консультація нарколога‖Консультация нарколога⟫', '⟪від 2 500 грн‖от 2 500 грн⟫'), ('⟪Виведення з запою амбулаторно‖Вывод из запоя амбулаторно⟫', '⟪від 5 500 грн‖от 5 500 грн⟫'),
      ('⟪Консультація психіатра‖Консультация психиатра⟫', '2 100 грн'), ('⟪Кодування від алкоголізму‖Кодирование от алкоголизма⟫', '⟪від 8 000 грн‖от 8 000 грн⟫')], False),
    ('bed', '⟪Стаціонар‖Стационар⟫', '⟪Проживання, лікування і нагляд 24/7‖Проживание, лечение и наблюдение 24/7⟫',
     [('⟪Загальна палата з лікуванням*‖Общая палата с лечением*⟫', '⟪від 7 100 грн‖от 7 100 грн⟫'), ('⟪Двомісна палата з лікуванням*‖Двухместная палата с лечением*⟫', '⟪від 9 000 грн‖от 9 000 грн⟫'),
      ('⟪Одномісна VIP-палата*‖Одноместная VIP-палата*⟫', '⟪від 15 000 грн‖от 15 000 грн⟫'), ('⟪Комплексне лікування, місяць‖Комплексное лечение, месяц⟫', '⟪від 60 000 грн‖от 60 000 грн⟫')], True),
]


def prices():
    cols = ''
    for ic, t, sub, rows, dark in PRICES:
        bg = FOREST if dark else PAPER
        fg = IVORY if dark else INK
        mut = 'rgba(243,239,230,.72)' if dark else MUTED
        ln = LINE_D if dark else LINE
        tag = (f'<span style="display: inline-flex; align-items: center; height: 32px; padding: 0 12px; border-radius: 999px; background: {LIME}; color: {FOREST}; font-size: 13px; font-weight: 700">⟪Повний цикл‖Полный цикл⟫</span>' if dark else '')
        rs = ''.join(
            f'<li style="display: flex; align-items: baseline; gap: 12px; padding: 18px 0; border-top: 1px solid {ln}">'
            f'<span style="font-size: 16.5px; font-weight: 500">{r[0]}</span>'
            f'<span aria-hidden="true" style="flex: 1; min-width: 20px; border-bottom: 1px dotted {ln}"></span>'
            f'<span style="font-size: 16.5px; font-weight: 700; white-space: nowrap">{r[1]}</span></li>' for r in rows)
        cols += f'''<article class="card-up sr" style="display: flex; flex-direction: column; gap: 28px; padding: clamp(28px, 2.6vw, 44px); border-radius: 34px; background: {bg}; color: {fg}">
        <div style="display: flex; align-items: center; justify-content: space-between; gap: 12px">
          <span style="width: 58px; height: 58px; border-radius: 18px; background: {"rgba(243,239,230,.1)" if dark else SAGE}; color: {LIME if dark else GREEN_D}; display: grid; place-items: center">{icon(ic, 26)}</span>{tag}
        </div>
        <div style="display: flex; flex-direction: column; gap: 8px">
          <h3 style="{FD}; font-size: 40px; font-weight: 500; letter-spacing: -.035em; line-height: 1">{t}</h3>
          <p style="font-size: 16px; color: {mut}">{sub}</p>
        </div>
        <ul style="display: flex; flex-direction: column">{rs}</ul>
        <div style="margin-top: auto">{btn("⟪Записатися‖Записаться⟫", "#contacts", "lime" if dark else "g", "s")}</div>
      </article>'''
    return f'''<section id="prices" aria-labelledby="prices-title" style="{SEC}">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 28px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 28px">
        {eyebrow("⟪Ціни‖Цены⟫")}
        <h2 id="prices-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Вартість‖Стоимость⟫ {em("⟪лікування‖лечения⟫")}</h2>
      </div>
      <p class="sr" style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: {MUTED}; max-width: 600px">⟪Точну вартість лікар назве після огляду — вона залежить від стану та обраного формату. Консультація по телефону — анонімна.‖Точную стоимость врач назовёт после осмотра — она зависит от состояния и выбранного формата. Консультация по телефону — анонимная.⟫</p>
    </div>
    <div style="margin-top: clamp(48px, 5vw, 80px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 400px), 1fr)); gap: 16px">{cols}</div>
    <p style="margin-top: 24px; font-size: 14px; color: {MUTED}">⟪* У вартість стаціонару включено: перебування у палаті, медикаменти, лікування, цілодобовий догляд і харчування. Точну вартість лікар розраховує індивідуально. Повний прайс — на сторінці «Ціни».‖* В стоимость стационара включено: пребывание в палате, медикаменты, лечение, круглосуточный уход и питание. Точную стоимость врач рассчитывает индивидуально. Полный прайс — на странице «Цены».⟫</p>
  </div>
</section>'''
