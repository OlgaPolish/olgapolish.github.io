# -*- coding: utf-8 -*-
"""Блог olhapolishchuk.de: список статей /<lang>/blog/ + страницы статей.
Запуск: python _build/build_blog.py   (после build_site.py), потом git push.
Новая статья: добавить словарь в POSTS (ключ = общий id, внутри — языки).
Разметка текста: абзацы через пустую строку; "## " — подзаголовок; "- " — пункт списка;
"> " — блок-подсказка; **жирный**; [текст](ссылка).
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_site as B  # noqa: E402

esc = B.esc

UI = {
    "de": dict(
        title="Blog: Google Maps & Website für Selbstständige | Olha Polishchuk",
        h1="Blog",
        lead="Ich erkläre in einfachen Worten, wie kleine Unternehmen in Deutschland über Google Kundschaft gewinnen: Profil in Google Maps, Website, Bewertungen.",
        desc="Artikel für Beauty-Studios, Salons, Cafés und Selbstständige in Deutschland: Google Maps, Website, Bewertungen, Impressum.",
        more="Weiterlesen →", home="Startseite", blog="Blog", min="Min. Lesezeit",
        cta_t="Soll ich mir Ihr Profil ansehen?",
        cta_p="Kostenlose Demo: In 2–3 Werktagen baue ich Ihre Webseite mit Ihren Fotos und schaue mir dabei Ihr Google-Profil an — mit 3–5 konkreten Schritten, was Sie verbessern können.",
        cta_b1="Kostenlose Demo anfordern", cta_b2="Checkliste: 10 Punkte",
        months=["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"],
    ),
    "uk": dict(
        title="Блог — Google Maps, сайти та клієнти для малого бізнесу в Німеччині",
        h1="Блог",
        lead="Пояснюю простими словами, як малому бізнесу в Німеччині отримувати клієнтів із Google: профіль на картах, сайт, відгуки.",
        desc="Статті для майстрів, салонів, кафе й самозайнятих у Німеччині: Google Maps, сайт-візитка, відгуки, Impressum.",
        more="Читати →", home="Головна", blog="Блог", min="хв читання",
        cta_t="Хочете, я перевірю ваш профіль?",
        cta_p="Безкоштовне демо: за 2–3 робочі дні зберу ваш сайт із вашими фото й заразом подивлюся ваш профіль у Google — з 3–5 конкретними кроками, що виправити.",
        cta_b1="Отримати безкоштовне демо", cta_b2="Чек-лист: 10 перевірок",
        months=["січня", "лютого", "березня", "квітня", "травня", "червня", "липня", "серпня", "вересня", "жовтня", "листопада", "грудня"],
    ),
    "ru": dict(
        title="Блог — Google Maps, сайты и клиенты для малого бизнеса в Германии",
        h1="Блог",
        lead="Объясняю простыми словами, как малому бизнесу в Германии получать клиентов из Google: профиль на картах, сайт, отзывы.",
        desc="Статьи для мастеров, салонов, кафе и самозанятых в Германии: Google Maps, сайт-визитка, отзывы, Impressum.",
        more="Читать →", home="Главная", blog="Блог", min="мин чтения",
        cta_t="Хотите, я проверю ваш профиль?",
        cta_p="Бесплатное демо: за 2–3 рабочих дня соберу ваш сайт с вашими фото и заодно посмотрю ваш профиль в Google — с 3–5 конкретными шагами, что исправить.",
        cta_b1="Получить бесплатное демо", cta_b2="Чек-лист: 10 проверок",
        months=["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"],
    ),
}

CHECKLIST = "checklist-google-maps.html"

POSTS = [
    {
        "date": "2026-10-28",
        "uk": dict(
            slug="chomu-vas-ne-znakhodyat-u-google-maps.html",
            title="Чому вас не знаходять у Google Maps: 7 причин, про які мовчать чек-листи",
            seo_title="Чому вас не знаходять у Google Maps: 7 причин | Olha Polishchuk",
            desc="Профіль заповнений, а клієнти не знаходять? Розбираю, як Google вирішує, кого показати на карті, і 7 причин, чому вас там немає — для бізнесу в Німеччині.",
            excerpt="Профіль заповнений, фото є — а дзвінків немає. Пояснюю, як Google обирає, кого показати на карті, і що заважає саме вам.",
            lead="Профіль у Google створений, фото завантажені, години роботи вказані — а нові клієнти так і не з'являються. Знайома ситуація? Найчастіше справа не в тому, що профіль «поганий», а в тому, як Google вирішує, кого показати. Розбираюся на прикладах малого бізнесу в Німеччині.",
            body="""## Як Google обирає, кого показати на карті

Google офіційно називає три головні фактори локального пошуку:

- **Відповідність** — наскільки ваш профіль відповідає тому, що людина шукає. Тут важать категорія, послуги, опис.
- **Відстань** — наскільки ви близько до людини або до місця, яке вона вказала в запиті.
- **Помітність** — наскільки ваш бізнес відомий: відгуки, оцінки, згадки на інших сайтах, ваш власний сайт.

Купити місце у звичайних результатах карт не можна. Але на кожен із трьох факторів можна вплинути — нижче конкретні причини і що з ними робити.

## 1. Ви шукаєте себе неправильно

Найпоширеніша помилка: власник вводить у Google назву свого салону, бачить себе — і вирішує, що все гаразд. Або навпаки, шукає «манікюр» зі свого дому, бачить себе першою — і дивується, чому немає клієнтів.

Клієнти шукають не вашу назву, а послугу: **«Maniküre Benrath»**, **«Friseur in der Nähe»**, **«Kosmetikstudio Düsseldorf»**. І шукають зі своєї точки, а не з вашої кухні. До того ж Google підлаштовує результати під історію пошуку власника.

> **Як перевірити:** відкрийте вікно інкогніто й пошукайте 3–4 запити німецькою — так, як шукав би клієнт, який вас не знає. Ще краще — попросіть знайому з іншого району зробити те саме й надіслати скриншот.

## 2. Основна категорія не та

Категорія — найсильніший сигнал відповідності. Якщо ви робите манікюр, а основна категорія стоїть «Kosmetikstudio» чи «Schönheitssalon», Google показуватиме вас на запит «манікюр» гірше, ніж студію з категорією «Nagelstudio».

Основна категорія має бути **найточнішою** назвою того, що приносить вам більшість грошей. Додаткові категорії — для інших послуг. Не додавайте категорії «про запас»: це розмиває профіль.

## 3. Відстань, яку не обійти

Якщо клієнт шукає «Nagelstudio» у Бенраті, а ви в Гаррате, конкурент поруч із ним майже завжди буде вище. Це не помилка, а логіка Google: людині зручніше йти поруч.

Що можна зробити:

- Вказати реальну адресу, а не абонентську скриньку чи адресу знайомих — за це профіль можуть заблокувати.
- Якщо ви їздите до клієнтів, налаштувати **зону обслуговування** (райони або міста).
- Додати в опис і на сайт назви районів, де ви працюєте, — це підсилює відповідність для запитів із назвою району.

## 4. Відгуків мало — або вони старі

12 відгуків два роки тому важать менше, ніж 12 відгуків за останні пів року. Google і клієнти дивляться, чи бізнес «живий» зараз.

Не треба сотні — треба **регулярність**: 2–4 нових відгуки на місяць уже помітні. Просіть одразу після вдалого візиту, коли клієнтка задоволена, і давайте пряме посилання або QR-код. І відповідайте на кожен відгук — і хороший, і поганий.

> **Важливо:** не купуйте відгуки й не просіть друзів писати «від клієнтів». Google видаляє такі відгуки, а в Німеччині фейкові відгуки ще й порушують закон про конкуренцію.

## 5. Ваші дані різняться в інтернеті

Назва, адреса й телефон (по-англійськи кажуть NAP — name, address, phone) мають бути **однаковими скрізь**: у Google-профілі, на сайті, в Instagram, на Facebook, у каталогах на кшталт Das Örtliche чи Gelbe Seiten.

Якщо в Google «Studio Anna», на сайті «Anna Nails & Beauty», а в старому каталозі — колишня адреса й інший телефон, Google менше довіряє даним і обережніше показує вас. Пройдіться по всіх місцях, де ви є, і вирівняйте дані до однієї версії.

## 6. Немає сайту — або він мовчить

Сайт — один із сигналів помітності. Але навіть коли сайт є, він часто не допомагає: одна сторінка з логотипом, без переліку послуг, без адреси, без німецьких слів, які шукають клієнти.

[Сайт, що працює на карти](/uk/sait-vizytka-dlia-maistra-manikiuru.html), — це:

- послуги й ціни **текстом**, а не лише картинкою;
- та сама назва, адреса й телефон, що й у профілі;
- райони, де ви працюєте;
- обов'язковий [Impressum і Datenschutz](/uk/blog/impressum-i-datenschutz-dlia-maistra.html).

Якщо у вас [тільки Instagram](/uk/blog/tilky-instagram-tse-orenda.html) — це краще, ніж нічого, але Google значно гірше «читає» Instagram, ніж звичайний сайт.

## 7. Профіль порушує правила — і Google його приглушує

Деякі «хитрощі» дають протилежний ефект:

- **Ключові слова в назві.** «Anna Nails — Maniküre Pediküre Gel Düsseldorf günstig» замість назви з вивіски. Конкуренти можуть поскаржитися, і Google змінить назву або заблокує профіль.
- **Два профілі** на один бізнес (наприклад, старий і новий після переїзду). Вони конкурують між собою — дублікат треба видалити або об'єднати.
- **Віртуальний офіс** чи адреса, де вас насправді немає.

Якщо профіль раптом зник із карти або з'явилася позначка про призупинення — це окрема історія, і з нею краще не тягнути.

## З чого почати сьогодні

1. Перевірте себе в режимі інкогніто за 3–4 запитами клієнтів.
2. Подивіться основну категорію — чи вона найточніша.
3. Порівняйте назву, адресу й телефон у Google, на сайті та в Instagram.
4. Попросіть відгук у трьох останніх задоволених клієнтів.

Детальну покрокову перевірку профілю я зібрала в [безкоштовному чек-листі з 10 пунктів](/uk/checklist-google-maps.html) — його можна роздрукувати й пройти за вечір.
""",
        ),
        "ru": dict(
            slug="pochemu-vas-ne-nakhodyat-v-google-maps.html",
            title="Почему вас не находят в Google Maps: 7 причин, о которых молчат чек-листы",
            seo_title="Почему вас не находят в Google Maps: 7 причин | Olha Polishchuk",
            desc="Профиль заполнен, а клиенты не находят? Разбираю, как Google решает, кого показать на карте, и 7 причин, почему вас там нет — для бизнеса в Германии.",
            excerpt="Профиль заполнен, фото есть — а звонков нет. Объясняю, как Google выбирает, кого показать на карте, и что мешает именно вам.",
            lead="Профиль в Google создан, фото загружены, часы работы указаны — а новые клиенты так и не появляются. Знакомая ситуация? Чаще всего дело не в том, что профиль «плохой», а в том, как Google решает, кого показать. Разбираюсь на примерах малого бизнеса в Германии.",
            body="""## Как Google выбирает, кого показать на карте

Google официально называет три главных фактора локального поиска:

- **Соответствие** — насколько ваш профиль совпадает с тем, что ищет человек. Здесь важны категория, услуги, описание.
- **Расстояние** — насколько вы близко к человеку или к месту, которое он указал в запросе.
- **Известность** — насколько ваш бизнес заметен: отзывы, оценки, упоминания на других сайтах, ваш собственный сайт.

Купить место в обычных результатах карт нельзя. Но на каждый из трёх факторов можно повлиять — ниже конкретные причины и что с ними делать.

## 1. Вы ищете себя неправильно

Самая частая ошибка: владелец вводит в Google название своего салона, видит себя — и решает, что всё в порядке. Или наоборот, ищет «маникюр» из дома, видит себя первой — и удивляется, почему нет клиентов.

Клиенты ищут не ваше название, а услугу: **«Maniküre Benrath»**, **«Friseur in der Nähe»**, **«Kosmetikstudio Düsseldorf»**. И ищут из своей точки, а не с вашей кухни. К тому же Google подстраивает результаты под историю поиска владельца.

> **Как проверить:** откройте окно инкогнито и поищите 3–4 запроса на немецком — так, как искал бы клиент, который вас не знает. Ещё лучше — попросите знакомую из другого района сделать то же самое и прислать скриншот.

## 2. Основная категория не та

Категория — самый сильный сигнал соответствия. Если вы делаете маникюр, а основная категория стоит «Kosmetikstudio» или «Schönheitssalon», Google будет показывать вас по запросу «маникюр» хуже, чем студию с категорией «Nagelstudio».

Основная категория должна быть **самым точным** названием того, что приносит вам больше всего денег. Дополнительные категории — для остальных услуг. Не добавляйте категории «про запас»: это размывает профиль.

## 3. Расстояние, которое не обойти

Если клиент ищет «Nagelstudio» в Бенрате, а вы в Гаррате, конкурент рядом с ним почти всегда будет выше. Это не ошибка, а логика Google: человеку удобнее идти рядом.

Что можно сделать:

- Указать реальный адрес, а не абонентский ящик или адрес знакомых — за это профиль могут заблокировать.
- Если вы ездите к клиентам, настроить **зону обслуживания** (районы или города).
- Добавить в описание и на сайт названия районов, где вы работаете, — это усиливает соответствие для запросов с названием района.

## 4. Отзывов мало — или они старые

12 отзывов двухлетней давности весят меньше, чем 12 отзывов за последние полгода. Google и клиенты смотрят, «живой» ли бизнес сейчас.

Не нужны сотни — нужна **регулярность**: 2–4 новых отзыва в месяц уже заметны. Просите сразу после удачного визита, когда клиентка довольна, и давайте прямую ссылку или QR-код. И отвечайте на каждый отзыв — и хороший, и плохой.

> **Важно:** не покупайте отзывы и не просите друзей писать «от клиентов». Google удаляет такие отзывы, а в Германии фейковые отзывы ещё и нарушают закон о конкуренции.

## 5. Ваши данные расходятся в интернете

Название, адрес и телефон (по-английски говорят NAP — name, address, phone) должны быть **одинаковыми везде**: в Google-профиле, на сайте, в Instagram, на Facebook, в каталогах вроде Das Örtliche или Gelbe Seiten.

Если в Google «Studio Anna», на сайте «Anna Nails & Beauty», а в старом каталоге — прежний адрес и другой телефон, Google меньше доверяет данным и осторожнее вас показывает. Пройдитесь по всем местам, где вы есть, и выровняйте данные к одной версии.

## 6. Нет сайта — или он молчит

Сайт — один из сигналов известности. Но даже когда сайт есть, он часто не помогает: одна страница с логотипом, без списка услуг, без адреса, без немецких слов, которые ищут клиенты.

[Сайт, который работает на карты](/ru/sait-vizitka-dlya-mastera-manikyura.html), — это:

- услуги и цены **текстом**, а не только картинкой;
- то же название, адрес и телефон, что и в профиле;
- районы, где вы работаете;
- обязательные [Impressum и Datenschutz](/ru/blog/impressum-i-datenschutz-dlya-mastera.html).

Если у вас [только Instagram](/ru/blog/tolko-instagram-eto-arenda.html) — это лучше, чем ничего, но Google заметно хуже «читает» Instagram, чем обычный сайт.

## 7. Профиль нарушает правила — и Google его приглушает

Некоторые «хитрости» дают обратный эффект:

- **Ключевые слова в названии.** «Anna Nails — Maniküre Pediküre Gel Düsseldorf günstig» вместо названия с вывески. Конкуренты могут пожаловаться, и Google изменит название или заблокирует профиль.
- **Два профиля** на один бизнес (например, старый и новый после переезда). Они конкурируют между собой — дубликат нужно удалить или объединить.
- **Виртуальный офис** или адрес, где вас на самом деле нет.

Если профиль вдруг пропал с карты или появилась пометка о приостановке — это отдельная история, и с ней лучше не тянуть.

## С чего начать сегодня

1. Проверьте себя в режиме инкогнито по 3–4 запросам клиентов.
2. Посмотрите основную категорию — самая ли она точная.
3. Сравните название, адрес и телефон в Google, на сайте и в Instagram.
4. Попросите отзыв у трёх последних довольных клиентов.

Подробную пошаговую проверку профиля я собрала в [бесплатном чек-листе из 10 пунктов](/ru/checklist-google-maps.html) — его можно распечатать и пройти за вечер.
""",
        ),
    },
]

# Добавлено 07.11.2026: DE-версия статьи про Google Maps и статья «Только Instagram — это аренда» (RU/UK/DE)
from blog_posts_2026_11 import DE_GOOGLE_MAPS, INSTAGRAM_POST  # noqa: E402
POSTS[0]["de"] = DE_GOOGLE_MAPS
POSTS.append(INSTAGRAM_POST)

# Добавлено 20.11.2026: «Tilda или заказать сайт» (RU/UK/DE)
from blog_posts_tilda import TILDA_POST  # noqa: E402
POSTS.append(TILDA_POST)

# Добавлено 24.11.2026: «Impressum и Datenschutz для мастера маникюра и косметолога» (RU/UK/DE)
from blog_posts_impressum import IMPRESSUM_POST  # noqa: E402
POSTS.append(IMPRESSUM_POST)

# Статья «Ответы на отзывы в Google» (14.12.2026) — RU/UK/DE в отдельном файле
from blog_posts_otzyvy import OTZYVY_POST  # noqa: E402
POSTS.append(OTZYVY_POST)

# Лид-магнит «Работа после работы» (17.12.2026) — только RU, чек-лист + калькулятор, не в RSS
from blog_posts_rabota import RABOTA_POST  # noqa: E402
POSTS.append(RABOTA_POST)

# Доп. стили блога: картинки и таблицы в статьях
HEADER = "/images/blog/blog-header.jpg"  # фото-шапка списка статей (Canva, 2:1)
DEKO = "/images/blog/blog-deko.png"  # иллюстрация в списке статей; исходник — blog-deko.svg рядом

BLOG_CSS = """.blog-cover{margin:0 0 34px;border-radius:18px;overflow:hidden;aspect-ratio:2.6/1;box-shadow:0 18px 50px rgba(30,42,74,.12)}
.blog-cover img{width:100%;height:100%;object-fit:cover;display:block}
@media(max-width:600px){.blog-cover{aspect-ratio:16/10;margin-bottom:26px}.blog-cover img{object-position:45% 50%}}
.blog-layout{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:56px;align-items:start}
.blog-deko{position:sticky;top:96px;padding:56px 0 88px}
.blog-deko img{width:300px;height:auto;display:block;filter:drop-shadow(0 18px 40px rgba(30,42,74,.10))}
@media(max-width:900px){.blog-layout{display:block}.blog-deko{display:none}}
article.post figure{margin:28px 0 30px}
article.post figure img{width:100%;height:auto;display:block;border-radius:10px;border:1px solid var(--line)}
article.post figcaption{font-size:13.5px;color:var(--ink-soft);margin-top:8px}
.tbl-wrap{overflow-x:auto;margin:0 0 22px}
article.post table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5;min-width:520px}
article.post th,article.post td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}
article.post thead th{font-weight:600;background:var(--bg-soft)}
article.post tbody th{font-weight:600;color:var(--ink);width:26%}
@media(max-width:560px){article.post table{min-width:0;font-size:14px}article.post th,article.post td{padding:9px 6px}}
"""


def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a class="inl" href="\2">\1</a>', s)
    return s


def md(text):
    out = []
    for block in [b.strip() for b in text.strip().split("\n\n") if b.strip()]:
        lines = block.split("\n")
        m = re.match(r"^!\[(.*?)\]\((.+?)\)$", block)
        if block.startswith("<"):   # готовый HTML (интерактивные блоки, 17.12.2026) — как есть
            out.append(block)
        elif m:
            out.append('<figure>%s</figure>' % B.pic(m.group(2), 1200, 630, m.group(1), (600, 1200), "(max-width:760px) 92vw, 720px"))
        elif all(l.startswith("|") for l in lines):
            rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
            th = "".join("<th>%s</th>" % inline(c) for c in rows[0])
            body = "".join("<tr><th scope=\"row\">%s</th>%s</tr>" % (inline(r[0]), "".join("<td>%s</td>" % inline(c) for c in r[1:])) for r in rows[1:])
            out.append('<div class="tbl-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, body))
        elif block.startswith("## "):
            out.append("<h2>%s</h2>" % inline(block[3:]))
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(l[2:]) for l in lines))
        elif all(re.match(r"\d+\. ", l) for l in lines):
            out.append("<ol style=\"margin:0 0 18px 22px\">%s</ol>" % "".join("<li>%s</li>" % inline(re.sub(r"^\d+\. ", "", l)) for l in lines))
        elif block.startswith("> "):
            out.append('<div class="tip"><p>%s</p></div>' % inline(" ".join(l[2:] if l.startswith("> ") else l for l in lines)))
        else:
            out.append("<p>%s</p>" % inline(" ".join(lines)))
    return "\n".join(out)


def words(text):
    return len(re.findall(r"\w+", text))


def nice_date(d, lang):
    y, m, dd = d.split("-")
    if lang == "de":
        return "%d. %s %s" % (int(dd), UI[lang]["months"][int(m) - 1], y)
    return "%d %s %s" % (int(dd), UI[lang]["months"][int(m) - 1], y)


def head(lang, title, desc, url, alts, extra="", og_img="images/olha-portrait.jpg"):
    o = ['<!DOCTYPE html>\n<html lang="%s">\n<head>\n<meta charset="UTF-8">\n<link rel="icon" href="/favicon.ico" sizes="48x48">\n<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n<link rel="manifest" href="/site.webmanifest">\n' % lang,
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n',
         '<title>%s</title>\n<meta name="description" content="%s">\n' % (esc(title), esc(desc)),
         '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n' % (esc(title), esc(desc)),
         '<meta property="og:url" content="%s">\n<meta property="og:image" content="%s%s">\n' % (url, B.SITE, og_img),
         '<meta property="og:locale" content="%s">\n<link rel="canonical" href="%s">\n' % (B.LOCALE[lang], url)]
    for l2, u in alts.items():
        o.append('<link rel="alternate" hreflang="%s" href="%s">\n' % (l2, u))
    o.append('<link rel="alternate" type="application/rss+xml" title="%s" href="%s">\n' % (esc(FEED_TITLE[lang]), feed_url(lang)))
    o.append(extra)
    o.append('<style>\n' + B.FONTS + B.CSS + BLOG_CSS + '</style>\n' + B.analytics_html() + '</head>\n<body>\n\n')
    return "".join(o)


def tail(lang):
    return B.footer_html() + B.wa_float(lang) + B.BURGER_JS + '</body>\n</html>\n'


def render_index(lang):
    u = UI[lang]
    url = B.SITE + B.PATHS[lang] + "blog/"
    alts = {l2: B.SITE + B.PATHS[l2] + "blog/" for l2 in B.BLOG_LANGS}
    alts["x-default"] = alts["de"]
    hdr_alt = {l2: "/" + B.PATHS[l2] + "blog/" for l2 in B.BLOG_LANGS}
    o = [head(lang, u["title"], u["desc"], url, alts), B.header_html(lang, home=False, alt_paths=hdr_alt, current="blog")]
    # Двухколонка: слева заголовок + статьи, справа декоративная иллюстрация (на телефоне скрыта и не скачивается)
    o.append('<main id="inhalt" tabindex="-1">\n<div class="wrap blog-layout">\n<div class="blog-main">\n')
    head_img = ""
    if os.path.exists(os.path.join(B._ROOT, HEADER.lstrip("/"))):  # шапка появляется, только когда файл лежит в images/blog/
        head_img = '<div class="blog-cover">%s</div>' % B.pic(HEADER, 1600, 800, "", (800, 1600), "(max-width:900px) 92vw, 820px", 'fetchpriority="high" decoding="async"')
    o.append('<section class="blog-hero">%s<div class="sec-label">%s</div><h1>%s</h1><p>%s</p></section>\n' % (head_img, esc(u["blog"]), esc(u["h1"]), esc(u["lead"])))
    o.append('<div class="post-list">\n')
    for p in sorted(POSTS, key=lambda x: x["date"], reverse=True):
        if lang not in p:
            continue
        a = p[lang]
        mins = a.get("mins") or max(1, round(words(a["body"]) / 180))
        o.append('<a class="post-card" href="/%sblog/%s"><div class="post-meta">%s · %d %s</div><h2>%s</h2><p>%s</p><span class="post-more">%s</span></a>\n' % (
            B.PATHS[lang], a["slug"], nice_date(p["date"], lang), mins, u["min"], esc(a["title"]), esc(a["excerpt"]), u["more"]))
    o.append('</div>\n</div>\n')
    o.append('<aside class="blog-deko" aria-hidden="true">%s</aside>\n' % B.pic(DEKO, 600, 1400, "", (300, 600), "300px", hide_below=900))
    o.append('</div>\n</main>\n')
    o.append(tail(lang))
    return "".join(o)


# «Читайте также» (28.11.2026): до 3 соседних статей на том же языке + ссылка на услуги
RELATED = {
    "de": dict(t="Weitere Artikel", svc="Pakete & Preise ansehen →"),
    "uk": dict(t="Читайте також", svc="Пакети й ціни →"),
    "ru": dict(t="Читайте также", svc="Пакеты и цены →"),
}


def related_html(p, lang, limit=3):
    r = RELATED[lang]
    others = [q for q in sorted(POSTS, key=lambda x: x["date"], reverse=True) if q is not p and lang in q][:limit]
    o = ['<nav class="post-related" aria-label="%s"><h2>%s</h2><ul>\n' % (esc(r["t"]), esc(r["t"]))]
    for q in others:
        o.append('<li><a href="/%sblog/%s">%s</a></li>\n' % (B.PATHS[lang], q[lang]["slug"], esc(q[lang]["title"])))
    o.append('</ul><p class="rel-svc"><a href="/%s#pakete">%s</a></p></nav>\n' % (B.PATHS[lang], esc(r["svc"])))
    return "".join(o)


def render_post(p, lang):
    u = UI[lang]
    a = p[lang]
    url = B.SITE + B.PATHS[lang] + "blog/" + a["slug"]
    alts = {l2: B.SITE + B.PATHS[l2] + "blog/" + p[l2]["slug"] for l2 in B.BLOG_LANGS if l2 in p}
    if "de" in alts:
        alts["x-default"] = alts["de"]
    hdr_alt = {l2: "/" + B.PATHS[l2] + "blog/" + p[l2]["slug"] for l2 in B.BLOG_LANGS if l2 in p}
    for l2 in ("de", "uk", "ru"):
        hdr_alt.setdefault(l2, "/" + B.PATHS[l2])
    og_img = p.get("image", {}).get(lang, "images/olha-portrait.jpg")
    ld = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": a["title"], "description": a["desc"], "inLanguage": lang,
        "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
        "mainEntityOfPage": url, "image": B.SITE + og_img,
        "author": {"@type": "Person", "name": "Olha Polishchuk", "url": B.SITE + B.PATHS[lang]},
        "publisher": {"@type": "Person", "name": "Olha Polishchuk"},
    }
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": u["home"], "item": B.SITE + B.PATHS[lang]},
        {"@type": "ListItem", "position": 2, "name": u["blog"], "item": B.SITE + B.PATHS[lang] + "blog/"},
        {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}
    extra = ('<style>%s</style>\n' % p["css"] if p.get("css") else "") + '<meta property="og:type" content="article">\n<script type="application/ld+json">%s</script>\n<script type="application/ld+json">%s</script>\n' % (
        json.dumps(ld, ensure_ascii=False), json.dumps(crumbs, ensure_ascii=False))
    mins = a.get("mins") or max(1, round(words(a["body"]) / 180))
    o = [head(lang, a["seo_title"], a["desc"], url, alts, extra, og_img), B.header_html(lang, home=False, alt_paths=hdr_alt, current="blog")]
    o.append('<main id="inhalt" tabindex="-1">\n<article class="post">\n')
    o.append('<nav class="crumbs" aria-label="Breadcrumb"><a href="/%s">%s</a> / <a href="/%sblog/">%s</a></nav>\n' % (B.PATHS[lang], esc(u["home"]), B.PATHS[lang], esc(u["blog"])))
    o.append('<div class="post-meta">%s · %d %s</div>\n<h1>%s</h1>\n<p class="lead">%s</p>\n' % (
        nice_date(p["date"], lang), mins, u["min"], esc(a["title"]), esc(a["lead"])))
    o.append(md(a["body"]) + "\n")
    if not p.get("no_cta"):
        o.append('<div class="post-cta"><h2>%s</h2><p>%s</p><div class="btns"><a class="b1" href="/%s#contact">%s</a><a class="b2" href="/%s%s">%s</a></div></div>\n' % (
            esc(u["cta_t"]), esc(u["cta_p"]), B.PATHS[lang], esc(u["cta_b1"]), B.PATHS[lang], CHECKLIST, esc(u["cta_b2"])))
    o.append(related_html(p, lang))
    o.append('</article>\n</main>\n')
    o.append(p.get("js", ""))
    o.append(tail(lang))
    return "".join(o).replace(" €", " €")


# RSS-лента для Pinterest (Auto-publish) и читалок, 06.12.2026.
# Адреса: /feed.xml (DE), /uk/feed.xml, /ru/feed.xml. Пересобирается вместе с блогом.
# Картинка пина берётся так: images/blog/pin/<slug без .html>.jpg (или .png), если файл есть;
# иначе картинка статьи ("image"); иначе вертикальный портрет. Для Pinterest лучше 1000×1500 (2:3).
FEED_TITLE = {
    "de": "Olha Polishchuk – Blog: Google Maps & Website für Selbstständige",
    "uk": "Olha Polishchuk — блог: Google Maps і сайти для малого бізнесу",
    "ru": "Olha Polishchuk — блог: Google Maps и сайты для малого бизнеса",
}
PIN_DIR = "images/blog/pin"
DEFAULT_PIN = "images/olha-portrait.jpg"


def feed_url(lang):
    return B.SITE + B.PATHS[lang] + "feed.xml"


def pin_image(p, lang):
    stem = os.path.splitext(p[lang]["slug"])[0]
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        rel = "%s/%s%s" % (PIN_DIR, stem, ext)
        if os.path.exists(os.path.join(B._ROOT, rel)):
            return rel
    return p.get("image", {}).get(lang, DEFAULT_PIN)


def rfc822(d):
    import datetime
    from email.utils import format_datetime
    y, m, dd = (int(x) for x in d.split("-"))
    return format_datetime(datetime.datetime(y, m, dd, 9, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=1))))


def x(s):
    return html.escape(s, quote=True)


def render_feed(lang):
    u = UI[lang]
    mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
    posts = sorted([p for p in POSTS if lang in p and not p.get("no_feed")], key=lambda q: q["date"], reverse=True)
    last = max(p.get("updated", p["date"]) for p in posts)
    o = ['<?xml version="1.0" encoding="UTF-8"?>\n',
         '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:media="http://search.yahoo.com/mrss/">\n<channel>\n',
         '<title>%s</title>\n<link>%s</link>\n<description>%s</description>\n' % (x(FEED_TITLE[lang]), B.SITE + B.PATHS[lang] + "blog/", x(u["desc"])),
         '<language>%s</language>\n<lastBuildDate>%s</lastBuildDate>\n' % (B.LOCALE[lang].replace("_", "-").lower(), rfc822(last)),
         '<atom:link href="%s" rel="self" type="application/rss+xml"/>\n' % feed_url(lang),
         '<image><url>%sicon-512.png</url><title>%s</title><link>%s</link></image>\n' % (B.SITE, x(FEED_TITLE[lang]), B.SITE + B.PATHS[lang] + "blog/")]
    for p in posts:
        a = p[lang]
        url = B.SITE + B.PATHS[lang] + "blog/" + a["slug"]
        img = pin_image(p, lang)
        full = os.path.join(B._ROOT, img)
        size = os.path.getsize(full) if os.path.exists(full) else 0
        typ = mime.get(os.path.splitext(img)[1].lower(), "image/jpeg")
        o.append('<item>\n<title>%s</title>\n<link>%s</link>\n<guid isPermaLink="true">%s</guid>\n<pubDate>%s</pubDate>\n' % (x(a["title"]), url, url, rfc822(p["date"])))
        o.append('<description>%s</description>\n' % x(a["desc"]))
        o.append('<enclosure url="%s" length="%d" type="%s"/>\n<media:content url="%s" medium="image" type="%s"/>\n' % (B.SITE + img, size, typ, B.SITE + img, typ))
        o.append('</item>\n')
    o.append('</channel>\n</rss>\n')
    return "".join(o)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    for lang in B.BLOG_LANGS:
        d = os.path.join(root, B.PATHS[lang], "blog")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render_index(lang))
        with open(os.path.join(root, B.PATHS[lang], "feed.xml"), "w", encoding="utf-8", newline="\n") as f:
            f.write(render_feed(lang))
        print("ok", lang, "feed.xml")
        print("ok", lang, "blog/index.html")
        for p in POSTS:
            if lang in p:
                with open(os.path.join(d, p[lang]["slug"]), "w", encoding="utf-8", newline="\n") as f:
                    f.write(render_post(p, lang))
                print("ok", lang, "blog/" + p[lang]["slug"])


if __name__ == "__main__":
    main()
