# -*- coding: utf-8 -*-
from common import *
from sec1 import messengers
from sec4 import cta_strip

# ---------------- REVIEWS ----------------
REVIEWS = [
    ('⟪Чоловік пив два тижні поспіль, ми не знали, що робити. Лікар приїхав уночі, все пояснив спокійно й без осуду. Через місяць програми — зовсім інша людина.‖Муж пил две недели подряд, мы не знали, что делать. Врач приехал ночью, всё объяснил спокойно и без осуждения. Через месяц программы — совсем другой человек.⟫',
     '⟪О.‖Е.⟫', '⟪Дружина пацієнта‖Жена пациента⟫', '⟪Виведення з запою вдома‖Вывод из запоя на дому⟫'),
    ('⟪Найбільше боявся, що про лікування дізнаються на роботі. Тут усе анонімно, а психолог допоміг зрозуміти, чому я взагалі почав пити.‖Больше всего боялся, что о лечении узнают на работе. Здесь всё анонимно, а психолог помог понять, почему я вообще начал пить.⟫',
     '⟪А.‖А.⟫', '⟪Пацієнт, 41 рік‖Пациент, 41 год⟫', '⟪Лікування алкоголізму‖Лечение алкоголизма⟫'),
    ('⟪Ставки забрали в мене гроші й сім’ю. Групи та особиста терапія повернули контроль. Уже пів року без ігор.‖Ставки забрали у меня деньги и семью. Группы и личная терапия вернули контроль. Уже полгода без игр.⟫',
     '⟪Д.‖Д.⟫', '⟪Пацієнт, 29 років‖Пациент, 29 лет⟫', '⟪Лікування ігроманії‖Лечение игромании⟫'),
    ('⟪Боялася стаціонару, уявляла лікарню. А тут будинок, сад, тиша і люди, які щодня питали, як я почуваюся.‖Боялась стационара, представляла больницу. А здесь дом, сад, тишина и люди, которые каждый день спрашивали, как я себя чувствую.⟫',
     '⟪І.‖И.⟫', '⟪Пацієнтка, 36 років‖Пациентка, 36 лет⟫', '⟪Стаціонар‖Стационар⟫'),
    ('⟪Син відмовлявся від будь-якої допомоги. Психолог спочатку працював зі мною — і через три тижні син сам погодився на лікування.‖Сын отказывался от любой помощи. Психолог сначала работал со мной — и через три недели сын сам согласился на лечение.⟫',
     '⟪Н.‖Н.⟫', '⟪Мама пацієнта‖Мама пациента⟫', '⟪Допомога родині‖Помощь семье⟫'),
]


def reviews():
    cards = ''
    for q, ini, who, svc in REVIEWS:
        cards += f'''<figure style="flex: none; width: clamp(300px, 30vw, 560px); display: flex; flex-direction: column; justify-content: space-between; gap: 36px; padding: clamp(28px, 2.6vw, 44px); border-radius: 32px; background: {IVORY}; color: {INK}">
        <div style="display: flex; flex-direction: column; gap: 18px">
          <div style="display: flex; align-items: center; justify-content: space-between; gap: 12px">
            <span aria-hidden="true" style="{FS}; font-size: 96px; line-height: .6; color: {GREEN}; height: 44px">“</span>
            <span role="img" aria-label="⟪Оцінка 5 з 5‖Оценка 5 из 5⟫" style="display: inline-flex; gap: 2px; color: {GREEN}">{icon("star", 18) * 5}</span>
          </div>
          <blockquote style="font-size: clamp(18px, 1.3vw, 21px); line-height: 1.55; letter-spacing: -.005em">{q}</blockquote>
        </div>
        <figcaption style="display: flex; align-items: center; gap: 14px; padding-top: 22px; border-top: 1px solid {LINE}">
          <span aria-hidden="true" style="width: 48px; height: 48px; flex: none; border-radius: 50%; background: {SAGE}; color: {GREEN_D}; display: grid; place-items: center; {FD}; font-size: 18px; font-weight: 600">{ini}</span>
          <span style="display: flex; flex-direction: column; gap: 2px; min-width: 0"><span style="font-weight: 600">{who}</span><span style="font-size: 14px; color: {MUTED}">{svc}</span></span>
        </figcaption>
      </figure>'''
    return f'''<section id="reviews" aria-labelledby="reviews-title" style="background: {FOREST}; color: {IVORY}; {SEC}; overflow: hidden; border-radius: clamp(28px, 3vw, 48px)">
  <div style="{WRAP}">
    <div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 36px 60px">
      <div style="display: flex; flex-direction: column; gap: 28px; max-width: 1100px">
        {eyebrow("⟪Відгуки‖Отзывы⟫", True)}
        <h2 id="reviews-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {IVORY}; text-wrap: balance">⟪Історії людей, які‖Истории людей, которые⟫ {em("⟪повернулися до життя‖вернулись к жизни⟫", True)}</h2>
      </div>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 24px">
        <div style="display: flex; align-items: center; gap: 16px; padding: 14px 22px 14px 14px; border-radius: 999px; background: rgba(243,239,230,.08)">
          <span style="width: 52px; height: 52px; border-radius: 50%; background: {IVORY}; color: {FOREST}; display: grid; place-items: center; {FD}; font-size: 22px; font-weight: 600">G</span>
          <span style="display: flex; flex-direction: column; gap: 2px">
            <span style="display: inline-flex; align-items: center; gap: 8px; {FD}; font-size: 22px; font-weight: 500">[4,9] <span style="display: inline-flex; gap: 1px; color: {LIME}">{icon("star", 15) * 5}</span></span>
            <span style="font-size: 13.5px; color: rgba(243,239,230,.7)">⟪[__] відгуків у Google‖[__] отзывов в Google⟫</span>
          </span>
        </div>
        <div style="display: flex; gap: 10px">
          <button type="button" onClick="{{{{revPrev}}}}" aria-label="⟪Попередній відгук‖Предыдущий отзыв⟫" class="btn" style="width: 60px; height: 60px; border-radius: 50%; border: 1px solid rgba(243,239,230,.3); background: transparent; color: {IVORY}; display: grid; place-items: center">{icon("arrowL", 22)}</button>
          <button type="button" onClick="{{{{revNext}}}}" aria-label="⟪Наступний відгук‖Следующий отзыв⟫" class="btn" style="width: 60px; height: 60px; border-radius: 50%; border: 0; background: {LIME}; color: {FOREST}; display: grid; place-items: center">{icon("arrowR", 22)}</button>
        </div>
      </div>
    </div>
  </div>
  <div ref="{{{{revRef}}}}" class="hs sr" style="margin-top: clamp(48px, 5vw, 80px); display: flex; gap: 18px; overflow-x: auto; padding-left: max(clamp(20px, 4vw, 64px), calc((100% - 1800px) / 2 + 64px)); padding-right: clamp(20px, 4vw, 64px); scroll-padding-left: max(clamp(20px, 4vw, 64px), calc((100% - 1800px) / 2 + 64px))">{cards}</div>
  <div style="{WRAP}">
    <p style="margin-top: 28px; font-size: 14px; color: rgba(243,239,230,.62)">⟪Приклади для макета — на сайті публікуються лише реальні відгуки за згодою авторів.‖Примеры для макета — на сайте публикуются только реальные отзывы с согласия авторов.⟫</p>
  </div>
</section>'''


# ---------------- FAMILY ----------------
def family():
    items = ['⟪Консультація психолога для родини‖Консультация психолога для семьи⟫',
             '⟪Мотиваційна бесіда з близькою людиною‖Мотивационная беседа с близким человеком⟫',
             '⟪План дій, якщо людина відмовляється від лікування‖План действий, если человек отказывается от лечения⟫',
             '⟪Робота зі співзалежністю — щоб ви берегли себе‖Работа с созависимостью — чтобы вы берегли себя⟫']
    li = ''.join(f'<li style="display: flex; align-items: center; gap: 20px; padding: 20px 0; border-top: 1px solid rgba(19,24,15,.16)"><span style="{FD}; font-size: 15px; font-weight: 600; color: {GREEN_D}; width: 28px">0{i + 1}</span><span style="font-size: clamp(17px, 1.2vw, 20px); font-weight: 500; color: {INK}">{t}</span></li>' for i, t in enumerate(items))
    return f'''<section id="family" aria-labelledby="family-title" style="background: {SAGE}; {SEC}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); gap: 56px 96px; align-items: center">
    <div class="sr" style="position: relative; max-width: 720px">
      <div style="aspect-ratio: 5 / 6; border-radius: 360px 360px 36px 36px; overflow: hidden">{img("HANDS", "⟪Лікар підтримує людину за руку‖Врач поддерживает человека за руку⟫", "width: 100%; height: 100%; object-fit: cover")}</div>
      <div class="float hide-s" style="position: absolute; right: -24px; bottom: 48px; max-width: 300px; display: flex; flex-direction: column; gap: 8px; padding: 22px 24px; border-radius: 24px; background: {FOREST}; color: {IVORY}; box-shadow: 0 30px 60px -30px rgba(16,34,24,.6)">
        <p style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em; color: {LIME}">⟪Ви не самі‖Вы не одни⟫</p>
        <p style="font-size: 15px; line-height: 1.5; color: rgba(243,239,230,.84)">⟪Психолог центру працює і з пацієнтом, і з його родиною.‖Психолог центра работает и с пациентом, и с его семьёй.⟫</p>
      </div>
    </div>
    <div style="display: flex; flex-direction: column; gap: 28px">
      {eyebrow("⟪Для рідних‖Для родных⟫")}
      <h2 id="family-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(36px, 3.8vw, 72px); line-height: 1.02; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Близька людина п’є або вживає‖Близкий человек пьёт или употребляет⟫ {em("⟪і не хоче лікуватися?‖и не хочет лечиться?⟫")}</h2>
      <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: {MUTED}">⟪Лікування можливе лише за згодою пацієнта — і ми допоможемо дійти до неї без скандалів, погроз і тиску. Почніть із консультації для себе.‖Лечение возможно только с согласия пациента — и мы поможем прийти к нему без скандалов, угроз и давления. Начните с консультации для себя.⟫</p>
      <ul style="display: flex; flex-direction: column; border-bottom: 1px solid rgba(19,24,15,.16)">{li}</ul>
      <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px 28px; margin-top: 8px">
        {btn("⟪Порадитися з психологом‖Посоветоваться с психологом⟫", "#contacts", "g")}
        {phone_link(False, 20)}
      </div>
    </div>
  </div>
</section>'''


# ---------------- FAQ ----------------
FAQ = [
    ('⟪Чи анонімне лікування?‖Анонимно ли лечение?⟫',
     '⟪Так. Інформація про лікування — лікарська таємниця і не передається третім особам без вашої згоди. Звернутися можна без зайвих документів і пояснень.‖Да. Информация о лечении — врачебная тайна и не передаётся третьим лицам без вашего согласия. Обратиться можно без лишних документов и объяснений.⟫'),
    ('⟪Як швидко нарколог приїде додому?‖Как быстро нарколог приедет на дом?⟫',
     '⟪Виїжджаємо цілодобово по Києву. Час приїзду залежить від району — його назвуть під час дзвінка.‖Выезжаем круглосуточно по Киеву. Время приезда зависит от района — его назовут во время звонка.⟫'),
    ('⟪Що робити, якщо близька людина відмовляється лікуватися?‖Что делать, если близкий человек отказывается лечиться?⟫',
     '⟪Лікування можливе лише за згодою пацієнта. Психолог проведе консультацію для родини й допоможе мотивувати людину — без тиску та конфліктів.‖Лечение возможно только с согласия пациента. Психолог проведёт консультацию для семьи и поможет мотивировать человека — без давления и конфликтов.⟫'),
    ('⟪Як обрати: вдома, амбулаторно чи в стаціонарі?‖Как выбрать: на дому, амбулаторно или в стационаре?⟫',
     '⟪Залежить від стану, стажу вживання та підтримки вдома. На консультації лікар порадить формат, який буде безпечним і дієвим.‖Зависит от состояния, стажа употребления и поддержки дома. На консультации врач посоветует формат, который будет безопасным и действенным.⟫'),
    ('⟪Чи можна закодуватися вдома?‖Можно ли закодироваться на дому?⟫',
     '⟪Так, деякі методи можливі вдома — після огляду, детоксу і за відсутності протипоказань. Лікар підбере метод індивідуально.‖Да, некоторые методы возможны на дому — после осмотра, детокса и при отсутствии противопоказаний. Врач подберёт метод индивидуально.⟫'),
    ('⟪Скільки триває лікування?‖Сколько длится лечение?⟫',
     '⟪Детокс триває від кількох днів, реабілітаційна програма — від кількох тижнів. Точний план лікар складає після огляду.‖Детокс длится от нескольких дней, реабилитационная программа — от нескольких недель. Точный план врач составляет после осмотра.⟫'),
    ('⟪Що взяти з собою в стаціонар?‖Что взять с собой в стационар?⟫',
     '⟪Змінний одяг, засоби гігієни та ліки, які ви приймаєте постійно. Повний список надішлемо після дзвінка.‖Сменную одежду, средства гигиены и лекарства, которые вы принимаете постоянно. Полный список пришлём после звонка.⟫'),
    ('⟪Скільки коштує лікування?‖Сколько стоит лечение?⟫',
     '⟪Вартість залежить від стану та формату. Орієнтовні ціни — у розділі «Ціни», точну суму лікар назве після консультації.‖Стоимость зависит от состояния и формата. Ориентировочные цены — в разделе «Цены», точную сумму врач назовёт после консультации.⟫'),
]


def faq():
    items = ''
    for i, (q, a) in enumerate(FAQ):
        op = ' open' if i == 0 else ''
        items += f'''<details{op} style="border-top: 1px solid {LINE}">
        <summary style="display: flex; align-items: center; justify-content: space-between; gap: 24px; padding: 28px 0">
          <h3 style="{FD}; font-size: clamp(20px, 1.6vw, 28px); font-weight: 500; letter-spacing: -.02em; line-height: 1.25; color: {INK}; transition: color .3s">{q}</h3>
          <span class="pl" aria-hidden="true" style="width: 48px; height: 48px; flex: none; border-radius: 50%; background: {PAPER}; color: {INK}; display: grid; place-items: center">{icon("plus", 20, 1.8)}</span>
        </summary>
        <p style="padding: 0 72px 30px 0; font-size: 17px; line-height: 1.65; color: {MUTED}">{a}</p>
      </details>'''
    return f'''<section id="faq" aria-labelledby="faq-title" style="{SEC}">
  <div style="{WRAP}; display: flex; flex-wrap: wrap; gap: 48px 96px">
    <div class="stk" style="flex: 1 1 420px; min-width: 0; align-self: flex-start; position: sticky; top: 130px; display: flex; flex-direction: column; gap: 28px">
      {eyebrow("⟪Питання та відповіді‖Вопросы и ответы⟫")}
      <h2 id="faq-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Поширені‖Частые⟫ {em("⟪запитання‖вопросы⟫")}</h2>
      <div style="display: flex; flex-direction: column; gap: 18px; margin-top: 12px; padding: 32px; border-radius: 30px; background: {FOREST}; color: {IVORY}">
        <p style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.02em">⟪Не знайшли відповіді?‖Не нашли ответа?⟫</p>
        <p style="font-size: 16px; line-height: 1.55; color: rgba(243,239,230,.78)">⟪Нарколог відповість анонімно — цілодобово, без вихідних.‖Нарколог ответит анонимно — круглосуточно, без выходных.⟫</p>
        <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 14px 24px">{btn("⟪Поставити питання‖Задать вопрос⟫", "#consult", "lime", "s")}{phone_link(True, 20)}</div>
      </div>
    </div>
    <div style="flex: 999 1 640px; min-width: 0; border-bottom: 1px solid {LINE}">{items}</div>
  </div>
</section>'''


# ---------------- SEO TEXT ----------------
SEO = [
    ('⟪Виведення з запою в Києві — вдома або в стаціонарі‖Вывод из запоя в Киеве — на дому или в стационаре⟫',
     '⟪Нарколог приїжджає цілодобово, оцінює стан і ставить крапельницю, яка знімає інтоксикацію та абстинентний синдром. Якщо запій тривалий або є ризик ускладнень, лікар порекомендує стаціонар із цілодобовим наглядом.‖Нарколог приезжает круглосуточно, оценивает состояние и ставит капельницу, которая снимает интоксикацию и абстинентный синдром. Если запой длительный или есть риск осложнений, врач порекомендует стационар с круглосуточным наблюдением.⟫'),
    ('⟪Наркологічний стаціонар під наглядом 24/7‖Наркологический стационар под наблюдением 24/7⟫',
     '⟪Стаціонар розташований в окремому будинку з садом. Пацієнт перебуває під постійним медичним контролем, проходить детокс, медикаментозну терапію та заняття з психологом — у тиші та приватності.‖Стационар расположен в отдельном доме с садом. Пациент находится под постоянным медицинским контролем, проходит детокс, медикаментозную терапию и занятия с психологом — в тишине и приватности.⟫'),
    ('⟪Кодування від алкоголізму та наркоманії‖Кодирование от алкоголизма и наркомании⟫',
     '⟪Кодування проводимо лише після детоксу та огляду лікаря. Підбираємо медикаментозні або психотерапевтичні методи з урахуванням стану здоров’я і протипоказань та поєднуємо їх із психотерапією.‖Кодирование проводим только после детокса и осмотра врача. Подбираем медикаментозные или психотерапевтические методы с учётом состояния здоровья и противопоказаний и сочетаем их с психотерапией.⟫'),
    ('⟪Лікування наркоманії та реабілітація‖Лечение наркомании и реабилитация⟫',
     '⟪Безпечна детоксикація під наглядом лікаря, робота з тягою та реабілітаційна програма з груповою й індивідуальною терапією. Після курсу пацієнт отримує план профілактики зриву.‖Безопасная детоксикация под наблюдением врача, работа с тягой и реабилитационная программа с групповой и индивидуальной терапией. После курса пациент получает план профилактики срыва.⟫'),
    ('⟪Лікування ігроманії (лудоманії)‖Лечение игромании (лудомании)⟫',
     '⟪Залежність від ставок, онлайн-казино та ігрових автоматів лікуємо психотерапевтично: індивідуальні сесії, групи підтримки, фінансові межі та робота з родиною.‖Зависимость от ставок, онлайн-казино и игровых автоматов лечим психотерапевтически: индивидуальные сессии, группы поддержки, финансовые границы и работа с семьёй.⟫'),
    ('⟪Анонімна наркологічна допомога: з чого почати‖Анонимная наркологическая помощь: с чего начать⟫',
     '⟪Зателефонуйте або залиште заявку — нарколог анонімно відповість на запитання, пояснить варіанти лікування і допоможе обрати безпечний формат. Перша розмова ні до чого не зобов’язує.‖Позвоните или оставьте заявку — нарколог анонимно ответит на вопросы, объяснит варианты лечения и поможет выбрать безопасный формат. Первый разговор ни к чему не обязывает.⟫'),
]


def seo_text():
    blocks = ''.join(
        f'<div style="display: flex; flex-direction: column; gap: 14px; padding-top: 24px; border-top: 1px solid {LINE}">'
        f'<h3 style="{FD}; font-size: 22px; font-weight: 500; letter-spacing: -.02em; line-height: 1.25; color: {INK}">{h}</h3>'
        f'<p style="font-size: 16px; line-height: 1.7; color: {MUTED}">{t}</p></div>' for h, t in SEO)
    return f'''<section id="about" aria-labelledby="about-title" style="background: {PAPER}; {SEC}">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 28px 80px; align-items: end">
      <div style="display: flex; flex-direction: column; gap: 28px">
        {eyebrow("⟪Про лікування‖О лечении⟫")}
        <h2 id="about-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(36px, 3.8vw, 72px); line-height: 1.02; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Наркологічна клініка RECOVERY‖Наркологическая клиника RECOVERY⟫ {em("⟪у Києві‖в Киеве⟫")}</h2>
      </div>
      <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.65; color: {MUTED}">⟪RECOVERY — приватний наркологічний і реабілітаційний центр у Києві. Допомагаємо людям з алкогольною, наркотичною та ігровою залежністю, а також їхнім родинам. Лікування проходить анонімно: вдома, амбулаторно або в стаціонарі в окремому будинку з садом.‖RECOVERY — частный наркологический и реабилитационный центр в Киеве. Помогаем людям с алкогольной, наркотической и игровой зависимостью, а также их семьям. Лечение проходит анонимно: на дому, амбулаторно или в стационаре в отдельном доме с садом.⟫</p>
    </div>
    <div style="margin-top: clamp(48px, 5vw, 72px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 44px 48px">{blocks}</div>
    {cta_strip("⟪Консультація нарколога — безкоштовно й анонімно‖Консультация нарколога — бесплатно и анонимно⟫", "⟪Зателефонуйте або залиште заявку: відповідаємо цілодобово, без вихідних.‖Позвоните или оставьте заявку: отвечаем круглосуточно, без выходных.⟫", False, ic="stetho")}
  </div>
</section>'''


# ---------------- BLOG ----------------
BLOG = [
    ('WRITE', '⟪Близьким‖Близким⟫', '⟪Як зрозуміти, що близькій людині потрібен нарколог‖Как понять, что близкому человеку нужен нарколог⟫', '⟪6 хв читання‖6 мин чтения⟫'),
    ('PHONE', '⟪Ігроманія‖Игромания⟫', '⟪Ігроманія: перші ознаки і що з цим робити‖Игромания: первые признаки и что с этим делать⟫', '⟪5 хв читання‖5 мин чтения⟫'),
    ('DROP', '⟪Алкоголізм‖Алкоголизм⟫', '⟪Що відбувається з організмом після запою‖Что происходит с организмом после запоя⟫', '⟪7 хв читання‖7 мин чтения⟫'),
]


def blog():
    cards = ''
    for k, cat, t, rt in BLOG:
        cards += f'''<article class="hv sr" style="display: flex; flex-direction: column; gap: 22px">
        <a href="#" class="zm" style="display: block; aspect-ratio: 4 / 3; border-radius: 30px">{img(k, "", "width: 100%; height: 100%; object-fit: cover")}</a>
        <div style="display: flex; align-items: center; gap: 14px; font-size: 14px; color: {MUTED}">
          <span style="display: inline-flex; align-items: center; height: 32px; padding: 0 12px; border-radius: 999px; background: {SAGE}; color: {GREEN_D}; font-weight: 600">{cat}</span>{rt}
        </div>
        <h3 style="{FD}; font-size: clamp(24px, 1.8vw, 32px); font-weight: 500; letter-spacing: -.025em; line-height: 1.15"><a href="#" class="ul" style="color: {INK}">{t}</a></h3>
      </article>'''
    return f'''<section id="blog" aria-labelledby="blog-title" style="{SEC}">
  <div style="{WRAP}">
    <div style="display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 28px 60px">
      <div style="display: flex; flex-direction: column; gap: 28px; max-width: 1100px">
        {eyebrow("⟪Блог‖Блог⟫")}
        <h2 id="blog-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Корисне для пацієнтів‖Полезное для пациентов⟫ {em("⟪і рідних‖и родных⟫")}</h2>
      </div>
      <div class="more-top"><a href="#" class="lnk lnk-all" style="display: inline-flex; align-items: center; gap: 10px; font-weight: 600; font-size: 17px; color: {INK}">⟪Усі статті‖Все статьи⟫<span class="ar" style="color: {GREEN}">{icon("arrowR", 20)}</span></a></div>
    </div>
    <div class="bslide" style="margin-top: clamp(48px, 5vw, 80px); display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 40px 20px">{cards}</div>
  </div>
</section>'''


# ---------------- CONTACTS + FORM ----------------
def contacts():
    opts = ['⟪Ще не визначився(-лась)‖Ещё не определился(-лась)⟫', '⟪Виклик нарколога додому‖Вызов нарколога на дом⟫',
            '⟪Виведення з запою‖Вывод из запоя⟫', '⟪Стаціонар‖Стационар⟫', '⟪Кодування‖Кодирование⟫',
            '⟪Лікування наркоманії‖Лечение наркомании⟫', '⟪Лікування ігроманії‖Лечение игромании⟫',
            '⟪Реабілітація‖Реабилитация⟫', '⟪Допомога родині‖Помощь семье⟫']
    op = ''.join(f'<option>{o}</option>' for o in opts)
    field = (f'width: 100%; height: 64px; padding: 0 22px; border-radius: 18px; border: 1px solid rgba(243,239,230,.22); '
             f'background: rgba(243,239,230,.06); color: {IVORY}; font-size: 17px')
    lab = 'font-size: 14px; font-weight: 600; color: rgba(243,239,230,.8)'

    def row(ic, label, val):
        return (f'<div style="display: flex; gap: 18px; padding: 22px 0; border-top: 1px solid {LINE}">'
                f'<span style="width: 48px; height: 48px; flex: none; border-radius: 50%; background: {SAGE}; color: {GREEN_D}; display: grid; place-items: center">{icon(ic, 20)}</span>'
                f'<div style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 14px; color: {MUTED}">{label}</span>{val}</div></div>')

    phones = f'<a href="{PHONE1_TEL}" class="hd" style="{FD}; font-size: 26px; font-weight: 500; letter-spacing: -.02em; color: {INK}">{PHONE1}</a>'
    return f'''<section id="contacts" aria-labelledby="contacts-title" style="{SEC}">
  <div style="{WRAP}; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 560px), 1fr)); gap: 56px 80px; align-items: start">
    <div style="display: flex; flex-direction: column; gap: 28px">
      {eyebrow("⟪Контакти‖Контакты⟫")}
      <h2 id="contacts-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(40px, 4.6vw, 88px); line-height: 1; letter-spacing: -.035em; color: {INK}; text-wrap: balance">⟪Зробіть перший крок‖Сделайте первый шаг⟫ {em("⟪сьогодні‖сегодня⟫")}</h2>
      <p style="font-size: clamp(17px, 1.2vw, 20px); line-height: 1.6; color: {MUTED}; max-width: 600px">⟪Залиште номер — нарколог передзвонить, анонімно відповість на запитання й підкаже, з чого почати.‖Оставьте номер — нарколог перезвонит, анонимно ответит на вопросы и подскажет, с чего начать.⟫</p>
      <div style="display: flex; flex-direction: column; border-bottom: 1px solid {LINE}">
        {row("phone", "⟪Телефон, цілодобово‖Телефон, круглосуточно⟫", phones)}
        {row("pin", "⟪Адреса‖Адрес⟫", f'<span style="font-size: 18px; font-weight: 500; color: {INK}">{ADDR}</span>{route_link()}')}
        {row("mail", "Email", f'<a href="mailto:{EMAIL}" class="hd" style="font-size: 18px; font-weight: 500; color: {INK}">{EMAIL}</a>')}
        {row("clock", "⟪Графік‖График⟫", f'<span style="font-size: 18px; font-weight: 500; color: {INK}">⟪Цілодобово, без вихідних‖Круглосуточно, без выходных⟫</span>')}
      </div>
      <div style="display: flex; align-items: center; gap: 16px"><span style="font-size: 15px; color: {MUTED}">⟪Пишіть у месенджери:‖Пишите в мессенджеры:⟫</span>{messengers(False, 44)}</div>
    </div>
    <div style="display: flex; flex-direction: column; gap: 16px">
      <form class="sr cform" aria-labelledby="form-title" style="display: flex; flex-direction: column; gap: 20px; padding: clamp(24px, 3vw, 52px); border-radius: clamp(26px, 3vw, 36px); background: {FOREST}; color: {IVORY}">
        <div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px 16px">
          <h3 id="form-title" style="{FD}; font-size: clamp(30px, 2.4vw, 44px); font-weight: 500; letter-spacing: -.035em; line-height: 1">⟪Передзвоніть мені‖Перезвоните мне⟫</h3>
          <span style="display: inline-flex; align-items: center; gap: 8px; font-size: 14px; color: {LIME}"><span class="pulse" style="width: 8px; height: 8px; border-radius: 50%; background: {LIME}"></span>⟪Онлайн‖Онлайн⟫</span>
        </div>
        <label style="display: flex; flex-direction: column; gap: 8px"><span style="{lab}">⟪Ваше ім’я‖Ваше имя⟫</span><input type="text" name="name" autocomplete="given-name" placeholder="⟪Можна не вказувати‖Можно не указывать⟫" style="{field}"></label>
        <label style="display: flex; flex-direction: column; gap: 8px"><span style="{lab}">⟪Телефон‖Телефон⟫</span><input type="tel" name="phone" autocomplete="tel" placeholder="+38 (0__) ___ __ __" style="{field}"></label>
        <label style="display: flex; flex-direction: column; gap: 8px"><span style="{lab}">⟪Що турбує‖Что беспокоит⟫</span><select name="topic" class="sel sel-d" style="{field}; appearance: none">{op}</select></label>
        <button type="button" class="btn btn-l" style="margin-top: 8px; display: inline-flex; align-items: center; justify-content: space-between; gap: 14px; height: 68px; padding: 0 10px 0 28px; border-radius: 999px; border: 0; background: {LIME}; color: {FOREST}; font-weight: 700; font-size: 17px">⟪Надіслати анонімно‖Отправить анонимно⟫<span class="ic" style="width: 48px; height: 48px; border-radius: 50%; background: {FOREST}; color: {LIME}; display: grid; place-items: center">{icon("arrow", 20, 1.8)}</span></button>
        <p style="display: flex; align-items: center; gap: 10px; font-size: 14px; color: rgba(243,239,230,.7)">{icon("shield", 18)}⟪Дані не передаються третім особам.‖Данные не передаются третьим лицам.⟫</p>
      </form>
      <div data-picture-slot style="width: 100%; aspect-ratio: 16 / 7; border-radius: 30px; background: {SAGE}; display: grid; place-items: center; color: {GREEN_D}; font-size: 15px; font-weight: 600">⟪Карта Google Maps — вул. Григорія Гуляницького, 29б‖Карта Google Maps — ул. Григория Гуляницкого, 29б⟫</div>
    </div>
  </div>
</section>'''


# ---------------- FINAL CTA ----------------
def final_cta():
    word = ''.join(f'<span style="display: inline-flex; align-items: center; gap: 48px; padding-right: 48px"><span>RECOVERY</span><span style="color: {LIME}; display: inline-flex">{icon("spark", 64, 1.2)}</span></span>' for _ in range(3))
    return f'''<section aria-labelledby="cta-title" style="background: {FOREST}; color: {IVORY}; padding-top: clamp(96px, 9vw, 170px); overflow: hidden; border-radius: clamp(28px, 3vw, 48px) clamp(28px, 3vw, 48px) 0 0">
  <div style="{WRAP}; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 32px">
    <p class="cta-eb" style="display: flex; flex-wrap: wrap; justify-content: center; gap: 6px 18px; font-size: 13px; line-height: 1.5; font-weight: 600; letter-spacing: .18em; text-transform: uppercase; color: {LIME}"><span>⟪Цілодобово‖Круглосуточно⟫</span><span aria-hidden="true">·</span><span>⟪Анонімно‖Анонимно⟫</span><span aria-hidden="true">·</span><span>⟪Без осуду‖Без осуждения⟫</span></p>
    <h2 id="cta-title" class="sr" style="{FD}; font-weight: 500; font-size: clamp(32px, 3vw, 56px); line-height: 1.08; letter-spacing: -.03em; max-width: 1100px; text-wrap: balance">⟪Один дзвінок — і ви вже не самі з цією проблемою‖Один звонок — и вы уже не одни с этой проблемой⟫</h2>
    <a href="{PHONE1_TEL}" class="big-tel sr" style="{FD}; font-size: clamp(54px, 10.5vw, 210px); font-weight: 400; line-height: .95; letter-spacing: -.055em; color: {IVORY}; white-space: nowrap">{PHONE1}</a>
    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 14px">
      {btn("⟪Замовити дзвінок‖Заказать звонок⟫", "#contacts", "lime")}
      <a href="#" class="btn chip-d" style="display: inline-flex; align-items: center; gap: 12px; height: 64px; padding: 0 28px; border-radius: 999px; border: 1px solid rgba(243,239,230,.3); color: {IVORY}; font-weight: 600">{icon("tg", 20)}⟪Написати в Telegram‖Написать в Telegram⟫</a>
    </div>
  </div>
  <div class="mq-wrap" aria-hidden="true" style="margin-top: clamp(80px, 8vw, 140px); overflow: hidden; padding-bottom: 12px">
    <div class="mq slow" style="display: flex; width: max-content; {FD}; font-size: clamp(80px, 14vw, 280px); font-weight: 500; letter-spacing: -.05em; line-height: .9; white-space: nowrap; color: transparent; -webkit-text-stroke: 1.5px rgba(197,224,122,.55)">
      <div style="display: flex">{word}</div><div style="display: flex">{word}</div>
    </div>
  </div>
</section>'''


# ---------------- FOOTER ----------------
FOOT = [
    ('⟪Вдома‖На дому⟫', ['⟪Виклик нарколога додому‖Вызов нарколога на дом⟫', '⟪Виведення з запою вдома‖Вывод из запоя на дому⟫', '⟪Крапельниця вдома‖Капельница на дому⟫', '⟪Кодування вдома‖Кодирование на дому⟫']),
    ('⟪Стаціонар‖Стационар⟫', ['⟪Наркологічний стаціонар‖Наркологический стационар⟫', '⟪Виведення з запою в стаціонарі‖Вывод из запоя в стационаре⟫', '⟪Детоксикація‖Детоксикация⟫', '⟪Умови проживання‖Условия проживания⟫']),
    ('⟪Амбулаторно‖Амбулаторно⟫', ['⟪Консультація нарколога‖Консультация нарколога⟫', '⟪Кодування від алкоголізму‖Кодирование от алкоголизма⟫', '⟪Кодування від наркоманії‖Кодирование от наркомании⟫', '⟪Лікування ігроманії‖Лечение игромании⟫']),
    ('⟪Реабілітація‖Реабилитация⟫', ['⟪Реабілітація алкозалежних‖Реабилитация алкозависимых⟫', '⟪Реабілітація наркозалежних‖Реабилитация наркозависимых⟫', '⟪Постреабілітаційна підтримка‖Постреабилитационная поддержка⟫', '⟪Допомога родині‖Помощь семье⟫']),
    ('⟪Про центр‖О центре⟫', ['⟪Лікарі‖Врачи⟫', '⟪Ціни‖Цены⟫', '⟪Відгуки‖Отзывы⟫', '⟪Блог‖Блог⟫', '⟪Контакти‖Контакты⟫']),
]


def footer():
    cols = ''
    for h, links in FOOT:
        ls = ''.join(f'<li><a href="#" class="ul" style="color: rgba(243,239,230,.78); font-size: 15.5px">{l}</a></li>' for l in links)
        cols += (f'<nav aria-label="{h}" style="display: flex; flex-direction: column; gap: 18px">'
                 f'<p style="font-size: 13px; font-weight: 600; letter-spacing: .16em; text-transform: uppercase; color: {LIME}">{h}</p>'
                 f'<ul style="display: flex; flex-direction: column; gap: 12px">{ls}</ul></nav>')
    return f'''<footer class="ftr" style="background: {NIGHT}; color: {IVORY}; padding-top: clamp(72px, 6vw, 110px); padding-bottom: 40px">
  <div style="{WRAP}">
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 190px), 1fr)); gap: 48px 40px">
      <div class="span2" style="display: flex; flex-direction: column; gap: 22px; max-width: 440px">
        {img("LOGO_DARK", "RECOVERY", "height: 48px; width: auto; align-self: flex-start")}
        <p style="font-size: 16px; line-height: 1.6; color: rgba(243,239,230,.72)">⟪Приватний наркологічний і реабілітаційний центр у Києві. Лікування алкоголізму, наркоманії та ігроманії — вдома, амбулаторно і в стаціонарі.‖Частный наркологический и реабилитационный центр в Киеве. Лечение алкоголизма, наркомании и игромании — на дому, амбулаторно и в стационаре.⟫</p>
        <a href="{PHONE1_TEL}" class="hl" style="{FD}; font-size: 30px; font-weight: 500; letter-spacing: -.02em; color: {IVORY}">{PHONE1}</a>
        <p style="font-size: 15px; color: rgba(243,239,230,.72)">{ADDR}</p>
        {messengers(True, 42)}
      </div>
      {cols}
    </div>
    <div style="margin-top: clamp(56px, 5vw, 88px); padding-top: 28px; border-top: 1px solid {LINE_D}; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 14px 32px; font-size: 14px; color: rgba(243,239,230,.62)">
      <p>© 2026 RECOVERY. ⟪ТОВ «Рікавері».‖ООО «Рикавери».⟫ <button type="button" data-zoom-open="license" class="lic-foot" style="padding: 0; border: 0; background: none; font: inherit; color: inherit; text-decoration: underline; text-underline-offset: 3px; text-decoration-color: rgba(243,239,230,.35); cursor: zoom-in">⟪Ліцензія МОЗ України № 1285 від 17.07.2023‖Лицензия МОЗ Украины № 1285 от 17.07.2023⟫</button>{img('LIC1', '⟪Ліцензія МОЗ України № 1285 від 17.07.2023 — с. 1‖Лицензия МОЗ Украины № 1285 от 17.07.2023 — с. 1⟫', 'display: none', attrs='data-zoom="license" loading="lazy" hidden')}{img('LIC2', '⟪Ліцензія МОЗ України № 1285 від 17.07.2023 — с. 2‖Лицензия МОЗ Украины № 1285 от 17.07.2023 — с. 2⟫', 'display: none', attrs='data-zoom="license" loading="lazy" hidden')}</p>
      <p>⟪Інформація на сайті не замінює консультацію лікаря. У разі загрози життю телефонуйте 103.‖Информация на сайте не заменяет консультацию врача. При угрозе жизни звоните 103.⟫</p>
      <a href="#" class="ul" style="color: rgba(243,239,230,.62)">⟪Політика конфіденційності‖Политика конфиденциальности⟫</a>
    </div>
  </div>
</footer>'''


def mobile_bar():
    return f'''<div class="mbar" style="position: fixed; left: 12px; right: 12px; bottom: 12px; z-index: 70; gap: 8px; padding: 8px; border-radius: 999px; background: {FOREST}; box-shadow: 0 20px 40px -20px rgba(0,0,0,.6)">
  <a href="{PHONE1_TEL}" style="flex: 1; display: inline-flex; align-items: center; justify-content: center; gap: 10px; height: 52px; border-radius: 999px; background: {LIME}; color: {FOREST}; font-weight: 700">{icon("phone", 18)}⟪Подзвонити‖Позвонить⟫</a>
  {''.join(f'<a href="{MSG_LINKS[k]}"{"" if k == "viber" else " target=\"_blank\" rel=\"noopener\""} aria-label="{lab}" style="width: 52px; height: 52px; flex: none; border-radius: 50%; display: grid; place-items: center; color: {IVORY}; box-shadow: inset 0 0 0 1px rgba(243,239,230,.24)">{icon(k, 20)}</a>' for k, lab in (("viber", "Viber"), ("wa", "WhatsApp"), ("tg", "Telegram")))}
</div>'''


def route_link(dark=False):
    col = LIME if dark else GREEN_D
    return (f'<a href="{ROUTE_URL}" target="_blank" rel="noopener" class="lnk route-lnk" style="margin-top: 6px; align-self: flex-start; display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 600; color: {col}">'
            f'{icon("pin", 16)}⟪Прокласти маршрут‖Проложить маршрут⟫<span class="ar">{icon("arrow", 16)}</span></a>')
