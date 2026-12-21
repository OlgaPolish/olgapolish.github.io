"""Блок «Пакеты и цены» — «Старт 19 €/мес + опции» с калькулятором (21.12.2026).

Задание: Uslugi/zadanie-MySite-2026-12-21-ceny-konstruktor.md. Утверждённый черновик RU: Claude outputs/preise-baukasten-RU.html.
Подключается из build_site.py вместо redesign.packages_html. Блок «После запуска» (Pflege/Wachstum) берётся из redesign.RD.

ВСЕ ЦЕНЫ — в PRICES ниже (одни на три языка). Тексты — в TX[lang].
"""
import html
import json

PRICES = {
    "monthly": 19,          # «Старт под ключ», €/мес
    "minTerm": 12,          # минимальный срок, мес.
    "pkgSite": 450,         # «Свой сайт», разово
    "pkgSiteGoogle": 550,   # «Сайт + Google-профиль», разово
    "gbpOnly": 150,         # только Google-профиль (строка под пакетами)
    "upsellFrom": 250,      # порог подсказки «выгоднее пакет» (сумма опций без Google-профиля и 3-го языка)
    "laterLang": 100,       # новый язык позже — по прайсу правок
    # inPkg: входит в «Свой сайт»; google: это Google-профиль; needs: показывать только если выбрана другая опция
    "options": [
        {"id": "lang2", "price": 79, "inPkg": True},
        {"id": "lang3", "price": 49, "needs": "lang2"},
        {"id": "design", "price": 99, "inPkg": True},
        {"id": "more", "price": 59, "inPkg": True},
        {"id": "seo", "price": 79, "inPkg": True},
        {"id": "book", "price": 149, "inPkg": True},
        {"id": "gsc", "price": 49, "inPkg": True},
        {"id": "round2", "price": 29, "inPkg": True},
        {"id": "gbp", "price": 150, "google": True},
    ],
}

TX = {
    "ru": dict(
        label="Пакеты и цены", title="Сайт от {m} € в месяц — <em>или свой навсегда</em>",
        sub="Начните с подписки без стартового взноса и добавьте то, что нужно именно вам. Или купите сайт один раз — без ежемесячной оплаты.",
        common=["Бесплатное демо до оплаты", "Общаемся по-русски или по-украински", "Домен на ваше имя", "Impressum и Datenschutz", "Цены без НДС и окончательные"],
        st_tag="Основа", st_name="Старт под ключ", per_month="/ мес.",
        st_year="или <b>{y} € сразу за год</b> — одним платежом, без ежемесячных списаний",
        st_start="<b>0 € стартовый взнос.</b> Минимальный срок {t} месяцев, потом отмена в любой момент.",
        st_desc="Делаю я — из вашего демо:",
        st_items=["одна страница, 5 разделов: обо мне · услуги и цены · фото · отзывы · контакты",
                  "готовый бьюти-шаблон: меняю цвета и фото под вас", "один язык — немецкий", "кнопка WhatsApp",
                  "домен .de на ваше имя, хостинг и SSL", "Impressum и Datenschutz",
                  "1 мелкая правка в месяц от меня (текст, цена, часы, фото) — и сами можете менять по ссылке"],
        st_rent="Сайт в аренду: работает, пока действует подписка.", st_add="+ Добавить опции",
        c_title="Соберите свой сайт", c_sub="Добавьте к «Старту» то, что нужно именно вам. Опции оплачиваются один раз при запуске.",
        c_open="Выбрать опции", c_close="Свернуть опции", c_count="{n} опций по желанию", c_sel="выбрано опций: {n}",
        opts={"lang2": ("Второй язык (RU или UA)", "весь сайт на 2 языках, с переключателем"),
              "lang3": ("Третий язык", "DE + RU + UA"),
              "design": ("Дизайн под студию", "свои цвета и шрифты, большое меню, «вау»-эффекты"),
              "more": ("+3 раздела (до 8)", "акции, сертификат, «до/после», FAQ, обучение"),
              "seo": ("SEO-тексты (чтобы вас находил Google)", "тексты на немецком с запросами вроде «Nagelstudio Düsseldorf»"),
              "book": ("Онлайн-запись", "подбор программы, настройка, перенос базы клиенток"),
              "gsc": ("Сайт в Google + статистика", "сообщу Google о вашем сайте, чтобы он быстрее появился в поиске, и вы будете видеть, сколько людей к вам заходит и что они ищут"),
              "round2": ("Переделка после просмотра", "посмотрели сайт — и хочется по-другому? Ещё раз переделаю цвета, фото и тексты под ваше новое видение и сверю с вами перед запуском"),
              "gbp": ("Google-профиль", "профиль на Google Картах")},
        c_fine="Цены при запуске. Добавить позже — по прайсу правок (например, новый язык — {l} €).",
        c_prog="До полного пакета «Свой сайт»",
        up_text="Выгоднее <b class=\"up-name\"></b> — всё включено и без ежемесячной оплаты.", up_save="Ваша экономия:",
        up_site="«Свой сайт» за {p} €", up_ab="«Сайт + Google» за {p} €",
        up_note="Сравнение за первый год: опции {o} € + {t} × {m} €.", up_l3=" Третий язык к пакету — тоже +{p} €.", up_link="Посмотреть пакет ↓",
        t_once="Разово", t_month="Ежемесячно", t_start="стартовый взнос 0 € · минимум {t} мес. · или {y} € сразу за год",
        demo="Получить бесплатное демо →", wa_btn="Отправить мой выбор в WhatsApp",
        wa_hi="Здравствуйте, Оля! Хочу сайт «Старт под ключ» за {m} €/мес.", wa_opts="Опции:", wa_once="Разово:",
        wa_none="Пока без опций.", wa_end="Хочу бесплатное демо.",
        full_h="Или сразу свой сайт — навсегда", full_sub="Один платёж, без абонплаты. Сайт принадлежит вам, хостинг бесплатный.",
        once="разово", own="Сайт ваш навсегда · хостинг бесплатный · без абонплаты",
        b_name="Свой сайт", b_was="по отдельности — {s} € + {m} €/мес",
        b_items=["второй язык: немецкий + RU или UA, с переключателем", "дизайн под вашу студию", "до 8 разделов",
                 "SEO-тексты на немецком — чтобы вас находил Google", "онлайн-запись: подбор программы и настройка",
                 "сайт в Google + статистика: видно, сколько людей к вам заходит", "2 круга правок — можно переделать после просмотра"],
        b_term="Срок: 1–2 недели.", b_btn="Начать с бесплатного демо",
        ab_tag="Рекомендую", ab_name="Сайт + Google-профиль", ab_was="вместо {s} € по отдельности",
        ab_items=["всё из «Свой сайт»", "профиль в Google Картах: категории, фото, часы работы", "3 первые публикации", "QR-код для отзывов"],
        ab_term="Срок: около 2 недель после ваших материалов.", ab_btn="Начать с бесплатного демо →",
        vs_title="Подписка или покупка?", vs_sub="Старт {m} €/мес", vs_buy="Свой сайт {p} €",
        vs_years=["1 год", "2 года", "3 года"], vs_stop="Перестали платить", vs_off="сайт отключается", vs_keep="сайт остаётся ваш",
        vs_text="Не хотите платить сразу — берите подписку. Работаете надолго — выгоднее купить один раз.",
        gbp_strip="Нужен только профиль в Google Картах? <b>Google-профиль — {p} €</b>: категории, описание на немецком, фото, часы, 3 публикации, QR-код для отзывов.",
        gbp_go="Обсудить →",
        ws_strip="Хотите сначала попробовать сами? <b>Соберите черновик своего сайта.</b>",
        ws_go="Попробовать →",
        af_also="<strong>Также могу помочь:</strong> ведение Instagram и Telegram — по запросу.",
    ),
    "uk": dict(
        label="Пакети та ціни", title="Сайт від {m} € на місяць — <em>або свій назавжди</em>",
        sub="Почніть із підписки без стартового внеску й додайте те, що потрібно саме вам. Або купіть сайт один раз — без щомісячної оплати.",
        common=["Безкоштовне демо до оплати", "Спілкуємося українською або російською", "Домен на ваше ім'я", "Impressum і Datenschutz", "Ціни без ПДВ і остаточні"],
        st_tag="Основа", st_name="Старт під ключ", per_month="/ міс.",
        st_year="або <b>{y} € одразу за рік</b> — одним платежем, без щомісячних списань",
        st_start="<b>0 € стартовий внесок.</b> Мінімальний строк {t} місяців, потім скасування будь-коли.",
        st_desc="Роблю я — з вашого демо:",
        st_items=["одна сторінка, 5 розділів: про мене · послуги й ціни · фото · відгуки · контакти",
                  "готовий б'юті-шаблон: змінюю кольори й фото під вас", "одна мова — німецька", "кнопка WhatsApp",
                  "домен .de на ваше ім'я, хостинг і SSL", "Impressum і Datenschutz",
                  "1 дрібна правка на місяць від мене (текст, ціна, години, фото) — і самі можете змінювати за посиланням"],
        st_rent="Сайт в оренду: працює, поки діє підписка.", st_add="+ Додати опції",
        c_title="Зберіть свій сайт", c_sub="Додайте до «Старту» те, що потрібно саме вам. Опції оплачуються один раз під час запуску.",
        c_open="Обрати опції", c_close="Згорнути опції", c_count="{n} опцій на вибір", c_sel="обрано опцій: {n}",
        opts={"lang2": ("Друга мова (UA або RU)", "весь сайт двома мовами, з перемикачем"),
              "lang3": ("Третя мова", "DE + UA + RU"),
              "design": ("Дизайн під студію", "свої кольори й шрифти, велике меню, «вау»-ефекти"),
              "more": ("+3 розділи (до 8)", "акції, сертифікат, «до/після», FAQ, навчання"),
              "seo": ("SEO-тексти (щоб вас знаходив Google)", "тексти німецькою із запитами на кшталт «Nagelstudio Düsseldorf»"),
              "book": ("Онлайн-запис", "підбір програми, налаштування, перенесення бази клієнток"),
              "gsc": ("Сайт у Google + статистика", "повідомлю Google про ваш сайт, щоб він швидше з'явився в пошуку, і ви бачитимете, скільки людей до вас заходить і що вони шукають"),
              "round2": ("Переробка після перегляду", "переглянули сайт — і хочеться інакше? Ще раз перероблю кольори, фото й тексти під ваше нове бачення і погоджу з вами перед запуском"),
              "gbp": ("Google-профіль", "профіль у Google Картах")},
        c_fine="Ціни під час запуску. Додати пізніше — за прайсом правок (наприклад, нова мова — {l} €).",
        c_prog="До повного пакета «Свій сайт»",
        up_text="Вигідніше <b class=\"up-name\"></b> — усе включено й без щомісячної оплати.", up_save="Ваша економія:",
        up_site="«Свій сайт» за {p} €", up_ab="«Сайт + Google» за {p} €",
        up_note="Порівняння за перший рік: опції {o} € + {t} × {m} €.", up_l3=" Третя мова до пакета — теж +{p} €.", up_link="Переглянути пакет ↓",
        t_once="Разово", t_month="Щомісяця", t_start="стартовий внесок 0 € · мінімум {t} міс. · або {y} € одразу за рік",
        demo="Отримати безкоштовне демо →", wa_btn="Надіслати мій вибір у WhatsApp",
        wa_hi="Вітаю, Олю! Хочу сайт «Старт під ключ» за {m} €/міс.", wa_opts="Опції:", wa_once="Разово:",
        wa_none="Поки без опцій.", wa_end="Хочу безкоштовне демо.",
        full_h="Або одразу свій сайт — назавжди", full_sub="Один платіж, без абонплати. Сайт належить вам, хостинг безкоштовний.",
        once="разово", own="Сайт ваш назавжди · хостинг безкоштовний · без абонплати",
        b_name="Свій сайт", b_was="окремо — {s} € + {m} €/міс.",
        b_items=["друга мова: німецька + UA або RU, з перемикачем", "дизайн під вашу студію", "до 8 розділів",
                 "SEO-тексти німецькою — щоб вас знаходив Google", "онлайн-запис: підбір програми й налаштування",
                 "сайт у Google + статистика: видно, скільки людей до вас заходить", "2 кола правок — можна переробити після перегляду"],
        b_term="Термін: 1–2 тижні.", b_btn="Почати з безкоштовного демо",
        ab_tag="Рекомендую", ab_name="Сайт + Google-профіль", ab_was="замість {s} € окремо",
        ab_items=["усе зі «Свій сайт»", "профіль у Google Картах: категорії, фото, години роботи", "3 перші публікації", "QR-код для відгуків"],
        ab_term="Термін: близько 2 тижнів після ваших матеріалів.", ab_btn="Почати з безкоштовного демо →",
        vs_title="Підписка чи покупка?", vs_sub="Старт {m} €/міс.", vs_buy="Свій сайт {p} €",
        vs_years=["1 рік", "2 роки", "3 роки"], vs_stop="Перестали платити", vs_off="сайт вимикається", vs_keep="сайт залишається вашим",
        vs_text="Не хочете платити одразу — беріть підписку. Працюєте надовго — вигідніше купити один раз.",
        gbp_strip="Потрібен лише профіль у Google Картах? <b>Google-профіль — {p} €</b>: категорії, опис німецькою, фото, години, 3 публікації, QR-код для відгуків.",
        gbp_go="Обговорити →",
        ws_strip="Хочете спершу спробувати самі? <b>Зберіть чернетку свого сайту.</b>",
        ws_go="Спробувати →",
        af_also="<strong>Також можу допомогти:</strong> ведення Instagram і Telegram — на запит.",
    ),
    "de": dict(
        label="Pakete & Preise", title="Webseite ab {m} € im Monat — <em>oder für immer Ihre</em>",
        sub="Starten Sie mit dem Abo ohne Einrichtungsgebühr und wählen Sie dazu, was Sie wirklich brauchen. Oder kaufen Sie die Webseite einmal — ohne monatliche Kosten.",
        common=["Kostenlose Demo vor der Zahlung", "Beratung auch auf Ukrainisch oder Russisch", "Domain auf Ihren Namen", "Impressum und Datenschutz", "Endpreise ohne Umsatzsteuer"],
        st_tag="Basis", st_name="Start-Webseite", per_month="/ Monat",
        st_year="oder <b>{y} € für das ganze Jahr</b> — eine Zahlung, keine monatlichen Abbuchungen",
        st_start="<b>0 € Einrichtungsgebühr.</b> Mindestlaufzeit {t} Monate, danach jederzeit kündbar.",
        st_desc="Ich mache alles — aus Ihrer Demo:",
        st_items=["eine Seite, 5 Bereiche: über mich · Leistungen und Preise · Fotos · Bewertungen · Kontakt",
                  "fertige Beauty-Vorlage: Farben und Fotos passe ich an Sie an", "eine Sprache — Deutsch", "WhatsApp-Button",
                  ".de-Domain auf Ihren Namen, Hosting und SSL", "Impressum und Datenschutzerklärung",
                  "1 kleine Änderung im Monat durch mich (Text, Preis, Öffnungszeiten, Foto) — und Sie können selbst per Link ändern"],
        st_rent="Webseite zur Miete: Sie läuft, solange das Abo besteht.", st_add="+ Optionen hinzufügen",
        c_title="Stellen Sie Ihre Webseite zusammen", c_sub="Wählen Sie zum „Start“ dazu, was Sie brauchen. Optionen zahlen Sie einmal beim Start.",
        c_open="Optionen wählen", c_close="Optionen zuklappen", c_count="{n} Optionen nach Wunsch", c_sel="gewählte Optionen: {n}",
        opts={"lang2": ("Zweite Sprache (RU oder UA)", "die ganze Webseite in 2 Sprachen, mit Umschalter"),
              "lang3": ("Dritte Sprache", "DE + RU + UA"),
              "design": ("Design für Ihr Studio", "eigene Farben und Schriften, großes Menü, Wow-Effekte"),
              "more": ("+3 Bereiche (bis 8)", "Aktionen, Gutschein, Vorher/Nachher, FAQ, Schulungen"),
              "seo": ("SEO-Texte (damit Google Sie findet)", "Texte auf Deutsch mit Suchbegriffen wie „Nagelstudio Düsseldorf“"),
              "book": ("Online-Terminbuchung", "Programm auswählen, einrichten, Kundinnendaten übernehmen"),
              "gsc": ("In Google + Statistik", "ich melde Ihre Webseite bei Google an, damit sie schneller in der Suche erscheint, und Sie sehen, wie viele Menschen Sie besuchen und wonach sie suchen"),
              "round2": ("Umgestaltung nach der Ansicht", "Webseite gesehen und Sie möchten es anders? Ich gestalte Farben, Fotos und Texte noch einmal nach Ihren Vorstellungen um und stimme alles vor dem Start mit Ihnen ab"),
              "gbp": ("Google-Profil", "Ihr Profil in Google Maps")},
        c_fine="Preise beim Start. Später hinzufügen — nach Änderungspreisliste (z. B. neue Sprache — {l} €).",
        c_prog="Bis zum Komplettpaket „Eigene Webseite“",
        up_text="Günstiger: <b class=\"up-name\"></b> — alles inklusive und ohne monatliche Kosten.", up_save="Ihre Ersparnis:",
        up_site="„Eigene Webseite“ für {p} €", up_ab="„Webseite + Google“ für {p} €",
        up_note="Vergleich im ersten Jahr: Optionen {o} € + {t} × {m} €.", up_l3=" Die dritte Sprache kostet auch zum Paket +{p} €.", up_link="Zum Paket ↓",
        t_once="Einmalig", t_month="Monatlich", t_start="Einrichtung 0 € · mindestens {t} Monate · oder {y} € für das ganze Jahr",
        demo="Kostenlose Demo anfordern →", wa_btn="Meine Auswahl per WhatsApp senden",
        wa_hi="Hallo Olha! Ich möchte die Start-Webseite für {m} € im Monat.", wa_opts="Optionen:", wa_once="Einmalig:",
        wa_none="Vorerst ohne Optionen.", wa_end="Ich möchte eine kostenlose Demo.",
        full_h="Oder gleich Ihre eigene Webseite — für immer", full_sub="Eine Zahlung, kein Abo. Die Webseite gehört Ihnen, Hosting kostenlos.",
        once="einmalig", own="Für immer Ihre Webseite · Hosting kostenlos · kein Abo",
        b_name="Eigene Webseite", b_was="einzeln — {s} € + {m} € im Monat",
        b_items=["zweite Sprache: Deutsch + RU oder UA, mit Umschalter", "Design für Ihr Studio", "bis zu 8 Bereiche",
                 "SEO-Texte auf Deutsch — damit Google Sie findet", "Online-Terminbuchung: Programm auswählen und einrichten",
                 "in Google + Statistik: Sie sehen, wie viele Menschen Sie besuchen", "2 Korrekturrunden — Umgestaltung nach der Ansicht möglich"],
        b_term="Dauer: 1–2 Wochen.", b_btn="Mit kostenloser Demo starten",
        ab_tag="Empfehlung", ab_name="Webseite + Google-Profil", ab_was="statt {s} € einzeln",
        ab_items=["alles aus „Eigene Webseite“", "Google-Profil: Kategorien, Fotos, Öffnungszeiten", "3 erste Beiträge", "QR-Code für Bewertungen"],
        ab_term="Dauer: ca. 2 Wochen nach Erhalt Ihrer Unterlagen.", ab_btn="Mit kostenloser Demo starten →",
        vs_title="Abo oder Kauf?", vs_sub="Start {m} € / Monat", vs_buy="Eigene Webseite {p} €",
        vs_years=["1 Jahr", "2 Jahre", "3 Jahre"], vs_stop="Zahlung beendet", vs_off="Webseite wird abgeschaltet", vs_keep="Webseite bleibt Ihre",
        vs_text="Sie möchten nicht sofort viel zahlen — nehmen Sie das Abo. Sie planen langfristig — dann lohnt sich der einmalige Kauf.",
        gbp_strip="Sie brauchen nur das Profil in Google Maps? <b>Google-Profil — {p} €</b>: Kategorien, Beschreibung auf Deutsch, Fotos, Öffnungszeiten, 3 Beiträge, QR-Code für Bewertungen.",
        gbp_go="Anfragen →",
        ws_strip="Möchten Sie es zuerst selbst ausprobieren? <b>Erstellen Sie einen Entwurf Ihrer Webseite.</b>",
        ws_go="Ausprobieren →",
        af_also="<strong>Außerdem:</strong> Betreuung von Instagram und Telegram — auf Anfrage.",
    ),
}


def esc(s):
    return html.escape(s, quote=True)


CSS = r"""
.pakete .sec-sub{font-size:16px;color:var(--ink-soft);max-width:60ch;margin-bottom:24px}
.pr-common{display:flex;flex-wrap:wrap;gap:8px 10px;margin-bottom:30px;list-style:none;padding:0}
.pr-common li{background:#fff;border:1px solid var(--line);border-radius:30px;padding:6px 14px;font-size:13.5px;color:var(--ink);display:inline-flex;align-items:center;gap:7px}
.pr-common li::before{content:"✓";color:#188038;font-weight:700}
.pr-bk{display:grid;grid-template-columns:1fr 1.35fr;gap:20px;align-items:start}
.pr-bk .pkg{position:relative}
.pkg-year{font-size:14px;color:var(--ink);margin:-4px 0 14px}.pkg-year b{color:#9A6424}
.pr-try{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:14px;color:var(--ink-soft);background:var(--bg-mid);border-radius:10px;padding:12px 14px}
.pr-try b{color:var(--ink)}.pr-try p{flex:1 1 180px}
.pr-try a{flex-shrink:0;font-weight:700;color:var(--ink);border:1.5px solid var(--ink);border-radius:var(--r);padding:8px 14px;min-height:44px;display:inline-flex;align-items:center;background:#fff}
.pr-try a:hover{background:var(--ink);color:#fff}
.pr-add{margin-top:14px;display:flex;align-items:center;justify-content:center;min-height:44px;border:1.5px solid var(--ink);border-radius:var(--r);font-weight:600;font-size:14px;color:var(--ink);background:#fff;cursor:pointer;font-family:inherit;width:100%}
.pr-add:hover{background:var(--ink);color:#fff}
.calc{background:#fff;border:1px solid var(--line);border-radius:14px;padding:26px 24px 0;position:relative;scroll-margin-top:80px}
.calc h3{font-size:18px;font-weight:600;line-height:1.35}
.calc-sub{font-size:14px;color:var(--ink-soft);margin:4px 0 16px}
.ctog{width:100%;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;padding:12px 16px;border:1.5px dashed var(--amber);border-radius:12px;background:var(--amber-pale);color:var(--ink);font:inherit;font-size:15px;font-weight:600;cursor:pointer;text-align:left;transition:background .2s}
.ctog:hover{background:#FBE8D2}.ctog:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.ctog small{display:block;font-size:13px;font-weight:400;color:var(--ink-soft)}
.ctog .chev{width:34px;height:34px;border-radius:50%;background:var(--amber);color:#fff;display:grid;place-items:center;flex-shrink:0;transition:transform .35s}
.calc.open .ctog{border-style:solid;background:#fff}.calc.open .ctog .chev{transform:rotate(180deg)}
.cbody{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s ease}
.calc.open .cbody{grid-template-rows:1fr}
.cin{overflow:hidden}
.opts{display:flex;flex-direction:column;gap:8px;padding-top:12px}
.opt{display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;border:1.5px solid var(--line);border-radius:12px;padding:12px 14px;cursor:pointer;min-height:56px;-webkit-tap-highlight-color:transparent;opacity:0;transform:translateY(10px);transition:opacity .3s,transform .3s,border-color .15s,background .15s}
.calc.open .opt{opacity:1;transform:none;transition-delay:calc(var(--i)*45ms + .1s),calc(var(--i)*45ms + .1s),0s,0s}
.opt:hover{border-color:rgba(212,139,58,.5)}
.opt input{position:absolute;opacity:0;width:1px;height:1px}
.sw{width:42px;height:24px;border-radius:12px;background:#D5D9E2;position:relative;transition:background .15s;flex-shrink:0}
.sw::after{content:"";position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.25);transition:transform .15s}
.opt.on{border-color:var(--amber);background:var(--amber-pale)}.opt.on .sw{background:var(--amber)}.opt.on .sw::after{transform:translateX(18px)}
.opt input:focus-visible+.sw{outline:2px solid var(--ink);outline-offset:2px}
.o-name{font-size:15px;font-weight:600;line-height:1.3;display:block}
.o-hint{font-size:13px;color:var(--ink-soft);line-height:1.4;display:block;margin-top:2px}
.o-price{font-weight:700;font-size:15px;white-space:nowrap}
.opt.sub{margin-left:22px}.opt[hidden]{display:none}
.opts-fine{font-size:12.5px;color:var(--ink-soft);margin:10px 2px 18px}
.prog{margin:4px 0 16px}
.prog-top{display:flex;justify-content:space-between;font-size:12.5px;color:var(--ink-soft);margin-bottom:6px}
.prog-bar{height:8px;border-radius:4px;background:var(--bg-mid);overflow:hidden}
.prog-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--amber),var(--amber-light));transition:width .25s}
.upsell{border:2px solid #188038;background:#F1FAF3;color:#1F4D2C;border-radius:12px;padding:16px;margin:14px 0;font-size:14.5px;line-height:1.5}
.upsell[hidden]{display:none}.upsell b{color:#188038}
.upsell .u-save{display:block;font-size:17px;margin-top:6px}
.upsell a{display:inline-block;margin-top:8px;font-weight:700;color:#188038;text-decoration:underline}
.ctotal{position:sticky;bottom:0;background:#fff;border-top:1px solid var(--line);margin:14px -24px 0;padding:14px 24px 18px;border-radius:0 0 14px 14px;box-shadow:0 -8px 20px rgba(30,42,74,.06)}
.t-row{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.t-row span{font-size:14.5px;color:var(--ink-soft)}
.t-row b{font-family:'DM Serif Display',serif;font-weight:400;font-size:1.7rem;line-height:1.2}
.t-row.m b{font-size:1.25rem}
.t-start{font-size:12.5px;color:var(--ink-soft);margin-top:2px}
.ctotal .pkg-btn{background:var(--amber);margin-top:12px}.ctotal .pkg-btn:hover{background:var(--amber-light)}
.wa-send{display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;margin-top:8px;border:1.5px solid #1F8F4E;border-radius:var(--r);color:#1F7A44;font-weight:600;font-size:14px;text-align:center;padding:8px 12px}
.wa-send:hover{background:#1F8F4E;color:#fff}
.pr-full-h{font-family:'DM Serif Display',serif;font-weight:400;font-size:clamp(1.5rem,2.4vw,2rem);margin:56px 0 6px}
.pr-full-sub{font-size:15px;color:var(--ink-soft);margin-bottom:26px}
.pk2{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:stretch}
.pk2 .pkg{position:relative}
.pk2 .pkg.feat{border:2px solid var(--amber);box-shadow:0 22px 60px rgba(212,139,58,.22)}
.pk2 .pkg.feat .pkg-btn{background:var(--amber)}.pk2 .pkg.feat .pkg-btn:hover{background:var(--amber-light)}
.pr-own{font-size:13.5px;font-weight:600;color:#188038;background:#F1FAF3;border-radius:8px;padding:8px 12px;margin-bottom:14px}
.pr-vs{margin-top:28px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:26px 24px}
.pr-vs h3{font-size:18px;font-weight:600;margin-bottom:14px}
.pr-vs table{width:100%;border-collapse:collapse;font-size:14.5px}
.pr-vs th,.pr-vs td{padding:10px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.pr-vs th{font-size:13px;color:var(--ink-soft);font-weight:600}
.pr-vs td:first-child{color:var(--ink-soft)}.pr-vs td.win{color:#188038;font-weight:700}
.pr-vs tr:last-child td{border-bottom:0}
.pr-vs p{font-size:15px;margin-top:14px}
@media(max-width:860px){.pr-bk,.pk2{grid-template-columns:1fr}.pk2 .pkg.feat{order:-1}}
@media(max-width:560px){.calc{padding:22px 14px 0}.ctotal{margin:14px -14px 0;padding:12px 14px 16px}.opt{padding:12px;gap:10px}.opt.sub{margin-left:12px}
.pr-vs{padding:20px 14px}.pr-vs th,.pr-vs td{padding:9px 5px;font-size:13.5px}}
@media(prefers-reduced-motion:reduce){.cbody,.opt,.ctog .chev,.prog-bar i{transition:none!important}}
"""

JS = r"""<script>
(function(){
  var C=document.getElementById('rechner'); if(!C) return;
  var P=JSON.parse(document.getElementById('pr-data').textContent), X=P.tx;
  var $=function(id){return document.getElementById(id)}, box=$('opts');
  var eur=function(n){return n.toLocaleString('de-DE')+' €'};
  var fmt=function(s,o){return s.replace(/\{(\w)\}/g,function(_,k){return o[k]})};
  function track(n,d){try{window.umami&&umami.track(n,d)}catch(_){}}
  var pkgSum=0; P.options.forEach(function(o){if(o.inPkg)pkgSum+=o.price});
  var gbp=P.options.filter(function(o){return o.google})[0], l3=P.options.filter(function(o){return o.needs})[0];
  P.options.forEach(function(o){
    var l=document.createElement('label'), t=X.opts[o.id];
    l.className='opt'+(o.needs?' sub':''); l.dataset.id=o.id; l.style.setProperty('--i',box.children.length);
    if(o.needs) l.hidden=true;
    l.innerHTML='<input type="checkbox" value="'+o.id+'"><span class="sw" aria-hidden="true"></span><span><span class="o-name"></span><span class="o-hint"></span></span><span class="o-price">+'+o.price+' €</span>';
    l.querySelector('.o-name').textContent=t[0]; l.querySelector('.o-hint').textContent=t[1];
    box.appendChild(l);
  });
  function sel(){var s={};box.querySelectorAll('input:checked').forEach(function(i){s[i.value]=1});return s}
  function update(){
    var s=sel();
    P.options.forEach(function(o){
      if(!o.needs) return;
      var row=box.querySelector('[data-id="'+o.id+'"]'), on=!!s[o.needs];
      row.hidden=!on;
      if(!on&&s[o.id]){row.querySelector('input').checked=false;delete s[o.id]}
    });
    box.querySelectorAll('.opt').forEach(function(r){r.classList.toggle('on',r.querySelector('input').checked)});
    var once=0,covered=0,withG=false,names=[];
    P.options.forEach(function(o){
      if(!s[o.id]) return;
      once+=o.price; names.push('• '+X.opts[o.id][0]+' — '+o.price+' €');
      if(o.inPkg) covered+=o.price;
      if(o.google) withG=true;
    });
    $('tOnce').textContent=eur(once);
    var pct=Math.min(100,Math.round(covered/pkgSum*100));
    $('progBar').style.width=pct+'%'; $('progTxt').textContent=pct+' %';
    var up=$('upsell'),show=false;
    if(covered>=P.upsellFrom){
      var price=withG?P.pkgSiteGoogle:P.pkgSite, opt=covered+(withG?gbp.price:0), save=opt+P.monthly*P.minTerm-price;
      if(save>0){
        show=true;
        up.querySelector('.up-name').textContent=fmt(withG?X.up_ab:X.up_site,{p:price});
        $('upSave').textContent=eur(save);
        $('upNote').textContent=fmt(X.up_note,{o:opt,t:P.minTerm,m:P.monthly})+(s[l3.id]?fmt(X.up_l3,{p:l3.price}):'');
        $('upLink').href=withG?'#paket-ab':'#paket-b';
      }
    }
    up.hidden=!show;
    var msg=fmt(X.wa_hi,{m:P.monthly})+'\n'+(names.length?X.wa_opts+'\n'+names.join('\n')+'\n'+X.wa_once+' '+once+' €':X.wa_none)+'\n'+X.wa_end;
    $('waSend').href='https://wa.me/'+P.wa+'?text='+encodeURIComponent(msg);
    var n=names.length, open=C.classList.contains('open');
    $('ctogT').textContent=open?X.c_close:X.c_open;
    $('ctogS').textContent=n?fmt(X.c_sel,{n:n}):fmt(X.c_count,{n:P.options.length-1});
  }
  var tog=$('ctog'), cb=$('cbody');
  function setOpen(on){C.classList.toggle('open',on);tog.setAttribute('aria-expanded',on);cb.inert=!on;update()}
  tog.addEventListener('click',function(){var on=!C.classList.contains('open');setOpen(on);if(on)track('rechner-oeffnen')});
  $('prAdd').addEventListener('click',function(){setOpen(true);track('rechner-oeffnen',{wo:'start'});C.scrollIntoView({behavior:'smooth',block:'start'})});
  box.addEventListener('change',update);
  $('waSend').addEventListener('click',function(){track('rechner-whatsapp',{optionen:Object.keys(sel()).join(',')||'keine'})});
  setOpen(false);
})();
</script>
"""


def packages_html(lang, ws_url, wa_num, af):
    """af — словарь RD[lang] из redesign.py (af_label, af_title, af, pk_note)."""
    t, P = TX[lang], PRICES
    m, y = P["monthly"], P["monthly"] * P["minTerm"]
    pkg_sum = sum(o["price"] for o in P["options"] if o.get("inPkg"))
    o = ['<section class="pakete" id="pakete">\n  <div class="wrap">\n    <div class="sec-label">%s</div>\n    <h2 class="sec-title">%s</h2>\n    <p class="sec-sub">%s</p>\n'
         % (esc(t["label"]), t["title"].format(m=m), esc(t["sub"]))]
    o.append('    <ul class="pr-common">%s</ul>\n' % "".join("<li>%s</li>" % esc(x) for x in t["common"]))
    # «Старт» + калькулятор
    o.append('    <div class="pr-bk">\n      <article class="pkg" id="paket-start">\n        <div class="pkg-tag">%s</div>\n        <h3>%s</h3>\n'
             '        <div class="pkg-price">%d € <small>%s</small></div>\n        <p class="pkg-year">%s</p>\n        <div class="pkg-start">%s</div>\n'
             '        <p class="pkg-desc">%s</p>\n        <ul>\n%s        </ul>\n        %s\n'
             '        <button type="button" class="pr-add" id="prAdd">%s</button>\n      </article>\n'
             % (esc(t["st_tag"]), esc(t["st_name"]), m, esc(t["per_month"]), t["st_year"].format(y=y), t["st_start"].format(t=P["minTerm"]),
                esc(t["st_desc"]), "".join('          <li>%s</li>\n' % esc(x) for x in t["st_items"]),
                ('<div class="pr-try" id="website-abo"><p>%s</p><a href="%s?lang=%s" data-umami-event="website-selbst-teaser">%s</a></div>' % (t["ws_strip"], ws_url, lang, esc(t["ws_go"]))) if ws_url else "",
                esc(t["st_add"])))
    o.append('      <div class="calc" id="rechner">\n        <h3>%s</h3>\n        <p class="calc-sub">%s</p>\n'
             '        <button type="button" class="ctog" id="ctog" aria-expanded="false" aria-controls="cbody"><span><span id="ctogT">%s</span><small id="ctogS">%s</small></span><span class="chev" aria-hidden="true">▾</span></button>\n'
             '        <div class="cbody" id="cbody"><div class="cin">\n          <div class="opts" id="opts"></div>\n          <p class="opts-fine">%s</p>\n'
             '          <div class="prog" aria-hidden="true"><div class="prog-top"><span>%s</span><span id="progTxt">0 %%</span></div><div class="prog-bar"><i id="progBar"></i></div></div>\n'
             '        </div></div>\n'
             '        <div class="upsell" id="upsell" hidden aria-live="polite">%s <span class="u-save">%s <b id="upSave"></b></span><span class="o-hint" id="upNote"></span><a href="#paket-b" id="upLink">%s</a></div>\n'
             '        <div class="ctotal">\n          <div class="t-row"><span>%s</span><b id="tOnce">0 €</b></div>\n          <div class="t-row m"><span>%s</span><b>%d €</b></div>\n'
             '          <div class="t-start">%s</div>\n'
             '          <a href="#contact" class="pkg-btn" data-umami-event="paket-anfragen" data-umami-event-paket="start">%s</a>\n'
             '          <a href="#" class="wa-send" id="waSend" target="_blank" rel="noopener">%s</a>\n        </div>\n      </div>\n    </div>\n'
             % (esc(t["c_title"]), esc(t["c_sub"]), esc(t["c_open"]), esc(t["c_count"].format(n=len(P["options"]) - 1)),
                esc(t["c_fine"].format(l=P["laterLang"])), esc(t["c_prog"]), t["up_text"], esc(t["up_save"]), esc(t["up_link"]),
                esc(t["t_once"]), esc(t["t_month"]), m, esc(t["t_start"].format(t=P["minTerm"], y=y)), esc(t["demo"]), esc(t["wa_btn"])))
    # полные пакеты
    o.append('    <h3 class="pr-full-h">%s</h3>\n    <p class="pr-full-sub">%s</p>\n    <div class="pk2">\n' % (esc(t["full_h"]), esc(t["full_sub"])))
    for pid, key, feat, tag, name, price, was, items, term, btn in (
            ("paket-b", "B", False, None, t["b_name"], P["pkgSite"], t["b_was"].format(s=pkg_sum, m=m), t["b_items"], t["b_term"], t["b_btn"]),
            ("paket-ab", "AB", True, t["ab_tag"], t["ab_name"], P["pkgSiteGoogle"], t["ab_was"].format(s=P["pkgSite"] + P["gbpOnly"]), t["ab_items"], t["ab_term"], t["ab_btn"])):
        o.append('      <article class="pkg%s" id="%s">\n' % (" feat" if feat else "", pid))
        if tag:
            o.append('        <div class="pkg-badge">%s</div>\n' % esc(tag))
        o.append('        <h3>%s</h3>\n        <div class="pkg-price">%d € <small>%s</small></div>\n        <div class="pkg-was">%s</div>\n        <p class="pr-own">%s</p>\n'
                 '        <ul>\n%s        </ul>\n        <p class="pkg-term">%s</p>\n'
                 '        <a href="#contact" class="pkg-btn" data-umami-event="paket-anfragen" data-umami-event-paket="%s">%s</a>\n      </article>\n'
                 % (esc(name), price, esc(t["once"]), esc(was), esc(t["own"]), "".join('          <li>%s</li>\n' % esc(x) for x in items), esc(term), key, esc(btn)))
    o.append('    </div>\n')
    # подписка или покупка
    rows = []
    for i, label in enumerate(t["vs_years"], 1):
        a, b = m * 12 * i, P["pkgSite"]
        rows.append('<tr><td>%s</td><td%s>%d €</td><td%s>%d €</td></tr>' % (esc(label), ' class="win"' if a < b else "", a, ' class="win"' if b <= a else "", b))
    rows.append('<tr><td>%s</td><td>%s</td><td class="win">%s</td></tr>' % (esc(t["vs_stop"]), esc(t["vs_off"]), esc(t["vs_keep"])))
    o.append('    <div class="pr-vs">\n      <h3>%s</h3>\n      <table><thead><tr><th></th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table>\n      <p>%s</p>\n    </div>\n'
             % (esc(t["vs_title"]), esc(t["vs_sub"].format(m=m)), esc(t["vs_buy"].format(p=P["pkgSite"])), "".join(rows), esc(t["vs_text"])))
    # строки: только Google-профиль, конструктор
    o.append('    <div class="ws-strip" id="paket-a"><p>%s</p><a href="#contact" data-umami-event="paket-anfragen" data-umami-event-paket="A">%s</a></div>\n'
             % (t["gbp_strip"].format(p=P["gbpOnly"]), esc(t["gbp_go"])))
    # после запуска (тексты из redesign.RD)
    o.append('    <div class="after" id="nach-dem-start">\n      <div class="sec-label">%s</div>\n      <h3>%s</h3>\n      <div class="af-grid">\n'
             % (esc(af["af_label"]), esc(af["af_title"])))
    for a in af["af"]:
        o.append('        <div class="af" id="%s"><h4>%s</h4><div class="af-price">%s <small>%s</small></div><div class="af-term">%s</div><ul>%s</ul></div>\n'
                 % (a["id"], esc(a["name"]), esc(a["price"]), esc(a["per"]), esc(a["term"]), "".join('<li>%s</li>' % esc(x) for x in a["items"])))
    o.append('      </div>\n      <p class="af-also">%s</p>\n    </div>\n    <p class="pkg-note">%s</p>\n  </div>\n' % (t["af_also"], esc(af["pk_note"])))
    data = dict(PRICES, wa=wa_num, tx={k: t[k] for k in ("opts", "c_open", "c_close", "c_count", "c_sel", "up_site", "up_ab", "up_note", "up_l3",
                                                          "wa_hi", "wa_opts", "wa_once", "wa_none", "wa_end")})
    o.append('  <script type="application/json" id="pr-data">%s</script>\n</section>\n\n' % json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    o.append(JS)
    return "".join(o)
