"""Редизайн главной 17.12.2026 (задание Uslugi/zadanie-MySite-2026-12-17-redizajn.md).

Тексты новых блоков (RD) и функции, которые рисуют их HTML. Подключается из build_site.py.
Утверждённые черновики: Uslugi/texte/entwuerfe-mysite/redizajn-glavnaya-{ru,de,uk}-2026-12-17.md
Главный шаг везде — «Бесплатное демо». Пазл — после FAQ. Ролик — только RU/UK.
"""
import html
import json
from urllib.parse import quote

INSTAGRAM = "https://www.instagram.com/olha.polishchuk.web/"
VIDEO = "/images/video/klientka-90.mp4"
VIDEO_POSTER = "/images/video/klientka-90-poster"   # .jpg / .webp


def esc(s):
    return html.escape(s, quote=True)


# --------------------------------------------------------------- тонкие SVG-иконки в цвете сайта
def _svg(body):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % body)


SVG = {
    "site": _svg('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/><path d="M7 13h6M7 16h4"/>'),
    "pin": _svg('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
    "video": _svg('<rect x="3" y="5" width="13" height="14" rx="2"/><path d="M16 10l5-3v10l-5-3"/>'),
    "chart": _svg('<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
    "wa": _svg('<path d="M21 12a9 9 0 0 1-13.4 7.9L3 21l1.2-4.4A9 9 0 1 1 21 12z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5"/>'),
    "spark": _svg('<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>'),
    "sound_off": _svg('<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l4 6M21 9l-4 6"/>'),
    "sound_on": _svg('<path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 8.5a5 5 0 0 1 0 7M19.5 6a8.5 8.5 0 0 1 0 12"/>'),
}

# --------------------------------------------------------------- ТЕКСТЫ
RD = {}

RD["de"] = dict(
    nav=["Demo", "Pakete", "Beispiele", "Über mich"],
    cta_nav="Kostenlose Demo",
    eyebrow="Düsseldorf · deutschlandweit remote",
    claim="Ihre Kunden suchen Sie in Google. Ich zeige Ihnen, wie Ihre Webseite aussehen kann — <em>kostenlos, in 2–3 Tagen</em>.",
    sub="Schicken Sie mir den Link zu Ihrem Instagram — ich baue eine Demo-Webseite mit Ihren Fotos und Leistungen und schaue mir dabei an, wie man Sie in Google Maps findet. Gefällt sie Ihnen, vereinbaren wir den Preis schriftlich. Wenn nicht, lösche ich die Demo — Sie schulden mir nichts.",
    btn_demo="Kostenlose Demo anfordern →", btn_wa="„WEBSITE“ per WhatsApp", btn_pk="Pakete & Preise",
    under="Die Demo erstelle ich in 2–3 Werktagen.",
    wa_text="WEBSITE — Hallo! Ich möchte eine kostenlose Demo. Mein Instagram: ",
    pv_label="Ihre Demo in 10 Sekunden", pv_ph="Name Ihres Studios", pv_default="Studio Anna",
    pv_styles=["Hell", "Warm", "Dunkel"], pv_style_lbl="Stil",
    pv_niches=["Nägel", "Haare", "Wimpern", "Kosmetik"], pv_niche_lbl="Bereich",
    pv_note="So könnte Ihre Webseite beginnen. Mit Ihren Fotos wird sie noch schöner.",
    pv_btn="Das will ich mit meinen Fotos →",
    pv_site=dict(sub="Maniküre · Pediküre · Düsseldorf", book="Termin buchen",
                 rows=[("Maniküre mit Gel", "35 €"), ("Pediküre", "40 €"), ("Nageldesign", "ab 5 €")], rev="Google-Bewertungen"),
    metrics=[("11 Tage", "von der Demo bis zum Start der Studio-Webseite"), ("Nr. 1", "in Google für das wichtigste Suchwort eines Onlineshops"),
             ("25+", "Demo-Webseiten für Studios"), ("seit 2016", "in Social Media und Onlinehandel")],
    sk_label="Erfahrung", sk_title="Was ich kann — gezeigt an meinen Arbeiten",
    sk=[("site", "Webseiten", "Webseiten auf Deutsch mit Terminbuchung, Preisen und Karte. Beispiel-Webseiten für Studios finden Sie weiter unten.", "Beispiele ansehen →", "#beispiele", None),
        ("pin", "Google-Profil", "Kategorien, Fotos, Öffnungszeiten, Beiträge und Bewertungen: So findet man Sie in Google Maps.", None, None, "gbp"),
        ("video", "Content und Video", "Instagram-Posts, Reels, Telegram und Threads auf Ukrainisch und Russisch. Ich habe einen YouTube-Kanal aufgebaut — die beliebtesten Videos des Kanals stammen von mir. Auf TikTok haben meine Videos und Fotos 1.534 Follower gewonnen.", "Alle Arbeiten auf Instagram ansehen →", INSTAGRAM, "video"),
        ("chart", "Onlineshops und SEO", "Onlineshop für Nageldesign-Bedarf: Nr. 1 in Google für das wichtigste Suchwort, Besuche aus Google von 4–5 auf 65 im Monat. Name auf Anfrage.", None, None, "shop")],
    ba_aria="Vorher und Nachher vergleichen", ba_hint="Regler nach links oder rechts ziehen",
    gbp_before=("Vorher", ["2 Fotos", "keine Öffnungszeiten", "keine Beiträge"]),
    gbp_after=("Nachher", ["★ 4,9 · 30+ Fotos", "Geöffnet · bis 19:00", "Beiträge jede Woche"]),
    shop_res=[("Nr. 1", "wichtigstes Suchwort"), ("4–5 → 65", "Besuche aus Google / Monat")],
    sk_reviews="Bewertungen meiner Kundinnen — in meinem <a href=\"%s\" target=\"_blank\" rel=\"noopener\" data-umami-event=\"erfahrung-google-profil\">Google-Profil ↗</a>",
    sk_request="Namen und Links zu Projekten schicke ich auf Anfrage — mit Zustimmung der Kunden.",
    video_note="", video_sound=("Ton an", "Ton aus"),
    dm_label="Beispiele", dm_title="So kann Ihre Webseite aussehen",
    dm_sub="Beispiel-Webseiten für Studios, damit Sie Stil und Aufbau sehen. Ihre Demo baue ich mit Ihren Fotos. Zum Blättern wischen oder die Pfeile nutzen.",
    st_label="Ablauf", st_title="Drei Schritte zu Ihrer Webseite",
    steps=[("Demo", "Sie schicken mir Ihren Instagram-Link. In 2–3 Werktagen baue ich Ihre Webseite mit Ihren Fotos und schaue mir Ihr Google-Profil an."),
           ("Entscheidung", "Gefällt sie Ihnen, vereinbaren wir Preis und Termin schriftlich. Wenn nicht, lösche ich die Demo — Sie schulden mir nichts."),
           ("Start", "Ihre Domain, Ihr Google-Profil, Ihre Korrekturen. Rechnung erst nach Fertigstellung.")],
    st_btn="Kostenlose Demo anfordern →",
    pk_label="Pakete & Preise", pk_title="Klare Preise — ohne Überraschungen",
    pk=[dict(id="paket-a", key="A", name="Nur Google-Profil", price="150 €",
             desc="Damit man Sie in Google Maps findet:",
             items=["Kategorien und Leistungen", "Beschreibung auf Deutsch", "Fotos, Öffnungszeiten, Kontakt", "3 erste Beiträge", "QR-Code für Bewertungen"],
             term="Dauer: ca. 1 Woche.", btn="Anfragen"),
        dict(id="paket-ab", key="AB", feat=True, tag="Empfehlung", name="Webseite + Google-Profil", price="550 €", was="statt 600 € einzeln",
             desc="Alles aus einer Hand:",
             items=["Webseite mit bis zu 8 Bereichen: Leistungen, Preise, Fotos, Bewertungen, Karte, Kontakt",
                    "WhatsApp-Button oder Formular; Online-Terminbuchung: ich wähle das passende Buchungsprogramm für Ihr Studio aus und richte es ein",
                    "Auf Deutsch + Russisch oder Ukrainisch, Texte schreibe ich",
                    "Impressum und Datenschutzerklärung",
                    "Google-Profil: Kategorien, Fotos, Öffnungszeiten, 3 Beiträge, QR-Code für Bewertungen",
                    "Ihre Domain, kostenloses Hosting, Google Search Console, 2 Korrekturrunden"],
             term="Dauer: ca. 2 Wochen nach Erhalt Ihrer Unterlagen.", btn="Mit kostenloser Demo starten →"),
        dict(id="paket-b", key="B", name="Nur Webseite", price="450 €",
             desc="Ihre Webseite auf Deutsch:",
             items=["bis zu 8 Bereiche", "Deutsch + RU oder UA", "Buchungsprogramm auswählen und einrichten", "Impressum und Datenschutz", "Ihre Domain", "2 Korrekturrunden"],
             term="Dauer: 1–2 Wochen.", btn="Anfragen")],
    ws_strip="Lieber günstiger und selbst ausfüllen? <b>Webseite für 19 € im Monat + 79 € Einrichtung.</b> Rundum-Paket — ich mache alles; selbst — Sie füllen eine Vorlage aus.",
    ws_go="Ausprobieren →",
    af_label="Nach dem Start", af_title="Damit man Sie weiterhin findet",
    af=[dict(id="pflege", name="Pflege", price="40 €", per="/ Monat", term="keine Mindestlaufzeit, jederzeit kündbar",
             items=["Preise und Öffnungszeiten aktuell halten", "1 Beitrag im Monat im Google-Profil", "bis zu 2 kleine Änderungen an der Webseite im Monat", "Kontrolle, dass die Webseite funktioniert"]),
        dict(id="wachstum", name="Wachstum", price="250 €", per="/ Monat", term="mindestens 3 Monate — erste Ergebnisse in Google sieht man meist nach 2–3 Monaten",
             items=["Ich betreue Ihre Webseite und achte darauf, dass Google und andere Suchmaschinen sie gut finden", "Schreiben Sie jederzeit, was geändert werden soll — kleine Änderungen erledige ich zu Geschäftszeiten, Mo–Fr", "4 Beiträge im Monat im Google-Profil", "Antwortentwürfe auf Bewertungen", "Fotos, Öffnungszeiten, Aktionen aktualisieren", "jeden Monat eine Seite oder Leistung für Google verbessern", "kurzer Monatsbericht"])],
    af_also="<strong>Außerdem:</strong> Buchungsprogramm für Ihr Studio auswählen — 149 € (Vergleich von 3–4 Programmen für Ihre Arbeitsweise, schriftliche Empfehlung, Einrichtung und Übernahme Ihrer Kundendaten) · Betreuung von Instagram und Telegram — auf Anfrage.",
    pk_note="Endpreise: Als Kleinunternehmerin nach § 19 UStG berechne ich keine Umsatzsteuer. Den Umfang halten wir schriftlich fest.",
    ab_title="Hallo, ich bin Olha",
    ab=["Ich bin Programmiererin von Ausbildung und Datenanalystin (Zertifikat Data Analyst, 2025). Seit 2016 arbeite ich in Social Media und Onlinehandel — in der Ukraine habe ich über 50 Projekte für Kunden umgesetzt. Selbstständig bin ich seit mehr als 20 Jahren.",
        "Seit 2022 lebe ich in Düsseldorf und erstelle Webseiten und Google-Profile für Selbstständige und kleine Studios. Dabei achte ich nicht nur darauf, dass es gut aussieht, sondern auch auf die Zahlen: wie viele Menschen Sie gefunden haben und was sie danach getan haben.",
        "Beratung auf Ukrainisch oder Russisch, die Texte für Ihre Kunden schreibe ich auf Deutsch."],
    ab_langs="Beratung",
    fq_title="Antworten auf häufige Fragen",
    faq=[("Ist die Demo wirklich kostenlos?", "Ja. Ich baue die Demo in 2–3 Werktagen. Gefällt sie Ihnen nicht, lösche ich sie — Sie schulden mir nichts. Sie zahlen nur die Webseite, die Sie bestellt haben, per Rechnung nach Fertigstellung."),
         ("Was brauchen Sie für die Demo?", "Den Link zu Ihrem Instagram und Ihre Stadt. Fotos und Leistungen nehme ich von dort, den Rest frage ich nach."),
         ("@0",),
         ("Was kostet eine Webseite?", "Die Start-Webseite kostet 19 € im Monat ohne Einrichtungsgebühr (mindestens 12 Monate), Domain und Hosting inklusive. Oder Sie kaufen Ihre eigene Webseite einmalig für 450 €, zusammen mit dem Google-Profil für 550 € — ohne Abo, Hosting kostenlos. Dauer: 1–2 Wochen nach Ihren Unterlagen."),
         ("Kann ich die Webseite selbst bauen, z. B. mit Wix oder Tilda?", "Ja, mit Baukästen wie Wix oder Tilda geht das. Schwierig wird es meist danach: gute Texte auf Deutsch, Impressum und Datenschutzerklärung, Cookie-Banner nach DSGVO, Google-Profil und die Einstellungen, damit man die Seite überhaupt findet. Dazu kommt bei den meisten Baukästen eine monatliche Gebühr. Möchten Sie es zuerst selbst ausprobieren: Im Baukasten erstellen Sie in 5 Minuten einen Entwurf Ihrer Webseite.", "/website-selbst/?lang=de", "Entwurf erstellen →"),
         ("Wie komme ich in Google Maps?", "Sie brauchen ein kostenloses Google-Unternehmensprofil (Google Business Profile) und müssen es bestätigen. Damit man Sie wirklich findet, zählen die richtige Kategorie, Beschreibung, Fotos, Öffnungszeiten und Bewertungen. Schritt für Schritt — in der kostenlosen Checkliste mit 10 Punkten.", "/checklist-google-maps.html", "Zur Checkliste →"),
         ("@8",),
         ("Welches Buchungsprogramm passt zu meinem Studio?", "Das hängt von Ihrer Arbeitsweise ab: allein oder als Team, wie viele Termine pro Monat, ob Sie Anzahlungen und automatische Erinnerungen brauchen. Es gibt sehr viele Programme — manche sind für eine Person günstig, andere lohnen sich erst für ein Studio mit mehreren Mitarbeiterinnen. Ich vergleiche 3–4 passende Programme, schicke Ihnen eine schriftliche Empfehlung, richte das gewählte ein und übernehme Ihre Kundendaten. In den Paketen mit Webseite ist das enthalten, einzeln kostet es 149 €."),
         ("Was ist in der Betreuung nach dem Start enthalten?", "Pflege: 40 € im Monat ohne Mindestlaufzeit — Preise und Öffnungszeiten, 1 Google-Beitrag, kleine Änderungen. Wachstum: 250 € im Monat (mind. 3 Monate) für alle, die mehr Kunden über Google gewinnen möchten."),
         ("Kann ich Ihre Projekte für Kunden sehen?", "Ja, auf Anfrage schicke ich eine Auswahl — mit Zustimmung der Kunden. Noch besser: Ich baue eine kostenlose Demo für Sie, dann sehen Sie meine Arbeit an Ihrem eigenen Unternehmen."),
         ("@3",)],
    fa_check="Kostenlose Demo →",
    ct_title="Ihre kostenlose <em>Demo</em>-Webseite",
    ct_sub="Schicken Sie mir Ihren Instagram-Link und Ihre Stadt — in 2–3 Werktagen zeige ich Ihnen, wie Ihre Webseite aussehen kann, und sage Ihnen, was Sie im Google-Profil verbessern können. Kostenlos und unverbindlich.",
    f_title="Kostenlose Demo", f_insta="Ihr Instagram", f_ph_insta="instagram.com/ihr_studio",
    f_city="Stadt", f_ph_city="z. B. Düsseldorf-Benrath", f_contact="WhatsApp oder E-Mail", f_ph_contact="Wohin soll ich die Demo schicken?",
    f_name="Name (optional)", f_ph_name="Ihr Name", f_btn="Kostenlose Demo anfordern →",
    f_under="Die Demo erstelle ich in 2–3 Werktagen.",
    f_note="Ihre Daten gehen nur an mich — um Ihre Anfrage zu beantworten.",
    f_alert="Bitte Instagram, Stadt und WhatsApp oder E-Mail angeben.",
    cal_hint="Oder wählen Sie einen Termin für ein kurzes Gespräch",
    bar=("Kostenlose Demo", "WhatsApp"),
    pj_title="Meine Projekte für Kunden", pj_sub="Eine Auswahl für alle, die danach gefragt haben. Links mit Zustimmung der Kunden.",
    pj_social=("Video und Social Media", "Ich habe einen YouTube-Kanal aufgebaut — die beliebtesten Videos des Kanals stammen von mir. Auf TikTok haben meine Videos und Fotos 1.534 Follower gewonnen."),
    pj_end="Noch besser: Ich baue eine kostenlose Demo für Sie — dann sehen Sie meine Arbeit an Ihrem eigenen Unternehmen.",
    pj_back="← Zur Startseite",
)

RD["ru"] = dict(
    nav=["Демо", "Пакеты", "Примеры", "Обо мне"],
    cta_nav="Бесплатное демо",
    eyebrow="Düsseldorf · по всей Германии удалённо",
    claim="Клиенты ищут вас в Google. Покажу, как ваш сайт может выглядеть, — <em>бесплатно, за 2–3 дня</em>.",
    sub="Пришлите ссылку на ваш Instagram — я соберу демо-сайт с вашими фото и услугами и заодно посмотрю, как вас видно в Google Картах. Понравится — договоримся о цене письменно. Нет — демо удаляю, вы ничего не должны.",
    btn_demo="Получить бесплатное демо →", btn_wa="Написать «САЙТ» в WhatsApp", btn_pk="Пакеты и цены",
    under="Демо готовлю за 2–3 рабочих дня.",
    wa_text="САЙТ — здравствуйте! Хочу бесплатное демо. Мой Instagram: ",
    pv_label="Ваше демо за 10 секунд", pv_ph="Название вашей студии", pv_default="Studio Anna",
    pv_styles=["Светлый", "Тёплый", "Тёмный"], pv_style_lbl="Стиль",
    pv_niches=["Ногти", "Волосы", "Ресницы", "Косметология"], pv_niche_lbl="Сфера",
    pv_note="Так может начинаться ваш сайт. С вашими фото будет ещё лучше.",
    pv_btn="Хочу такое с моими фото →",
    metrics=[("11 дней", "от демо до запуска сайта студии"), ("№ 1", "в Google по главному запросу для интернет-магазина"),
             ("25+", "демо-сайтов для студий"), ("с 2016", "в SMM и интернет-продажах")],
    sk_label="Опыт", sk_title="Что я умею — показываю на своих работах",
    sk=[("site", "Сайты", "Сайты-визитки на немецком с записью, ценами и картой. Примеры сайтов для студий — ниже.", "Смотреть примеры →", "#beispiele", None),
        ("pin", "Google-профиль", "Категории, фото, часы работы, публикации и отзывы: так клиенты находят вас в Google Картах.", None, None, "gbp"),
        ("video", "Контент и видео", "Рекламный ролик, который я сделала для своих услуг. Я развивала YouTube-канал — самые популярные видео канала сделаны мной. В TikTok собрала 1 534 подписчика на своих видео и фото.", "Смотреть все работы в Instagram →", INSTAGRAM, "video"),
        ("chart", "Магазины и SEO", "Интернет-магазин материалов для маникюра: № 1 в Google по главному запросу, визиты из Google выросли с 4–5 до 65 в месяц. Название — по запросу.", None, None, "shop")],
    ba_aria="Сравнить до и после", ba_hint="Потяните ползунок влево или вправо",
    gbp_before=("До", ["2 фото", "нет часов работы", "нет публикаций"]),
    gbp_after=("После", ["★ 4,9 · 30+ фото", "Открыто · до 19:00", "публикации каждую неделю"]),
    shop_res=[("№ 1", "главный запрос"), ("4–5 → 65", "визитов из Google / мес.")],
    sk_reviews="Отзывы клиентов — в моём <a href=\"%s\" target=\"_blank\" rel=\"noopener\" data-umami-event=\"erfahrung-google-profil\">Google-профиле ↗</a>",
    sk_request="Названия и ссылки на проекты присылаю по запросу — с согласия клиентов.",
    video_note="", video_sound=("Включить звук", "Выключить звук"),
    dm_label="Примеры", dm_title="Так может выглядеть ваш сайт",
    dm_sub="Примеры сайтов для студий — чтобы вы увидели стиль и структуру. Ваше демо я соберу с вашими фото. Листайте пальцем или стрелками.",
    st_label="Как работаем", st_title="Три шага — и у вас есть сайт",
    steps=[("Демо", "Вы присылаете ссылку на Instagram. За 2–3 рабочих дня я собираю ваш сайт с вашими фото и заодно смотрю ваш профиль в Google."),
           ("Решение", "Нравится — договариваемся о цене и сроке письменно. Не нравится — демо удаляю, вы ничего не должны."),
           ("Запуск", "Ваш домен, профиль в Google, правки. Счёт — только после выполнения.")],
    st_btn="Получить бесплатное демо →",
    pk_label="Пакеты и цены", pk_title="Понятные цены — без сюрпризов",
    pk=[dict(id="paket-a", key="A", name="Только Google-профиль", price="150 €",
             desc="Чтобы вас находили в Google Картах:",
             items=["категории и услуги", "описание на немецком", "фото, часы работы, контакты", "3 первые публикации", "QR-код для отзывов"],
             term="Срок: около 1 недели.", btn="Обсудить"),
        dict(id="paket-ab", key="AB", feat=True, tag="Рекомендую", name="Сайт + Google-профиль", price="550 €", was="вместо 600 € по отдельности",
             desc="Всё в одних руках:",
             items=["Сайт-визитка до 8 разделов: услуги, цены, фото, отзывы, карта, контакты",
                    "Кнопка WhatsApp или форма; онлайн-запись: подберу программу записи под ваш формат работы и настрою",
                    "На немецком + русском или украинском, тексты пишу я",
                    "Impressum и Datenschutz",
                    "Профиль в Google Картах: категории, фото, часы, 3 публикации, QR-код для отзывов",
                    "Ваш домен, бесплатный хостинг, Google Search Console, 2 круга правок"],
             term="Срок: около 2 недель после ваших материалов.", btn="Начать с бесплатного демо →"),
        dict(id="paket-b", key="B", name="Только сайт", price="450 €",
             desc="Сайт-визитка на немецком:",
             items=["до 8 разделов", "немецкий + RU или UA", "подбор и настройка онлайн-записи", "Impressum и Datenschutz", "ваш домен", "2 круга правок"],
             term="Срок: 1–2 недели.", btn="Обсудить")],
    ws_strip="Хотите дешевле и готовы заполнить сами? <b>Сайт за 19 € в месяц + 79 € настройка.</b> Под ключ — делаю я; сама — вы заполняете по шаблону.",
    ws_go="Попробовать →",
    af_label="После запуска", af_title="Чтобы вас находили и дальше",
    af=[dict(id="pflege", name="Базовая (Pflege)", price="40 €", per="/ мес.", term="без минимального срока, отмена в любой момент",
             items=["обновление цен и часов работы", "1 публикация в месяц в Google-профиле", "до 2 мелких правок сайта в месяц", "проверка, что сайт работает"]),
        dict(id="wachstum", name="Рост (Wachstum)", price="250 €", per="/ мес.", term="минимум 3 месяца — первые результаты в Google обычно видны через 2–3 месяца",
             items=["веду ваш сайт: слежу, чтобы его хорошо находили Google и другие поисковики", "пишите в любой момент, что поменять, — мелкие правки делаю в рабочее время, пн–пт", "4 публикации в месяц в Google-профиле", "черновики ответов на отзывы", "обновление фото, часов, акций", "каждый месяц улучшаю одну страницу или услугу", "короткий отчёт раз в месяц"])],
    af_also="<strong>Также могу помочь:</strong> подбор программы для онлайн-записи — 149 € (сравню 3–4 программы под ваш формат работы, письменная рекомендация, настройка и перенос базы клиентов) · ведение Instagram и Telegram — по запросу.",
    pk_note="Цены окончательные: как Kleinunternehmer по § 19 UStG я не начисляю НДС. Объём фиксируем письменно.",
    ab_title="Привет, я Оля",
    ab=["Я программист по образованию и аналитик данных (сертификат Data Analyst, 2025). С 2016 года занимаюсь SMM и интернет-продажами — в Украине сделала больше 50 проектов для клиентов. Своё дело веду больше 20 лет.",
        "С 2022 года живу в Düsseldorf и делаю сайты и Google-профили для мастеров и самозанятых. Смотрю не только на «красиво», но и на цифры: сколько людей вас нашли и что сделали дальше.",
        "Общаемся по-русски или по-украински, тексты сайта для ваших клиентов — на немецком."],
    ab_langs="Общаемся",
    fq_title="Ответы на частые вопросы",
    faq=[("Демо правда бесплатное?", "Да. Я собираю демо за 2–3 рабочих дня. Если не понравится — удаляю, вы ничего не должны. Платите только за сайт, который заказали, по счёту после выполнения."),
         ("Что нужно для демо?", "Ссылка на ваш Instagram и город. Фото и услуги я возьму оттуда, остальное спрошу."),
         ("@0",),
         ("Сколько стоит создать сайт в Германии?", "«Старт под ключ» — 19 € в месяц без стартового взноса (минимум 12 месяцев), домен и хостинг включены. Или свой сайт один раз за 450 €, вместе с профилем в Google Картах — 550 €, без абонплаты, хостинг бесплатный. Срок — 1–2 недели после ваших материалов.", "/ru/sait-vizitka-dlya-mastera-manikyura.html", "Подробно →"),
         ("@2", " Хотите сначала попробовать сами — соберите черновик своего сайта в конструкторе за 5 минут."),
         ("@9",),
         ("@11",),
         ("Какую программу для онлайн-записи выбрать?", "Зависит от вашего формата: работаете одна или студией, сколько записей в месяц, нужны ли предоплата и автоматические напоминания. Программ очень много — одни выгодны для одного мастера, другие окупаются только в студии с несколькими сотрудниками. Я сравню 3–4 подходящие под ваш формат, пришлю письменную рекомендацию, настрою выбранную и перенесу базу клиентов. В пакетах с сайтом это входит, отдельно — 149 €."),
         ("Что входит в поддержку после запуска?", "Базовая — 40 € в месяц без минимального срока: цены и часы, 1 публикация в Google, мелкие правки. Рост — 250 € в месяц (мин. 3 мес.) для тех, кто хочет больше клиентов из Google."),
         ("Можно посмотреть ваши проекты для клиентов?", "Да, пришлю подборку по запросу — с согласия клиентов. А ещё лучше — давайте я сделаю бесплатное демо для вас: так вы увидите мою работу на своём бизнесе."),
         ("@5",)],
    fa_check="Бесплатное демо →",
    ct_title="Получите бесплатное <em>демо</em> вашего сайта",
    ct_sub="Пришлите ссылку на Instagram и город — через 2–3 рабочих дня покажу, как может выглядеть ваш сайт, и подскажу, что улучшить в Google-профиле. Бесплатно и без обязательств.",
    f_title="Бесплатное демо", f_insta="Ваш Instagram", f_ph_insta="instagram.com/ваша_студия",
    f_city="Город", f_ph_city="Например: Düsseldorf-Benrath", f_contact="WhatsApp или e-mail", f_ph_contact="Куда прислать демо",
    f_name="Имя (необязательно)", f_ph_name="Ваше имя", f_btn="Получить бесплатное демо →",
    f_under="Демо готовлю за 2–3 рабочих дня.",
    f_note="Ваши данные приходят только мне — чтобы ответить на запрос.",
    f_alert="Пожалуйста, укажите Instagram, город и WhatsApp или e-mail.",
    cal_hint="Или выберите время для короткого звонка",
    bar=("Бесплатное демо", "WhatsApp"),
    pj_title="Мои проекты для клиентов", pj_sub="Подборка для тех, кто попросил. Ссылки — с согласия клиентов.",
    pj_social=("Видео и соцсети", "Я развивала YouTube-канал — самые популярные видео канала сделаны мной. В TikTok собрала 1 534 подписчика на своих видео и фото."),
    pj_end="А ещё лучше — давайте я сделаю бесплатное демо для вас: так вы увидите мою работу на своём бизнесе.",
    pj_back="← На главную",
)

RD["uk"] = dict(
    nav=["Демо", "Пакети", "Приклади", "Про мене"],
    cta_nav="Безкоштовне демо",
    eyebrow="Düsseldorf · дистанційно по всій Німеччині",
    claim="Клієнти шукають вас у Google. Покажу, як може виглядати ваш сайт, — <em>безкоштовно, за 2–3 дні</em>.",
    sub="Надішліть посилання на ваш Instagram — я зберу демо-сайт із вашими фото й послугами та заразом подивлюся, як вас видно в Google Картах. Сподобається — домовимося про ціну письмово. Ні — демо видаляю, ви нічого не винні.",
    btn_demo="Отримати безкоштовне демо →", btn_wa="Написати «САЙТ» у WhatsApp", btn_pk="Пакети та ціни",
    under="Демо готую за 2–3 робочі дні.",
    wa_text="САЙТ — добрий день! Хочу безкоштовне демо. Мій Instagram: ",
    pv_label="Ваше демо за 10 секунд", pv_ph="Назва вашої студії", pv_default="Studio Anna",
    pv_styles=["Світлий", "Теплий", "Темний"], pv_style_lbl="Стиль",
    pv_niches=["Нігті", "Волосся", "Вії", "Косметологія"], pv_niche_lbl="Сфера",
    pv_note="Так може починатися ваш сайт. З вашими фото буде ще краще.",
    pv_btn="Хочу таке з моїми фото →",
    metrics=[("11 днів", "від демо до запуску сайту студії"), ("№ 1", "у Google за головним запитом для інтернет-магазину"),
             ("25+", "демо-сайтів для студій"), ("з 2016", "у SMM та інтернет-продажах")],
    sk_label="Досвід", sk_title="Що я вмію — показую на своїх роботах",
    sk=[("site", "Сайти", "Сайти-візитки німецькою із записом, цінами та картою. Приклади сайтів для студій — нижче.", "Дивитися приклади →", "#beispiele", None),
        ("pin", "Google-профіль", "Категорії, фото, години роботи, публікації та відгуки: так клієнти знаходять вас у Google Картах.", None, None, "gbp"),
        ("video", "Контент і відео", "Рекламний ролик, який я зробила для своїх послуг. Я розвивала YouTube-канал — найпопулярніші відео каналу зроблені мною. У TikTok зібрала 1 534 підписники на своїх відео та фото.", "Дивитися всі роботи в Instagram →", INSTAGRAM, "video"),
        ("chart", "Магазини та SEO", "Інтернет-магазин матеріалів для манікюру: № 1 у Google за головним запитом, візити з Google зросли з 4–5 до 65 на місяць. Назву — на запит.", None, None, "shop")],
    ba_aria="Порівняти до і після", ba_hint="Потягніть повзунок вліво або вправо",
    gbp_before=("До", ["2 фото", "немає годин роботи", "немає публікацій"]),
    gbp_after=("Після", ["★ 4,9 · 30+ фото", "Відчинено · до 19:00", "публікації щотижня"]),
    shop_res=[("№ 1", "головний запит"), ("4–5 → 65", "візитів з Google / міс.")],
    sk_reviews="Відгуки клієнтів — у моєму <a href=\"%s\" target=\"_blank\" rel=\"noopener\" data-umami-event=\"erfahrung-google-profil\">Google-профілі ↗</a>",
    sk_request="Назви та посилання на проєкти надсилаю на запит — за згодою клієнтів.",
    video_note="Відео російською мовою", video_sound=("Увімкнути звук", "Вимкнути звук"),
    dm_label="Приклади", dm_title="Так може виглядати ваш сайт",
    dm_sub="Приклади сайтів для студій — щоб ви побачили стиль і структуру. Ваше демо я зберу з вашими фото. Гортайте пальцем або стрілками.",
    st_label="Як ми працюємо", st_title="Три кроки — і у вас є сайт",
    steps=[("Демо", "Ви надсилаєте посилання на Instagram. За 2–3 робочі дні я збираю ваш сайт із вашими фото й заразом дивлюся ваш профіль у Google."),
           ("Рішення", "Подобається — домовляємося про ціну й термін письмово. Не подобається — демо видаляю, ви нічого не винні."),
           ("Запуск", "Ваш домен, профіль у Google, правки. Рахунок — лише після виконання.")],
    st_btn="Отримати безкоштовне демо →",
    pk_label="Пакети та ціни", pk_title="Зрозумілі ціни — без сюрпризів",
    pk=[dict(id="paket-a", key="A", name="Лише Google-профіль", price="150 €",
             desc="Щоб вас знаходили в Google Картах:",
             items=["категорії та послуги", "опис німецькою", "фото, години роботи, контакти", "3 перші публікації", "QR-код для відгуків"],
             term="Термін: близько 1 тижня.", btn="Обговорити"),
        dict(id="paket-ab", key="AB", feat=True, tag="Рекомендую", name="Сайт + Google-профіль", price="550 €", was="замість 600 € окремо",
             desc="Усе в одних руках:",
             items=["Сайт-візитка до 8 розділів: послуги, ціни, фото, відгуки, карта, контакти",
                    "Кнопка WhatsApp або форма; онлайн-запис: підберу програму запису під ваш формат роботи й налаштую",
                    "Німецькою + українською або російською, тексти пишу я",
                    "Impressum і Datenschutz",
                    "Профіль у Google Картах: категорії, фото, години, 3 публікації, QR-код для відгуків",
                    "Ваш домен, безкоштовний хостинг, Google Search Console, 2 кола правок"],
             term="Термін: близько 2 тижнів після ваших матеріалів.", btn="Почати з безкоштовного демо →"),
        dict(id="paket-b", key="B", name="Лише сайт", price="450 €",
             desc="Сайт-візитка німецькою:",
             items=["до 8 розділів", "німецька + UA або RU", "підбір і налаштування онлайн-запису", "Impressum і Datenschutz", "ваш домен", "2 кола правок"],
             term="Термін: 1–2 тижні.", btn="Обговорити")],
    ws_strip="Хочете дешевше й готові заповнити самі? <b>Сайт за 19 € на місяць + 79 € налаштування.</b> Під ключ — роблю я; самостійно — ви заповнюєте за шаблоном.",
    ws_go="Спробувати →",
    af_label="Після запуску", af_title="Щоб вас знаходили й далі",
    af=[dict(id="pflege", name="Базовий (Pflege)", price="40 €", per="/ міс.", term="без мінімального терміну, скасування будь-коли",
             items=["оновлення цін і годин роботи", "1 публікація на місяць у Google-профілі", "до 2 дрібних правок сайту на місяць", "перевірка, що сайт працює"]),
        dict(id="wachstum", name="Зростання (Wachstum)", price="250 €", per="/ міс.", term="мінімум 3 місяці — перші результати в Google зазвичай видно через 2–3 місяці",
             items=["веду ваш сайт: стежу, щоб його добре знаходили Google та інші пошуковики", "пишіть будь-коли, що змінити, — дрібні правки роблю в робочий час, пн–пт", "4 публікації на місяць у Google-профілі", "чернетки відповідей на відгуки", "оновлення фото, годин, акцій", "щомісяця покращую одну сторінку або послугу", "короткий звіт раз на місяць"])],
    af_also="<strong>Також можу допомогти:</strong> підбір програми для онлайн-запису — 149 € (порівняю 3–4 програми під ваш формат роботи, письмова рекомендація, налаштування й перенесення бази клієнтів) · ведення Instagram і Telegram — на запит.",
    pk_note="Ціни остаточні: як Kleinunternehmer за § 19 UStG я не нараховую ПДВ. Обсяг фіксуємо письмово.",
    ab_title="Привіт, я Оля",
    ab=["Я програмістка за освітою та аналітикиня даних (сертифікат Data Analyst, 2025). З 2016 року займаюся SMM та інтернет-продажами — в Україні зробила понад 50 проєктів для клієнтів. Власну справу веду понад 20 років.",
        "З 2022 року живу в Düsseldorf і роблю сайти та Google-профілі для майстрів і самозайнятих. Дивлюся не лише на «гарно», а й на цифри: скільки людей вас знайшли і що зробили далі.",
        "Спілкуємося українською або російською, тексти сайту для ваших клієнтів — німецькою."],
    ab_langs="Спілкуємося",
    fq_title="Відповіді на часті запитання",
    faq=[("Демо справді безкоштовне?", "Так. Я збираю демо за 2–3 робочі дні. Якщо не сподобається — видаляю, ви нічого не винні. Платите лише за сайт, який замовили, за рахунком після виконання."),
         ("Що потрібно для демо?", "Посилання на ваш Instagram і місто. Фото й послуги я візьму звідти, решту запитаю."),
         ("@0",),
         ("Скільки коштує створити сайт у Німеччині?", "«Старт під ключ» — 19 € на місяць без стартового внеску (мінімум 12 місяців), домен і хостинг включено. Або свій сайт один раз за 450 €, разом із профілем у Google Картах — 550 €, без абонплати, хостинг безкоштовний. Термін — 1–2 тижні після ваших матеріалів.", "/uk/sait-vizytka-dlia-maistra-manikiuru.html", "Детально →"),
         ("@2", " Хочете спершу спробувати самі — зберіть чернетку свого сайту в конструкторі за 5 хвилин."),
         ("@9",),
         ("@11",),
         ("Яку програму для онлайн-запису обрати?", "Залежить від вашого формату: працюєте самі чи студією, скільки записів на місяць, чи потрібні передоплата й автоматичні нагадування. Програм дуже багато — одні вигідні для одного майстра, інші окупаються лише в студії з кількома працівницями. Я порівняю 3–4 відповідні під ваш формат, надішлю письмову рекомендацію, налаштую обрану й перенесу базу клієнтів. У пакетах із сайтом це входить, окремо — 149 €."),
         ("Що входить у підтримку після запуску?", "Базовий — 40 € на місяць без мінімального терміну: ціни й години, 1 публікація в Google, дрібні правки. Зростання — 250 € на місяць (мін. 3 міс.) для тих, хто хоче більше клієнтів із Google."),
         ("Можна подивитися ваші проєкти для клієнтів?", "Так, надішлю добірку на запит — за згодою клієнтів. А ще краще — давайте я зроблю безкоштовне демо для вас: так ви побачите мою роботу на своєму бізнесі."),
         ("@5",)],
    fa_check="Безкоштовне демо →",
    ct_title="Отримайте безкоштовне <em>демо</em> вашого сайту",
    ct_sub="Надішліть посилання на Instagram і місто — за 2–3 робочі дні покажу, як може виглядати ваш сайт, і підкажу, що покращити в Google-профілі. Безкоштовно й без зобов'язань.",
    f_title="Безкоштовне демо", f_insta="Ваш Instagram", f_ph_insta="instagram.com/ваша_студія",
    f_city="Місто", f_ph_city="Наприклад: Düsseldorf-Benrath", f_contact="WhatsApp або e-mail", f_ph_contact="Куди надіслати демо",
    f_name="Ім'я (необов'язково)", f_ph_name="Ваше ім'я", f_btn="Отримати безкоштовне демо →",
    f_under="Демо готую за 2–3 робочі дні.",
    f_note="Ваші дані надходять лише мені — щоб відповісти на запит.",
    f_alert="Будь ласка, вкажіть Instagram, місто та WhatsApp або e-mail.",
    cal_hint="Або оберіть час для короткої розмови",
    bar=("Безкоштовне демо", "WhatsApp"),
    pj_title="Мої проєкти для клієнтів", pj_sub="Добірка для тих, хто попросив. Посилання — за згодою клієнтів.",
    pj_social=("Відео та соцмережі", "Я розвивала YouTube-канал — найпопулярніші відео каналу зроблені мною. У TikTok зібрала 1 534 підписники на своїх відео та фото."),
    pj_end="А ще краще — давайте я зроблю безкоштовне демо для вас: так ви побачите мою роботу на своєму бізнесі.",
    pj_back="← На головну",
)
# Мини-сайт в макете телефона — немецкий (так выглядит сайт для клиенток студии) на всех языках
for _l in ("uk", "ru"):
    RD[_l]["pv_site"] = RD["de"]["pv_site"]
for _l in RD:
    RD[_l]["_lang"] = _l

# Сферы для «демо за 10 секунд»: фото и прайс мини-сайта (немецкий — как на сайте для клиенток)
NICHES = [
    ("nails", "/images/pv-nails.webp", "Maniküre · Pediküre · Düsseldorf", [("Maniküre mit Gel", "35 €"), ("Pediküre", "40 €"), ("Nageldesign", "ab 5 €")]),
    ("hair", "/images/pv-hair.webp", "Schnitt · Farbe · Styling", [("Damenhaarschnitt", "45 €"), ("Färben", "ab 60 €"), ("Föhnen & Styling", "25 €")]),
    ("lash", "/images/pv-lash.webp", "Wimpern · Brauen · Düsseldorf", [("Wimpernlifting", "49 €"), ("Brauen färben", "15 €"), ("Wimpernverlängerung", "ab 89 €")]),
    ("kosm", "/images/pv-salbei.webp", "Gesichtspflege · Düsseldorf", [("Gesichtsbehandlung", "65 €"), ("Fruchtsäurepeeling", "75 €"), ("Microneedling", "120 €")]),
]

# Плашка языка на DE-странице (текст — на языке браузера)
LANG_HINT = {"ru": ("Эта страница есть на русском", "Открыть"), "uk": ("Ця сторінка є українською", "Відкрити")}
LANG_HINT_CLOSE = {"ru": "Закрыть", "uk": "Закрити"}


# Блок «Мастера часто говорят» (задание BRIEF-stranica-rabota-posle-raboty.md, 17.12.2026):
# сначала фразы мастеров, потом все прежние вопросы FAQ. Совпадающие (Instagram, Impressum) объединены.
TALK = {
    "ru": dict(label="Вопросы и сомнения", title="Мастера часто говорят", items=[
        ("«У меня и так есть Instagram»", "Instagram — это аренда: правила меняются, охваты падают. Сайт и Google-профиль — ваши. Не «или», а «и». Когда человек ищет «маникюр рядом», он открывает Google и Google Maps, а не Instagram.", "/ru/blog/tolko-instagram-eto-arenda.html", "Подробнее →"),
        ("«Я не говорю по-немецки»", "Не нужно. Общаемся на русском или украинском, сайт — на немецком для ваших клиенток."),
        ("«У меня нет времени этим заниматься»", "От вас — около часа: ответить на вопросы и прислать фото. Остальное делаю я."),
        ("«Мне нечего показать на сайте»", "Хватит услуг, цен, адреса и 6–10 фото ваших работ. Начнём с этого."),
        ("«Это дорого»", "Посчитайте, сколько стоит ваша работа после работы: запись в переписке, напоминания, ответы на «сколько стоит?».", "/ru/blog/rabota-posle-raboty.html#raschet", "Посчитать →"),
        ("«ИИ сделает мне сайт за 5 минут! Зачем мне вы?»", "А гель-лак можно купить и сделать маникюр дома 😉 ИИ — мой инструмент, как кисть у художника. Важно, чьи руки его держат."),
        ("«А Impressum — это вообще обязательно?»", "Да, в Германии это обязательно для любого коммерческого сайта, даже маленького. Коротко объясню, что это, и сделаю Impressum и Datenschutz по проверенному генератору для вашей ситуации, в том числе для Kleinunternehmer. Юридическую консультацию я не даю."),
    ]),
    "uk": dict(label="Питання та сумніви", title="Майстрині часто кажуть", items=[
        ("«У мене й так є Instagram»", "Instagram — це оренда: правила змінюються, охоплення падають. Сайт і Google-профіль — ваші. Не «або», а «і». Коли людина шукає «манікюр поруч», вона відкриває Google і Google Maps, а не Instagram.", "/uk/blog/tilky-instagram-tse-orenda.html", "Детальніше →"),
        ("«Я не розмовляю німецькою»", "Не потрібно. Спілкуємося українською або російською, сайт — німецькою для ваших клієнток."),
        ("«У мене немає часу цим займатися»", "Від вас — близько години: відповісти на запитання й надіслати фото. Решту роблю я."),
        ("«Мені нічого показати на сайті»", "Вистачить послуг, цін, адреси та 6–10 фото ваших робіт. Почнемо з цього."),
        ("«Це дорого»", "Сайт із Google-профілем — 550 € один раз, без щомісячної плати за конструктор. Порахуйте, скільки годин на місяць ви витрачаєте на запис і питання в переписці: сайт бере це на себе."),
        ("«ШІ зробить мені сайт за 5 хвилин! Навіщо мені ви?»", "А гель-лак можна купити й зробити манікюр удома 😉 ШІ — мій інструмент, як пензель у художника. Важливо, чиї руки його тримають."),
        ("«А Impressum — це взагалі обов'язково?»", "Так, у Німеччині це обов'язково для будь-якого комерційного сайту, навіть маленького. Коротко поясню, що це, і зроблю Impressum і Datenschutz за перевіреним генератором для вашої ситуації, зокрема для Kleinunternehmer. Юридичних консультацій я не даю."),
    ]),
    "de": dict(label="Fragen und Zweifel", title="Das höre ich oft", items=[
        ("„Ich habe doch Instagram“", "Instagram ist Miete: Die Regeln ändern sich, die Reichweite sinkt. Webseite und Google-Profil gehören Ihnen. Nicht „oder“, sondern „und“. Wer „Nagelstudio in der Nähe“ sucht, öffnet Google und Google Maps — nicht Instagram.", "/blog/nur-instagram-ist-miete.html", "Mehr dazu →"),
        ("„Dafür habe ich keine Zeit“", "Von Ihnen braucht es etwa eine Stunde: ein paar Fragen beantworten und Fotos schicken. Den Rest mache ich."),
        ("„Ich habe nichts zu zeigen“", "Es reichen Leistungen, Preise, Adresse und 6–10 Fotos Ihrer Arbeiten. Damit fangen wir an."),
        ("„Das ist zu teuer“", "Webseite mit Google-Profil kostet einmalig 550 €, ohne monatliche Baukasten-Gebühr. Rechnen Sie nach, wie viele Stunden im Monat Sie mit Terminanfragen und Preisfragen im Chat verbringen — das übernimmt die Webseite."),
        ("„Die KI baut mir eine Webseite in 5 Minuten! Wozu brauche ich Sie?“", "Gel-Lack kann man auch kaufen und sich die Nägel zu Hause machen 😉 KI ist mein Werkzeug, wie der Pinsel für eine Künstlerin. Entscheidend ist, wessen Hände ihn führen."),
        ("„Ist ein Impressum wirklich Pflicht?“", "Ja, in Deutschland ist das für jede geschäftliche Webseite Pflicht, auch für eine kleine. Ich erkläre kurz, was hineingehört, und erstelle Impressum und Datenschutzerklärung mit einem bewährten Generator für Ihre Situation, auch als Kleinunternehmer. Eine Rechtsberatung gebe ich nicht."),
    ]),
}


def talk_list(lang, faq):
    """Фразы мастеров + прежние вопросы без тех, что объединены (Instagram, Impressum)."""
    rest = [f for f in faq if "Instagram" not in f[0] and "Impressum" not in f[0]]
    return list(TALK[lang]["items"]) + rest


TALK_CSS = """
.faq details.talk{background:none;border:0;border-radius:0;padding:0}
.faq details.talk summary{padding:0 40px 0 0;font-weight:500}
.faq details.talk summary::after{top:50%;margin-top:-17px;width:30px;height:30px;line-height:30px;text-align:center;border-radius:50%;background:#fff;border:1px solid var(--line);font-size:20px}
.tk-q{display:inline-block;max-width:88%;background:#fff;border:1px solid var(--line);border-radius:18px 18px 18px 4px;padding:12px 18px;font-size:16px;color:var(--ink);box-shadow:0 2px 8px rgba(30,42,74,.05)}
.faq details.talk[open] .tk-q{border-color:rgba(212,139,58,.5)}
.faq details.talk p.tk-a{display:block;width:fit-content;max-width:82%;margin:8px 40px 4px auto;background:var(--ink);color:rgba(255,255,255,.9);border-radius:18px 18px 4px 18px;padding:12px 18px;font-size:15px;line-height:1.6}
.faq details.talk p.tk-a a.inl{color:var(--amber-light);border-color:rgba(232,168,79,.6)}
@media(max-width:560px){.tk-q{max-width:100%}.faq details.talk p.tk-a{max-width:92%;margin-right:0}}
"""


def resolve_faq(lang, old_faq):
    """Список FAQ: ('@N',) — вопрос N из старого списка без изменений; ('@N', ' доп.текст') — с добавкой."""
    out = []
    for f in RD[lang]["faq"]:
        if f[0].startswith("@"):
            src = list(old_faq[int(f[0][1:])])
            if len(f) > 1:
                src[1] = src[1] + f[1]
            out.append(tuple(src))
        else:
            out.append(f)
    return out


# --------------------------------------------------------------- CSS
CSS = r"""
/* ===== Редизайн 17.12.2026 ===== */
.lang-sw a{font-size:12.5px;padding:7px 12px;min-height:34px;display:inline-flex;align-items:center}
.btn-demo{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:13px 26px;background:var(--amber);color:#fff;border-radius:var(--r);font-size:15px;font-weight:700;box-shadow:0 10px 26px rgba(212,139,58,.32);transition:all .25s}
.btn-demo:hover{background:var(--amber-light);transform:translateY(-2px)}
.btn-wa{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:12px 20px;border:1.5px solid #25D366;color:#128C4A;border-radius:var(--r);font-size:14px;font-weight:600;transition:all .25s}
.btn-wa svg{width:18px;height:18px}
.btn-wa:hover{background:#E9FBF0}
.hero-under{margin-top:12px;font-size:13px;color:var(--ink-soft);display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center}
.hero-under a{font-weight:600;color:var(--ink);text-decoration:underline;text-decoration-color:rgba(212,139,58,.6);text-underline-offset:3px}
/* Макет телефона с мини-сайтом */
.hero-phone.pv{padding:14px 0 0;overflow:hidden;width:186px;font-size:10px;color:var(--pv-ink);background:var(--pv-bg);transition:background .35s,color .35s}
.pv{--pv-bg:#fff;--pv-ink:#2B2B2B;--pv-acc:#C08A6E;--pv-soft:#F6EEE9;--pv-hero:linear-gradient(160deg,#F7E9E1,#EAD3C6)}
.pv[data-theme="warm"]{--pv-bg:#FBF3EA;--pv-ink:#3A2A22;--pv-acc:#B35F3F;--pv-soft:#F3E2D2;--pv-hero:linear-gradient(160deg,#F2D6BF,#D99A74)}
.pv[data-theme="dark"]{--pv-bg:#1E1B22;--pv-ink:#F1E9DF;--pv-acc:#D4AF7A;--pv-soft:#2B2730;--pv-hero:linear-gradient(160deg,#3A3240,#1E1B22)}
.pv-top{display:flex;align-items:center;justify-content:space-between;padding:4px 12px 8px;font-size:8.5px;opacity:.85}
.pv-top i{width:14px;height:2px;background:currentColor;box-shadow:0 4px 0 currentColor;display:block;margin-bottom:4px}
.pv-hero{background:linear-gradient(180deg,rgba(0,0,0,0) 30%,var(--pv-bg) 78%),var(--pv-img,url(/images/pv-nails.webp)) center 30%/cover no-repeat,var(--pv-hero);padding:74px 12px 14px;text-align:center;transition:background .35s}
.pv-name{font-family:'DM Serif Display',serif;font-size:19px;line-height:1.1;word-break:break-word;min-height:21px}
.pv[data-theme="dark"] .pv-name{color:var(--pv-acc)}
.pv-sub{font-size:8.5px;letter-spacing:.06em;margin-top:5px;opacity:.8}
.pv-book{display:inline-block;margin-top:10px;background:var(--pv-acc);color:#fff;border-radius:20px;padding:5px 12px;font-weight:600;font-size:9px}
.pv-list{padding:10px 12px 6px}
.pv-row{display:flex;justify-content:space-between;padding:5px 0;border-bottom:1px solid var(--pv-soft);font-size:9px}
.pv-row b{color:var(--pv-acc);font-weight:600}
.pv-rev{padding:6px 12px 12px;font-size:8.5px;opacity:.85}.pv-rev span{color:#E3A008;letter-spacing:1px}
.pv-ctl{position:absolute;right:-18px;bottom:-26px;width:236px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 16px;box-shadow:0 10px 32px rgba(30,42,74,.12);z-index:3}
.pv-ctl label{display:block;font-size:11px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#9A6424;margin-bottom:8px}
.pv-ctl input{width:100%;border:1px solid var(--line);border-radius:8px;padding:9px 11px;font:inherit;font-size:14px;color:var(--ink);min-height:40px}
.pv-ctl input:focus{outline:2px solid var(--amber);outline-offset:1px}
.pv-sw{display:flex;gap:6px;margin:10px 0}
.pv-sw button{flex:1;min-height:36px;border:1px solid var(--line);background:#fff;border-radius:8px;font:inherit;font-size:12px;color:var(--ink);cursor:pointer;display:flex;align-items:center;justify-content:center;gap:5px}
.pv-sw button i{width:11px;height:11px;border-radius:50%;display:block}
.pv-sw button[aria-pressed="true"]{border-color:var(--ink);box-shadow:inset 0 0 0 1px var(--ink)}
.pv-ni{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:10px 0 0}
.pv-ni button{min-height:34px;border:1px solid var(--line);background:#fff;border-radius:8px;font:inherit;font-size:12px;color:var(--ink);cursor:pointer}
.pv-ni button[aria-pressed="true"]{background:var(--ink);color:#fff;border-color:var(--ink)}
.pv-note{font-size:11.5px;color:var(--ink-soft);line-height:1.45;margin-bottom:8px}
.pv-go{display:block;text-align:center;font-size:13px;font-weight:700;color:#fff;background:var(--ink);border-radius:8px;padding:10px 8px;min-height:44px}
.pv-go:hover{background:#2d3f6b}
/* Hero: фото + телефон в .hp-stage; на телефоне карточка «демо за 10 секунд» — после текста */
.hp-stage{position:relative}
@media(max-width:900px){.hero-photo{display:contents}
 .hp-stage{order:-1;width:100%;max-width:440px;margin:0 auto -8px;padding-left:72px}
 .pv-ctl{order:2;position:static;width:100%;max-width:440px;margin:0 auto}}
/* Витрина примеров: ноутбук + телефон, страница внутри медленно прокручивается */
.case-img.dev{position:relative;border:0;border-radius:0;overflow:visible;padding:6px 30px 26px 0;background:none}
.dev-lap{display:block;background:#1d2233;border-radius:12px 12px 4px 4px;padding:7px 7px 9px;box-shadow:0 18px 40px rgba(30,42,74,.18)}
.dev-base{display:block;height:9px;margin:0 -22px;background:linear-gradient(#d7dbe3,#a3aaba);border-radius:0 0 12px 12px}
.dev-scr{display:block;overflow:hidden;background:#fff;border-radius:3px}
.dev-lap .dev-scr{aspect-ratio:16/10}
.dev-scr img{width:100%;height:100%;object-fit:cover;object-position:50% 0;display:block}
.dev-ph{position:absolute;right:0;bottom:0;width:24%;background:#111522;border-radius:16px;padding:4px;box-shadow:0 14px 30px rgba(0,0,0,.3)}
.dev-ph .dev-scr{aspect-ratio:9/19;border-radius:12px}
@media(prefers-reduced-motion:no-preference){
 .dev.run .dev-scr img{animation:devscroll 16s ease-in-out infinite alternate}
 .dev.run .dev-ph .dev-scr img{animation-duration:12s;animation-delay:1.2s}
 .dev:hover .dev-scr img,.dev:focus-visible .dev-scr img{animation-play-state:paused}
 @keyframes devscroll{0%,8%{object-position:50% 0}92%,100%{object-position:50% 100%}}}
/* Цифры считаются */
.metric-num,.sk-res b{font-variant-numeric:tabular-nums}
/* Плитка «Сайты»: веер из трёх примеров */
.sk-fan{position:relative;display:block;height:350px;margin-top:4px;border-radius:14px;background:linear-gradient(160deg,var(--amber-pale),#F4F1EC);overflow:hidden}
.sk-fan img{position:absolute;top:50%;left:50%;width:58%;aspect-ratio:16/10;height:auto;object-fit:cover;object-position:50% 0;border-radius:8px;border:5px solid #1d2233;box-shadow:0 14px 30px rgba(30,42,74,.22);transition:transform .45s cubic-bezier(.2,.7,.2,1)}
.sk-fan img:nth-child(1){transform:translate(-80%,-60%) rotate(-7deg)}
.sk-fan img:nth-child(2){transform:translate(-20%,-40%) rotate(6deg)}
.sk-fan img:nth-child(3){transform:translate(-50%,-50%);z-index:1}
@media(prefers-reduced-motion:no-preference){
 .sk:hover .sk-fan img:nth-child(1){transform:translate(-86%,-62%) rotate(-10deg)}
 .sk:hover .sk-fan img:nth-child(2){transform:translate(-14%,-38%) rotate(9deg)}
 .sk:hover .sk-fan img:nth-child(3){transform:translate(-50%,-54%) scale(1.04)}}
@media(max-width:560px){.sk-fan{height:220px}}
/* Опыт */
.erfahrung{padding:88px 0}
.sk-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.sk{position:relative;background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px 26px;display:flex;flex-direction:column;gap:12px;overflow:hidden}
.sk-ic{width:46px;height:46px;border-radius:12px;background:var(--amber-pale);color:#9A6424;display:flex;align-items:center;justify-content:center}
.sk-ic svg{width:24px;height:24px}
.sk h3{font-family:'DM Serif Display',serif;font-weight:400;font-size:1.5rem;line-height:1.15}
.sk p{color:var(--ink-soft);font-size:14.5px;line-height:1.65}
.sk-link{font-weight:600;font-size:14px;color:var(--ink);text-decoration:underline;text-decoration-color:rgba(212,139,58,.6);text-underline-offset:3px;margin-top:auto}
.sk-link:hover{color:var(--amber)}
.sk-ba{display:grid;grid-template-columns:1fr auto 1fr;gap:10px;align-items:center;margin-top:4px}
.sk-ba>div{border:1px solid var(--line);border-radius:10px;padding:10px 12px;font-size:12.5px;line-height:1.55;color:var(--ink-soft)}
.sk-ba>div b{display:block;font-size:11px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:4px;color:var(--ink-soft)}
.sk-ba>div.after{border-color:rgba(24,128,56,.35);background:#F1FAF3;color:#1F4D2C}
.sk-ba>div.after b{color:#188038}
.sk-ba>span{color:var(--amber);font-size:18px}
.sk-res{display:flex;gap:22px;margin-top:4px}
.sk-res b{display:block;font-family:'DM Serif Display',serif;font-weight:400;font-size:1.7rem;color:var(--ink);line-height:1.1}
.sk-res span{font-size:12px;color:var(--ink-soft)}
.sk.dark{background:var(--ink);border-color:var(--ink);color:#fff;background-image:radial-gradient(circle at 100% 0%,rgba(212,139,58,.28),transparent 55%)}
.sk.dark p{color:rgba(255,255,255,.78)}.sk.dark .sk-ic{background:rgba(255,255,255,.1);color:var(--amber-light)}
.sk.dark .sk-link{color:#fff}
.sk.has-video{flex-direction:row;gap:22px;align-items:stretch}
.sk.has-video .sk-body{display:flex;flex-direction:column;gap:12px}
.vid{position:relative;flex:0 0 168px;align-self:center}
.vid-frame{border:6px solid #0f1629;border-radius:26px;overflow:hidden;aspect-ratio:9/16;background:#0f1629;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.vid video{width:100%;height:100%;object-fit:cover;display:block}
.vid-snd{position:absolute;right:8px;bottom:8px;width:44px;height:44px;border-radius:50%;border:0;background:rgba(15,22,41,.78);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer}
.vid-snd svg{width:20px;height:20px}
.vid-note{font-size:11.5px;color:rgba(255,255,255,.65);text-align:center;margin-top:6px}
.sk-under{display:flex;flex-wrap:wrap;gap:8px 28px;margin-top:22px;font-size:14px;color:var(--ink-soft)}
.sk-under a{font-weight:600;color:var(--ink);text-decoration:underline;text-decoration-color:rgba(212,139,58,.6);text-underline-offset:3px}
@media(max-width:900px){.sk-grid{grid-template-columns:1fr}.erfahrung{padding:64px 0}}
@media(max-width:560px){.sk.has-video{flex-direction:column}.vid{flex-basis:auto;width:62%;max-width:220px}.sk{padding:22px 18px}.sk-ba{display:flex;flex-direction:column;gap:6px}.sk-ba>span{transform:rotate(90deg);align-self:center;line-height:1}}
/* До / после Google-профиля: ползунок (как в демо Яны) */
.gba{position:relative;height:350px;border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#F1F3F4;margin-top:4px;user-select:none;-webkit-user-select:none}
.gba-pane{position:absolute;inset:0;display:flex;align-items:flex-start;justify-content:center;background:#ECEFF1;padding:46px 14px 14px}
.gba-pane.gba-after{background:#E6F4EA;clip-path:inset(0 0 0 var(--p,50%))}
.gba-knob{position:absolute;top:0;bottom:0;left:var(--p,50%);width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 0 1px rgba(30,42,74,.15);pointer-events:none}
.gba-knob::after{content:"‹ ›";position:absolute;top:50%;left:50%;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:#fff;box-shadow:0 3px 12px rgba(30,42,74,.25);display:flex;align-items:center;justify-content:center;font-weight:700;color:var(--ink);font-size:15px;letter-spacing:1px}
.gba input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.gba input:focus-visible ~ .gba-knob::after{box-shadow:0 0 0 3px var(--amber)}
.gba-lab{position:absolute;top:10px;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;background:rgba(30,42,74,.78);color:#fff;padding:4px 10px;border-radius:999px;pointer-events:none}
.gba-lab.r{background:#188038}
.gba-hint{font-size:12.5px;color:var(--ink-soft);margin-top:-2px}
.gb{width:232px;background:#fff;border-radius:16px;padding:12px;box-shadow:0 8px 24px rgba(30,42,74,.12);font-size:11.5px;line-height:1.45;color:#202124}
.gb-s{display:flex;align-items:center;gap:6px;border:1px solid #DADCE0;border-radius:16px;padding:5px 10px;color:#5F6368;font-size:11px;margin-bottom:10px}
.gb-s svg{width:12px;height:12px;fill:none;stroke:#5F6368;stroke-width:2.2;flex-shrink:0}
.gb-name{font-size:15px;font-weight:600;color:#1E2A4A}
.gb-rate .st{color:#E3A008;letter-spacing:.5px}.gb-rate b{font-weight:600}
.gb-meta{color:#5F6368}.gb .ok{color:#188038;font-weight:600}.gb .no{color:#9AA0A6;font-style:italic}
.gb-ph{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;margin:8px 0}
.gb-ph i{aspect-ratio:1;border-radius:8px;background:#E8EAED center/cover}
.gb-ph i.e{background:#F1F3F4;border:1px dashed #DADCE0}
.gb-acts{display:flex;gap:4px}
.gb-acts span{flex:1;text-align:center;border:1px solid #DADCE0;border-radius:12px;padding:3px 0;font-size:10.5px;color:#1A73E8;font-weight:600}
.gb-acts span.on{background:#E8F0FE;border-color:#E8F0FE}
.gb-book.e{visibility:hidden}
.gb-book{margin-top:6px;text-align:center;background:var(--amber);color:#fff;font-weight:600;border-radius:12px;padding:5px 0;font-size:11px}
/* Шаги с линией-прогрессом */
.steps3{position:relative;display:grid;grid-template-columns:repeat(3,1fr);gap:32px;list-style:none}
.steps3::before,.steps3::after{content:"";position:absolute;top:21px;left:21px;right:21px;height:2px;background:rgba(30,42,74,.12)}
.steps3::after{background:var(--amber);transform-origin:left;transform:scaleX(1)}
.steps3 .step{padding-top:58px}.steps3 .step::after{display:none}
.steps3 .step-num{z-index:1}
.steps3 .step:first-child .step-num{background:var(--amber)}
.st-cta{margin-top:34px}
@supports (animation-timeline:view()){@media(prefers-reduced-motion:no-preference){
 .steps3::after{animation:fill linear both;animation-timeline:view();animation-range:entry 40% cover 55%}
 @keyframes fill{from{transform:scaleX(0)}to{transform:scaleX(1)}}}}
@media(max-width:900px){.steps3{grid-template-columns:1fr;gap:22px}.steps3::before,.steps3::after{top:21px;bottom:21px;left:20px;right:auto;width:2px;height:auto}.steps3::after{transform-origin:top}
 .steps3 .step{padding:0 0 0 62px;min-height:44px}
 @supports (animation-timeline:view()){@media(prefers-reduced-motion:no-preference){@keyframes fill{from{transform:scaleY(0)}to{transform:scaleY(1)}}}}}
/* Пакеты: 3 карточки, рекомендуемая в центре */
.pk3{display:grid;grid-template-columns:1fr 1.18fr 1fr;gap:18px;align-items:center}
.pk3 .pkg{height:100%}
.pk3 .pkg.feat{position:relative;padding:38px 30px;border:2px solid var(--amber);box-shadow:0 22px 60px rgba(212,139,58,.22);height:auto;z-index:1}
.pkg-badge{position:absolute;top:-14px;left:50%;transform:translateX(-50%);background:var(--amber);color:#fff;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;padding:6px 16px;border-radius:20px;white-space:nowrap}
.pkg-was{font-size:13px;color:var(--ink-soft);margin:-6px 0 12px}
.pk3 .pkg.feat .pkg-btn{background:var(--amber);border-color:var(--amber);color:#fff}
.pk3 .pkg.feat .pkg-btn:hover{background:var(--amber-light)}
.pkg-btn{min-height:44px;display:flex;align-items:center;justify-content:center}
.ws-strip{margin-top:22px;display:flex;align-items:center;justify-content:space-between;gap:18px;border:1.5px dashed rgba(30,42,74,.22);border-radius:12px;padding:16px 20px;font-size:14.5px;color:var(--ink-soft);background:#fff}
.ws-strip b{color:var(--ink)}
.ws-strip a{flex-shrink:0;font-weight:700;color:var(--ink);border:1.5px solid var(--ink);border-radius:var(--r);padding:9px 16px;min-height:44px;display:inline-flex;align-items:center}
.ws-strip a:hover{background:var(--ink);color:#fff}
.after{margin-top:56px;background:var(--ink);color:#fff;border-radius:18px;padding:40px 36px;background-image:radial-gradient(circle at 0% 0%,rgba(212,139,58,.22),transparent 50%)}
.after .sec-label{color:var(--amber-light)}
.after h3{font-family:'DM Serif Display',serif;font-weight:400;font-size:clamp(1.5rem,2.4vw,2rem);margin-bottom:24px}
.af-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.af{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:24px 22px}
.af h4{font-size:16px;font-weight:600}
.af-price{font-family:'DM Serif Display',serif;font-size:2rem;margin:6px 0 2px}.af-price small{font-family:'DM Sans',sans-serif;font-size:14px;opacity:.7}
.af-term{font-size:12.5px;color:var(--amber-light);margin-bottom:12px}
.af ul{list-style:none;display:flex;flex-direction:column;gap:6px;font-size:14px;color:rgba(255,255,255,.85)}
.af li{padding-left:20px;position:relative}.af li::before{content:"✓";position:absolute;left:0;color:var(--amber-light)}
.af-also{margin-top:20px;font-size:14px;color:rgba(255,255,255,.78)}.af-also strong{color:#fff}
@media(max-width:900px){.pk3{grid-template-columns:1fr;gap:26px}.pk3 .pkg.feat{order:-1}.af-grid{grid-template-columns:1fr}.after{padding:30px 20px}.ws-strip{flex-direction:column;align-items:flex-start}}
/* Пазл — отдельный блок после FAQ */
.spiel{display:flow-root;padding:0 0 88px;background:var(--bg-soft)}
/* Контакт: форма демо */
.form-under{font-size:12.5px;color:var(--amber-light);margin-top:10px}
.cal-hint{font-size:14px;color:rgba(255,255,255,.7);margin:26px 0 -6px}
.form-row .req{color:var(--amber-light)}
/* Плашка языка (DE) */
.lhint{background:var(--amber-pale);border-bottom:1px solid rgba(212,139,58,.35);font-size:14px}
.lhint .wrap{display:flex;align-items:center;justify-content:center;gap:12px;min-height:46px;flex-wrap:wrap;padding-top:4px;padding-bottom:4px}
.lhint a{font-weight:700;color:var(--ink);text-decoration:underline;text-underline-offset:3px;min-height:40px;display:inline-flex;align-items:center}
.lhint button{border:0;background:none;font-size:22px;line-height:1;color:var(--ink-soft);cursor:pointer;width:40px;height:40px}
/* Нижняя панель на телефоне */
.mbar{display:none}
@media(max-width:900px){
 .wa-float{display:none}
 .mbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:150;gap:10px;padding:10px 14px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.96);backdrop-filter:blur(10px);border-top:1px solid var(--line);transition:transform .3s,opacity .3s}
 .mbar.wait{transform:translateY(110%);opacity:0;pointer-events:none}
 .mbar a{flex:1;min-height:48px;display:flex;align-items:center;justify-content:center;gap:8px;border-radius:10px;font-weight:700;font-size:15px}
 .mbar .mb-demo{background:var(--amber);color:#fff}
 .mbar .mb-wa{flex:0 0 auto;padding:0 18px;border:1.5px solid #25D366;color:#128C4A}
 .mbar .mb-wa svg{width:20px;height:20px}
 footer{padding-bottom:84px}
}
@media print{.mbar,.lhint{display:none}}
/* Страница проектов */
.pj{padding:56px 0 88px}
.pj h1{font-family:'DM Serif Display',serif;font-weight:400;font-size:clamp(2rem,4vw,2.8rem);margin-bottom:8px}
.pj-sub{color:var(--ink-soft);margin-bottom:34px}
.pj-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.pj-grid .case{margin:0}
.pj-grid .case.has-img{grid-column:1/-1}
.pj-end{margin-top:40px;display:flex;flex-wrap:wrap;gap:16px;align-items:center;background:var(--amber-pale);border-radius:14px;padding:24px}
.pj-end p{flex:1 1 320px}
@media(max-width:900px){.pj-grid{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.btn-demo,.pv,.mbar{transition:none}}
"""


# --------------------------------------------------------------- HTML-блоки
def wa_link(wa_num, text):
    return "https://wa.me/%s?text=%s" % (wa_num, quote(text))


def hero_buttons(lang, wa):
    r = RD[lang]
    return ('      <div class="hero-btns">\n'
            '        <a href="#contact" class="btn-demo" data-umami-event="demo-cta-hero" data-umami-event-wo="hero">%s</a>\n'
            '        <a href="%s" class="btn-wa" target="_blank" rel="noopener" data-umami-event="demo-whatsapp" data-umami-event-wo="hero">%s%s</a>\n'
            '      </div>\n      <p class="hero-under"><span>%s</span><a href="#pakete">%s</a></p>\n'
            % (esc(r["btn_demo"]), esc(wa), SVG["wa"], esc(r["btn_wa"]), esc(r["under"]), esc(r["btn_pk"])))


def preview_phone(lang):
    r = RD[lang]
    s = r["pv_site"]
    rows = "".join('<div class="pv-row"><span>%s</span><b>%s</b></div>' % (esc(a), esc(b)) for a, b in s["rows"])
    return ('      <div class="hero-phone pv" id="pv" data-theme="light" style="--pv-img:url(/images/pv-nails.webp)" aria-hidden="true">\n'
            '        <div class="ph-notch"></div>\n'
            '        <div class="pv-top"><i></i><span lang="de">DE · UA</span></div>\n'
            '        <div class="pv-hero"><div class="pv-name" id="pv-name">%s</div><div class="pv-sub" id="pv-sub" lang="de">%s</div><span class="pv-book" lang="de">%s</span></div>\n'
            '        <div class="pv-list" id="pv-list" lang="de">%s</div>\n'
            '        <div class="pv-rev" lang="de"><span>★★★★★</span> 4,9 · %s</div>\n'
            '      </div>\n' % (esc(r["pv_default"]), esc(s["sub"]), esc(s["book"]), rows, esc(s["rev"])))


def preview_controls(lang):
    r = RD[lang]
    colors = ("#EAD3C6", "#D99A74", "#1E1B22")
    btns = "".join('<button type="button" data-t="%s" aria-pressed="%s"><i style="background:%s"></i>%s</button>'
                   % (k, "true" if k == "light" else "false", c, esc(n))
                   for k, c, n in zip(("light", "warm", "dark"), colors, r["pv_styles"]))
    nis = "".join('<button type="button" data-n="%d" aria-pressed="%s">%s</button>' % (i, "true" if i == 0 else "false", esc(n))
                  for i, n in enumerate(r["pv_niches"]))
    return ('      <div class="pv-ctl">\n        <label for="pv-in">%s</label>\n'
            '        <input id="pv-in" type="text" maxlength="28" autocomplete="off" placeholder="%s">\n'
            '        <div class="pv-ni" role="group" aria-label="%s">%s</div>\n'
            '        <div class="pv-sw" role="group" aria-label="%s">%s</div>\n'
            '        <p class="pv-note">%s</p>\n'
            '        <a class="pv-go" href="#contact" data-umami-event="demo-cta-hero" data-umami-event-wo="preview">%s</a>\n      </div>\n'
            % (esc(r["pv_label"]), esc(r["pv_ph"]), esc(r["pv_niche_lbl"]), nis, esc(r["pv_style_lbl"]), btns, esc(r["pv_note"]), esc(r["pv_btn"])))


PREVIEW_JS = r"""<script>
(function(){var p=document.getElementById('pv'),i=document.getElementById('pv-in'),n=document.getElementById('pv-name');if(!p||!i||!n)return;
var d=n.textContent,sent=false;function tr(){if(!sent){sent=true;try{window.umami&&umami.track('hero-demo-preview')}catch(_){}}}
function show(){if(window.innerWidth<=900){var r=p.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)p.scrollIntoView({behavior:'smooth',block:'center'});}}
i.addEventListener('input',function(){n.textContent=i.value.trim()||d;tr();});i.addEventListener('change',show);
document.querySelectorAll('.pv-sw button').forEach(function(b){b.addEventListener('click',function(){p.setAttribute('data-theme',b.dataset.t);
document.querySelectorAll('.pv-sw button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});tr();show();});});
var N=__NICHES__,sub=document.getElementById('pv-sub'),list=document.getElementById('pv-list');
setTimeout(function(){N.forEach(function(x){var im=new Image();im.src=x[1];});},2500);
document.querySelectorAll('.pv-ni button').forEach(function(b){b.addEventListener('click',function(){var x=N[+b.dataset.n];
p.style.setProperty('--pv-img','url('+x[1]+')');sub.textContent=x[2];list.innerHTML='';
x[3].forEach(function(r){var d=document.createElement('div');d.className='pv-row';var a=document.createElement('span');a.textContent=r[0];var c=document.createElement('b');c.textContent=r[1].replace(' €','\u00a0€');d.appendChild(a);d.appendChild(c);list.appendChild(d);});
document.querySelectorAll('.pv-ni button').forEach(function(y){y.setAttribute('aria-pressed',y===b?'true':'false');});tr();show();});});})();
</script>
""".replace("__NICHES__", json.dumps(NICHES, ensure_ascii=False))


def _gb_card(after):
    """Карточка Google-профиля «до» (пустая) или «после» (оформленная). Текст на немецком — так выглядит Google в Германии."""
    if after:
        rate = '<b>4,9</b> <span class="st">★★★★★</span> (128)'
        meta, opn = "Nagelstudio · Düsseldorf", '<b class="ok">Geöffnet</b> · schließt um 19:00'
        ph = "".join('<i style="background-image:url(/images/gb-%d.webp)"></i>' % i for i in (1, 2, 3))
        acts = '<span class="on">Website</span><span>Route</span><span>Anrufen</span>'
        book = '<div class="gb-book">Termin buchen</div>'
    else:
        rate, meta, opn = '<span class="no">Keine Rezensionen</span>', "Nagelstudio", '<span class="no">Öffnungszeiten hinzufügen</span>'
        ph = '<i class="e"></i><i class="e"></i><i class="e"></i>'
        acts = '<span>Route</span>'
        book = '<div class="gb-book e">Termin buchen</div>'
    return ('<div class="gb"><div class="gb-s"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>nagelstudio in der nähe</div>'
            '<div class="gb-name">Ihr Studio</div><div class="gb-rate">%s</div><div class="gb-meta">%s</div><div class="gb-open">%s</div>'
            '<div class="gb-ph">%s</div><div class="gb-acts">%s</div>%s</div>' % (rate, meta, opn, ph, acts, book))


def gbp_slider(r):
    return ('        <div class="gba" lang="de" style="--p:50%%">'
            '<div class="gba-pane">%s</div><div class="gba-pane gba-after">%s</div>'
            '<span class="gba-lab" style="left:10px" lang="%s">%s</span><span class="gba-lab r" style="right:10px" lang="%s">%s</span>'
            '<input type="range" min="0" max="100" value="50" aria-label="%s">'
            '<div class="gba-knob" aria-hidden="true"></div></div>\n'
            '        <p class="gba-hint">%s</p>\n'
            % (_gb_card(False), _gb_card(True), r.get("_lang", ""), esc(r["gbp_before"][0]), r.get("_lang", ""), esc(r["gbp_after"][0]),
               esc(r["ba_aria"]), esc(r["ba_hint"])))


GBA_JS = r"""<script>
document.querySelectorAll('.gba').forEach(function(b){var i=b.querySelector('input'),sent=false;if(!i)return;
i.addEventListener('input',function(){b.style.setProperty('--p',i.value+'%');if(!sent){sent=true;try{window.umami&&umami.track('google-vorher-nachher')}catch(_){}}});});
</script>
"""


def device_html(link, alt):
    """Карточка примера в карусели: ноутбук + телефон с длинным скриншотом, который медленно прокручивается."""
    slug = link.strip("/").split("/")[-1]
    return ('        <a class="case-img dev" href="%s" target="_blank" rel="noopener">'
            '<span class="dev-lap"><span class="dev-scr"><img src="/images/shots/%s-d.webp" width="640" height="2000" alt="%s" loading="lazy" decoding="async"></span></span>'
            '<span class="dev-base"></span>'
            '<span class="dev-ph"><span class="dev-scr"><img src="/images/shots/%s-m.webp" width="200" height="2666" alt="" loading="lazy" decoding="async"></span></span></a>\n        <div>\n'
            % (link, slug, esc(alt), slug))


DEV_JS = r"""<script>
(function(){var d=document.querySelectorAll('.case-img.dev');if(!d.length)return;
if(!('IntersectionObserver'in window)){d.forEach(function(x){x.classList.add('run')});return;}
var io=new IntersectionObserver(function(e){e.forEach(function(x){x.target.classList.toggle('run',x.isIntersecting)})},{threshold:.55});
d.forEach(function(x){io.observe(x)});})();
</script>
"""

COUNT_JS = r"""<script>
(function(){if(!('IntersectionObserver'in window)||!window.requestAnimationFrame)return;
try{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return}catch(_){}
var io=new IntersectionObserver(function(e){e.forEach(function(x){if(!x.isIntersecting)return;io.unobserve(x.target);run(x.target)})},{threshold:.6});
function run(el){var t=el.dataset.t,i=+el.dataset.i,l=+el.dataset.l,n=+el.dataset.n,a=t.slice(0,i),z=t.slice(i+l),t0=null,D=1300;
function f(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/D),v=Math.round(n*(1-Math.pow(1-k,3)));el.textContent=a+v+z;if(k<1)requestAnimationFrame(f);else el.textContent=t;}
requestAnimationFrame(f);}
document.querySelectorAll('.metric-num,.sk-res b').forEach(function(el){var t=el.textContent,re=/\d+/g,m,last=null;while((m=re.exec(t)))last=m;
if(!last)return;var n=+last[0];if(n<2||n>=1000)return;
el.dataset.t=t;el.dataset.i=last.index;el.dataset.l=last[0].length;el.dataset.n=n;
el.textContent=t.slice(0,last.index)+'0'+t.slice(last.index+last[0].length);io.observe(el);});})();
</script>
"""


def skills_html(lang, gbp_url):
    r = RD[lang]
    o = ['<section class="erfahrung" id="erfahrung">\n  <div class="wrap">\n    <div class="sec-label">%s</div>\n    <h2 class="sec-title">%s</h2>\n    <div class="sk-grid">\n'
         % (esc(r["sk_label"]), esc(r["sk_title"]))]
    for ic, h, p, link_lbl, link, kind in r["sk"]:
        video = kind == "video" and lang in ("ru", "uk")
        cls = "sk" + (" dark has-video" if video else (" dark" if kind == "video" else ""))
        o.append('      <article class="%s">\n' % cls)
        if video:
            snd_on, snd_off = r["video_sound"]
            o.append('        <div class="vid"><div class="vid-frame"><video id="vid" muted playsinline loop preload="none" poster="%s.jpg" aria-label="%s">'
                     '<source src="%s" type="video/mp4"></video></div>'
                     '<button type="button" class="vid-snd" id="vid-snd" aria-label="%s" data-on="%s" data-off="%s">%s</button>%s</div>\n'
                     % (VIDEO_POSTER, esc(h), VIDEO, esc(snd_on), esc(snd_on), esc(snd_off), SVG["sound_off"],
                        ('<p class="vid-note">%s</p>' % esc(r["video_note"])) if r["video_note"] else ""))
            o.append('        <div class="sk-body">\n')
        o.append('        <div class="sk-ic">%s</div>\n        <h3>%s</h3>\n        <p>%s</p>\n' % (SVG[ic], esc(h), esc(p)))
        if kind == "gbp":
            o.append(gbp_slider(r))
        if ic == "site":
            o.append('        <a class="sk-fan" href="#beispiele" aria-hidden="true" tabindex="-1">%s</a>\n'
                     % "".join('<img src="/images/shots/%s-d.webp" width="640" height="2000" alt="" loading="lazy" decoding="async">' % x
                               for x in ("rose", "salbei", "midna")))
        if kind == "shop":
            o.append('        <div class="sk-res">%s</div>\n' % "".join('<div><b>%s</b><span>%s</span></div>' % (esc(x), esc(y)) for x, y in r["shop_res"]))
        if link:
            ext = link.startswith("http")
            o.append('        <a class="sk-link" href="%s"%s%s>%s</a>\n'
                     % (link, ' target="_blank" rel="noopener"' if ext else "",
                        ' data-umami-event="instagram-portfolio"' if link == INSTAGRAM else "", esc(link_lbl)))
        if video:
            o.append('        </div>\n')
        o.append('      </article>\n')
    o.append('    </div>\n    <div class="sk-under"><span>%s</span><span>%s</span></div>\n  </div>\n</section>\n\n'
             % (r["sk_reviews"] % gbp_url, esc(r["sk_request"])))
    return "".join(o)


VIDEO_JS = r"""<script>
(function(){var v=document.getElementById('vid'),b=document.getElementById('vid-snd');if(!v)return;
var played=false,ON='%s',OFF='%s';
function play(){var p=v.play();if(p&&p.catch)p.catch(function(){});if(!played){played=true;try{window.umami&&umami.track('video-play')}catch(_){}}}
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){v.setAttribute('controls','');}
else if('IntersectionObserver'in window){new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){v.preload='auto';play();}else v.pause();});},{threshold:.4}).observe(v);}
if(b)b.addEventListener('click',function(){v.muted=!v.muted;if(!v.muted)play();b.innerHTML=v.muted?OFF:ON;b.setAttribute('aria-label',v.muted?b.dataset.on:b.dataset.off);});})();
</script>
""" % (SVG["sound_on"].replace("'", "\\'"), SVG["sound_off"].replace("'", "\\'"))


def steps_html(lang):
    r = RD[lang]
    o = ['<section class="ablauf" id="ablauf">\n  <div class="wrap">\n    <div class="sec-label">%s</div>\n    <h2 class="sec-title">%s</h2>\n    <ol class="steps3">\n'
         % (esc(r["st_label"]), esc(r["st_title"]))]
    for i, (h, p) in enumerate(r["steps"], 1):
        o.append('      <li class="step"><div class="step-num" aria-hidden="true">%d</div><h3>%s</h3><p>%s</p></li>\n' % (i, esc(h), esc(p)))
    o.append('    </ol>\n    <div class="st-cta"><a href="#contact" class="btn-demo" data-umami-event="demo-cta-hero" data-umami-event-wo="ablauf">%s</a></div>\n  </div>\n</section>\n\n'
             % esc(r["st_btn"]))
    return "".join(o)


def packages_html(lang, ws_url):
    r = RD[lang]
    o = ['<section class="pakete" id="pakete">\n  <div class="wrap">\n    <div class="sec-label">%s</div>\n    <h2 class="sec-title">%s</h2>\n    <div class="pk3">\n'
         % (esc(r["pk_label"]), esc(r["pk_title"]))]
    for p in r["pk"]:
        o.append('      <article class="pkg%s" id="%s">\n' % (" feat" if p.get("feat") else "", p["id"]))
        if p.get("tag"):
            o.append('        <div class="pkg-badge">%s</div>\n' % esc(p["tag"]))
        o.append('        <h3>%s</h3>\n        <div class="pkg-price">%s</div>\n' % (esc(p["name"]), esc(p["price"])))
        if p.get("was"):
            o.append('        <div class="pkg-was">%s</div>\n' % esc(p["was"]))
        o.append('        <p class="pkg-desc">%s</p>\n        <ul>\n%s        </ul>\n' % (esc(p["desc"]), "".join('          <li>%s</li>\n' % esc(x) for x in p["items"])))
        o.append('        <p class="pkg-term">%s</p>\n        <a href="#contact" class="pkg-btn" data-umami-event="paket-anfragen" data-umami-event-paket="%s">%s</a>\n      </article>\n'
                 % (esc(p["term"]), p["key"], esc(p["btn"])))
    o.append('    </div>\n')
    if ws_url:
        o.append('    <div class="ws-strip" id="website-abo"><p>%s</p><a href="%s?lang=%s" data-umami-event="website-selbst-teaser">%s</a></div>\n'
                 % (r["ws_strip"], ws_url, lang, esc(r["ws_go"])))
    o.append('    <div class="after" id="nach-dem-start">\n      <div class="sec-label">%s</div>\n      <h3>%s</h3>\n      <div class="af-grid">\n'
             % (esc(r["af_label"]), esc(r["af_title"])))
    for a in r["af"]:
        o.append('        <div class="af" id="%s"><h4>%s</h4><div class="af-price">%s <small>%s</small></div><div class="af-term">%s</div><ul>%s</ul></div>\n'
                 % (a["id"], esc(a["name"]), esc(a["price"]), esc(a["per"]), esc(a["term"]), "".join('<li>%s</li>' % esc(x) for x in a["items"])))
    o.append('      </div>\n      <p class="af-also">%s</p>\n    </div>\n    <p class="pkg-note">%s</p>\n  </div>\n</section>\n\n' % (r["af_also"], esc(r["pk_note"])))
    return "".join(o)


def lang_hint_html():
    """Плашка для DE-страницы: показывается скриптом, если язык браузера ru/uk и выбор ещё не сохранён."""
    data = json.dumps({k: [v[0], v[1], LANG_HINT_CLOSE[k]] for k, v in LANG_HINT.items()}, ensure_ascii=False)
    return ('<div class="lhint" id="lhint" hidden><div class="wrap"><span id="lh-t"></span><a id="lh-a" href="/ru/"></a>'
            '<button type="button" id="lh-x" aria-label="">&times;</button></div></div>\n'
            '<script>(function(){var H=%s,k="lang-choice",s;try{s=localStorage.getItem(k)}catch(_){}if(s)return;'
            'var L=(navigator.languages||[navigator.language||""]).map(function(x){return(x||"").slice(0,2).toLowerCase()}),l=null;'
            'for(var i=0;i<L.length;i++){if(L[i]==="de")return;if(H[L[i]]){l=L[i];break}}if(!l)return;'
            'var b=document.getElementById("lhint");document.getElementById("lh-t").textContent=H[l][0];var a=document.getElementById("lh-a");'
            'a.textContent=H[l][1]+" →";a.href="/"+l+"/";a.lang=l;var x=document.getElementById("lh-x");x.setAttribute("aria-label",H[l][2]);b.lang=l;b.hidden=false;'
            'function save(v){try{localStorage.setItem(k,v)}catch(_){}}'
            'a.addEventListener("click",function(){save(l);try{window.umami&&umami.track("lang-hint",{ziel:l})}catch(_){}});'
            'x.addEventListener("click",function(){save("de");b.hidden=true;try{window.umami&&umami.track("lang-hint",{ziel:"close"})}catch(_){}});})();</script>\n'
            % data)


# Запоминаем выбор языка по клику в переключателе (на всех страницах)
LANG_SAVE_JS = ('<script>document.querySelectorAll(".lang-sw a[hreflang]").forEach(function(a){a.addEventListener("click",function(){'
                'try{localStorage.setItem("lang-choice",a.getAttribute("hreflang"))}catch(_){}})});</script>\n')


def mbar_html(lang, wa):
    r = RD[lang]
    return ('<div class="mbar wait" id="mbar"><a class="mb-demo" href="#contact" data-umami-event="demo-cta-hero" data-umami-event-wo="bar">%s</a>'
            '<a class="mb-wa" href="%s" target="_blank" rel="noopener" aria-label="%s" data-umami-event="demo-whatsapp" data-umami-event-wo="bar">%s</a></div>\n'
            '<script>{const b=document.getElementById("mbar"),h=document.getElementById("top"),c=document.getElementById("contact");'
            'if(b&&h&&"IntersectionObserver"in window){let top=true,ct=false;const u=()=>b.classList.toggle("wait",top||ct);'
            'new IntersectionObserver(e=>{top=e[0].isIntersecting;u()},{threshold:.15}).observe(h);'
            'if(c)new IntersectionObserver(e=>{ct=e[0].isIntersecting;u()},{threshold:.2}).observe(c);}else if(b)b.classList.remove("wait")}</script>\n'
            % (esc(r["bar"][0]), esc(wa), esc(r["bar"][1]), SVG["wa"]))


def form_html(lang, endpoint, cu):
    r = RD[lang]
    o = ['    <form class="contact-form" id="kform" action="%s" method="post" novalidate>\n      <h3>%s</h3>\n' % (endpoint, esc(r["f_title"]))]
    for fid, name, lbl, ph, typ, req, ac in (
            ("f-insta", "instagram", r["f_insta"], r["f_ph_insta"], "text", True, "off"),
            ("f-city", "city", r["f_city"], r["f_ph_city"], "text", True, "address-level2"),
            ("f-contact", "contact", r["f_contact"], r["f_ph_contact"], "text", True, "email"),
            ("f-name", "name", r["f_name"], r["f_ph_name"], "text", False, "name")):
        o.append('      <div class="form-row"><label for="%s">%s%s</label><input id="%s" name="%s" type="%s" autocomplete="%s"%s maxlength="200" placeholder="%s"></div>\n'
                 % (fid, esc(lbl), ' <span class="req" aria-hidden="true">*</span>' if req else "", fid, name, typ, ac, " required" if req else "", esc(ph)))
    o.append('      <input type="hidden" name="termin" value="">\n')
    o.append('      <div class="form-termin" id="kform-termin" hidden><span><b>%s</b> <span class="ft-val"></span><em>%s</em></span><button type="button" aria-label="%s">&times;</button></div>\n'
             % (esc(cu["chip"]), esc(cu["note"]), esc(cu["remove"])))
    o.append('      <div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="website" type="text" tabindex="-1" autocomplete="off"></div>\n')
    o.append('      <button type="submit" class="form-submit">%s</button>\n      <p class="form-under">%s</p>\n      <p class="form-note">%s <a href="/datenschutz.html">Datenschutz</a></p>\n'
             % (esc(r["f_btn"]), esc(r["f_under"]), esc(r["f_note"])))
    o.append('      <div class="form-status" id="kform-status" role="status" aria-live="polite"></div>\n    </form>\n')
    return "".join(o)


FORM_JS = """<script>
(function(){
  var f=document.getElementById('kform'); if(!f) return;
  var st=document.getElementById('kform-status'), ok=document.getElementById('kform-ok'), btn=f.querySelector('.form-submit');
  var t0=Date.now(), label=btn.textContent;
  var MAIL=/^[^\\s@<>"]+@[^\\s@<>"]+\\.[^\\s@<>"]{2,}$/, PHONE=/^\\+?[\\d\\s()\\/-]{6,25}$/;
  function track(n){try{window.umami&&umami.track(n)}catch(_){}}
  function fail(body){
    var mailto="mailto:"+%(mail)s+"?subject="+encodeURIComponent("[Website] Demo ("+%(label)s+")")+"&body="+encodeURIComponent(body);
    st.className='form-status err'; st.innerHTML='';
    st.appendChild(document.createTextNode(%(err)s+' '));
    var a=document.createElement('a');a.href=%(wa)s;a.target='_blank';a.rel='noopener';a.textContent='WhatsApp';st.appendChild(a);
    st.appendChild(document.createTextNode(' · '));
    var b=document.createElement('a');b.href=mailto;b.textContent='E-Mail';st.appendChild(b);
    btn.disabled=false;btn.textContent=label; track('demo-form-fehler'); track('formular-fehler');
  }
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var E=f.elements, ig=E['instagram'].value.trim(), city=E['city'].value.trim(), c=E['contact'].value.trim(), n=E['name'].value.trim();
    var okC=MAIL.test(c)||PHONE.test(c);
    if(!ig||!city||!okC){st.className='form-status err';st.textContent=%(alert)s;(!ig?E['instagram']:!city?E['city']:E['contact']).focus();return;}
    btn.disabled=true;btn.textContent=%(sending)s;st.className='form-status';st.textContent='';
    var tr=E['termin']?E['termin'].value:'';
    var data={kind:'demo',instagram:ig,city:city,contact:c,name:n,termin:tr,stil:(E['stil']?E['stil'].value:''),website:E['website'].value,lang:%(lang)s,page:location.pathname,ms:Date.now()-t0};
    var ctl=window.AbortController?new AbortController():null, tm=setTimeout(function(){if(ctl)ctl.abort();},15000);
    fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data),signal:ctl?ctl.signal:undefined})
      .then(function(r){clearTimeout(tm);return r.json().catch(function(){return {};}).then(function(j){if(!r.ok||!j.ok)throw 0;});})
      .then(function(){f.hidden=true;ok.hidden=false;ok.focus();track('demo-form-gesendet');track('formular-gesendet');})
      .catch(function(){clearTimeout(tm);fail('Instagram: '+ig+'\\nStadt: '+city+'\\nKontakt: '+c+(n?'\\nName: '+n:'')+(tr?'\\nTermin: '+tr:'')+(E['stil']&&E['stil'].value?'\\nStil: '+E['stil'].value:''));});
  });
})();
</script>
"""


def projekte_html(lang, cases, case_html_fn):
    """Тело закрытой страницы /projekte/ (noindex, не в меню, не в sitemap)."""
    r = RD[lang]
    o = ['<main id="inhalt" tabindex="-1">\n<section class="pj">\n  <div class="wrap">\n    <h1>%s</h1>\n    <p class="pj-sub">%s</p>\n    <div class="pj-grid">\n'
         % (esc(r["pj_title"]), esc(r["pj_sub"]))]
    for c in cases:
        o.append(case_html_fn(c))
    o.append('      <div class="case no-img"><div class="case-tag">YouTube · TikTok</div><h3>%s</h3><p>%s</p></div>\n' % (esc(r["pj_social"][0]), esc(r["pj_social"][1])))
    o.append('    </div>\n    <div class="pj-end"><p>%s</p><a href="%s#contact" class="btn-demo" data-umami-event="demo-cta-hero" data-umami-event-wo="projekte">%s</a></div>\n'
             % (esc(r["pj_end"]), "/" + ("" if lang == "de" else lang + "/"), esc(r["btn_demo"])))
    o.append('  </div>\n</section>\n</main>\n')
    return "".join(o)
