"""Подарочный сертификат «Подарите подруге сайт» — 100 € (17.12.2026).

Подключается в build_site.py: плашка над шапкой (сезон), строка в «Пакетах», блок #geschenk после пакетов,
вопрос в FAQ. Решения: Uslugi/plan/ideya-sajt-v-podarok.md (14.12) + ответы Оли 17.12:
решение 25.12: сайт по шаблону на 2 языках (DE + UA/RU), домен не входит
(говорим лично); 2 месяца хостинга + QR-карточка, потом подписка (мин. 12 мес.) или покупка;
100 € засчитываются в любой пакет (450 € и 550 €); пока нет Stripe — кнопка WhatsApp; не суммируется с бонусом 50 €.
Тексты сверены с постом Instagram Dg_IUGpguht (6 слайдов).
"""
import datetime
import html
import json
from urllib.parse import quote

import preise as PR   # цены «второй язык» и 19 €/мес — одни на весь сайт

DIRECT = "https://ig.me/m/olha.polishchuk.web"     # открывает Direct с Олей
SAMPLE_NO = "WEB-26-0001-K7"                         # номер на образце открытки (префикс — решение Оли)
BAR_UNTIL = "2027-01-07"                             # плашка видна до 06.01.2027 включительно (время Берлина)


def esc(s):
    return html.escape(s, quote=True)


T = {
    "ru": dict(
        bar="🎁 Подарочный сертификат · 100 € — сайт для подруги", bar_go="Подробнее →", bar_close="Закрыть",
        label="Подарочный сертификат",
        h2=("Что подарить подруге, у которой есть всё?", "Сайт."),
        sub="Своего сайта у неё ещё нет. А он работает на неё каждый день: работы, услуги и контакты на одной странице.",
        card_k="Сертификат на сайт", card_t="Сайт-старт — готов сразу:",
        items=["сайт по шаблону — одна страница", "2 языка с переключателем: немецкий + украинский или русский", "6–8 фото работ, 3–5 услуг, контакты", "кнопки Instagram и WhatsApp",
               "2 месяца размещения (хостинг)", "карточка с QR-кодом на её сайт — файл для печати", "картинка для Stories «У меня теперь есть сайт»", "Impressum и Datenschutz (данные для них даёт подруга)"],
        then_t="Через 2 месяца она решает сама:",
        then=["подписка — 19 €/мес, минимум 12 месяцев", "покупка — доплата 350 €, и сайт её навсегда (цена 450 €, 100 € уже засчитаны)",
              "не нужен — сайт просто отключается, платить ничего не надо"],
        worth=("Если считать отдельно", "второй язык", "2 месяца сайта по {m} €", "QR-карточка и картинка для Stories", "входит", "Вместе", "По сертификату"),
        noabo="Никаких автоматических списаний: перед концом второго месяца я сама напишу ей и спрошу, что она выбирает.",
        how="Как это работает",
        steps=[("Напишите «ПОДАРОК»", "в WhatsApp или Direct — я отвечу и всё расскажу."),
               ("Пришлите её Instagram", "по нему я соберу её работы и стиль."),
               ("Оплатите 100 €", "сначала покажу превью её сайта."),
               ("Вручите подарок", "через 2–3 дня пришлю открытку-сертификат с номером (картинка и PDF) и ссылку на её сайт. Хотите вручить лично — распечатаю открытку A6.")],
        btn_wa="Написать «ПОДАРОК» в WhatsApp", btn_dm="Написать в Direct", btn_pay="Оплатить сертификат · 100 €",
        wa="ПОДАРОК 🎁 Хочу подарить сертификат на сайт.",
        fine="Сертификат действует 3 года — до 31.12.2029. Его можно передать другому человеку; на деньги не обменивается. Не суммируется с бонусом 50 € за рекомендацию. Kleinunternehmerin nach § 19 UStG — без НДС.",
        c_lab="Подарочный сертификат", c_title=("Твой сайт", "уже ждёт"), c_for="для", c_from="от",
        c_to="Елена", c_by="Ирина", c_stamp="Образец",
        hint0="Нажмите на конверт", hint1="Так выглядит открытка — с номером и именами",
        aria0="Открыть конверт — образец сертификата", aria1="Закрыть конверт",
        strip="<b>Подарить сайт?</b> Сертификат на 100 € — подруга получает Сайт-старт.", strip_go="Подробнее →",
        faq=("Можно ли подарить сайт?",
             "Да. Сертификат на 100 € — это Сайт-старт для подруги: одна страница на двух языках с её работами, услугами и контактами, 2 месяца размещения и карточка с QR-кодом включены. Действует 3 года, его можно передать.",
             "Подробнее →"),
    ),
    "uk": dict(
        bar="🎁 Подарунковий сертифікат · 100 € — сайт для подруги", bar_go="Детальніше →", bar_close="Закрити",
        label="Подарунковий сертифікат",
        h2=("Що подарувати подрузі, у якої є все?", "Сайт."),
        sub="Власного сайту в неї ще немає. А він працює на неї щодня: роботи, послуги й контакти на одній сторінці.",
        card_k="Сертифікат на сайт", card_t="Сайт-старт — готовий одразу:",
        items=["сайт за шаблоном — одна сторінка", "2 мови з перемикачем: німецька + українська або російська", "6–8 фото робіт, 3–5 послуг, контакти", "кнопки Instagram і WhatsApp",
               "2 місяці розміщення (хостинг)", "картка з QR-кодом на її сайт — файл для друку", "картинка для Stories «У мене тепер є сайт»", "Impressum і Datenschutz (дані для них дає подруга)"],
        then_t="Через 2 місяці вона вирішує сама:",
        then=["підписка — 19 €/міс., мінімум 12 місяців", "купівля — доплата 350 €, і сайт її назавжди (ціна 450 €, 100 € уже зараховано)",
              "не потрібен — сайт просто вимикається, платити нічого не треба"],
        worth=("Якщо рахувати окремо", "друга мова", "2 місяці сайту по {m} €", "QR-картка й картинка для Stories", "входить", "Разом", "За сертифікатом"),
        noabo="Жодних автоматичних списань: перед кінцем другого місяця я сама напишу їй і запитаю, що вона обирає.",
        how="Як це працює",
        steps=[("Напишіть «ПОДАРУНОК»", "у WhatsApp або Direct — я відповім і все розповім."),
               ("Надішліть її Instagram", "за ним я зберу її роботи та стиль."),
               ("Оплатіть 100 €", "спершу покажу превʼю її сайту."),
               ("Вручіть подарунок", "за 2–3 дні надішлю листівку-сертифікат із номером (картинка і PDF) та посилання на її сайт. Хочете вручити особисто — роздрукую листівку A6.")],
        btn_wa="Написати «ПОДАРУНОК» у WhatsApp", btn_dm="Написати в Direct", btn_pay="Оплатити сертифікат · 100 €",
        wa="ПОДАРУНОК 🎁 Хочу подарувати сертифікат на сайт.",
        fine="Сертифікат діє 3 роки — до 31.12.2029. Його можна передати іншій людині; на гроші не обмінюється. Не поєднується з бонусом 50 € за рекомендацію. Kleinunternehmerin nach § 19 UStG — без ПДВ.",
        c_lab="Подарунковий сертифікат", c_title=("Твій сайт", "уже чекає"), c_for="для", c_from="від",
        c_to="Олена", c_by="Ірина", c_stamp="Зразок",
        hint0="Натисніть на конверт", hint1="Так виглядає листівка — з номером та іменами",
        aria0="Відкрити конверт — зразок сертифіката", aria1="Закрити конверт",
        strip="<b>Подарувати сайт?</b> Сертифікат на 100 € — подруга отримує Сайт-старт.", strip_go="Детальніше →",
        faq=("Чи можна подарувати сайт?",
             "Так. Сертифікат на 100 € — це Сайт-старт для подруги: одна сторінка двома мовами з її роботами, послугами й контактами, 2 місяці розміщення й картка з QR-кодом включені. Діє 3 роки, його можна передати.",
             "Детальніше →"),
    ),
    "de": dict(
        bar="🎁 Geschenkgutschein · 100 € — Website für die Freundin", bar_go="Mehr →", bar_close="Schließen",
        label="Geschenkgutschein",
        h2=("Was schenkt man einer Freundin, die schon alles hat?", "Eine Website."),
        sub="Eine eigene Website hat sie noch nicht. Dabei arbeitet sie jeden Tag für sie: Arbeiten, Leistungen und Kontakt auf einer Seite.",
        card_k="Gutschein für eine Website", card_t="Website-Start — sofort fertig:",
        items=["Website nach Vorlage — eine Seite", "2 Sprachen mit Umschalter: Deutsch + Ukrainisch oder Russisch", "6–8 Fotos ihrer Arbeiten, 3–5 Leistungen, Kontakt", "Buttons für Instagram und WhatsApp",
               "2 Monate Hosting", "Karte mit QR-Code zu ihrer Website — Datei zum Drucken", "Bild für die Instagram-Story: „Ich habe jetzt eine Website“", "Impressum und Datenschutz (die Angaben macht die Freundin)"],
        then_t="Nach 2 Monaten entscheidet sie selbst:",
        then=["Abo — 19 € im Monat, mindestens 12 Monate", "Kauf — 350 € dazu, und die Website gehört ihr für immer (Preis 450 €, die 100 € sind angerechnet)",
              "nicht gebraucht — die Website geht einfach offline, es kostet nichts"],
        worth=("Einzeln gerechnet", "zweite Sprache", "2 Monate Website je {m} €", "QR-Karte und Story-Bild", "inklusive", "Zusammen", "Mit dem Gutschein"),
        noabo="Keine automatischen Abbuchungen: Vor Ende des zweiten Monats schreibe ich ihr und frage, wofür sie sich entscheidet.",
        how="So funktioniert’s",
        steps=[("Schreiben Sie „GESCHENK“", "per WhatsApp oder Instagram-Direct — ich antworte und erkläre alles."),
               ("Schicken Sie ihren Instagram", "daraus stelle ich ihre Arbeiten und ihren Stil zusammen."),
               ("Zahlen Sie 100 €", "vorher zeige ich Ihnen eine Vorschau ihrer Website."),
               ("Überreichen Sie das Geschenk", "in 2–3 Tagen schicke ich die Gutscheinkarte mit Nummer (Bild und PDF) und den Link zu ihrer Website. Persönlich überreichen? Ich drucke die Karte in A6.")],
        btn_wa="„GESCHENK“ per WhatsApp", btn_dm="Per Instagram-Direct", btn_pay="Gutschein bezahlen · 100 €",
        wa="GESCHENK 🎁 Ich möchte einen Website-Gutschein verschenken.",
        fine="Gültig 3 Jahre — bis 31.12.2029. Übertragbar, keine Barauszahlung. Nicht kombinierbar mit dem Empfehlungsbonus von 50 €. Kleinunternehmerin nach § 19 UStG — ohne Umsatzsteuer.",
        c_lab="Geschenkgutschein", c_title=("Deine Website", "wartet schon"), c_for="für", c_from="von",
        c_to="Elena", c_by="Irina", c_stamp="Muster",
        hint0="Tippen Sie auf den Umschlag", hint1="So sieht die Karte aus — mit Nummer und Namen",
        aria0="Umschlag öffnen — Muster-Gutschein", aria1="Umschlag schließen",
        strip="<b>Eine Website verschenken?</b> Gutschein für 100 € — die Freundin bekommt einen Website-Start.", strip_go="Mehr dazu →",
        faq=("Kann man eine Website verschenken?",
             "Ja. Der Gutschein für 100 € ist ein Website-Start für die Freundin: eine Seite in zwei Sprachen mit ihren Arbeiten, Leistungen und Kontakt, 2 Monate Hosting und eine Karte mit QR-Code sind inklusive. Gültig 3 Jahre, übertragbar.",
             "Mehr dazu →"),
    ),
}

IG_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
          '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>')


def worth_html(t):
    """«Если считать отдельно»: только реальные цены из preise.py (UWG)."""
    m = PR.PRICES["monthly"]
    lang2 = [x["price"] for x in PR.PRICES["options"] if x["id"] == "lang2"][0]
    h, a, b, qr, inc, total, card = t["worth"]
    row = '<div%s><span>%s</span><b>%s</b></div>'
    return ('<div class="gs-worth"><p>%s</p>' % esc(h) + row % ("", esc(a), "%d €" % lang2) + row % ("", esc(b.format(m=m)), "%d €" % (2 * m))
            + row % ("", esc(qr), esc(inc)) + row % (' class="sum"', esc(total), "<s>%d €</s>" % (lang2 + 2 * m)) + row % (' class="now"', esc(card), "100 €") + '</div>\n')


def wa_href(lang, wa_num):
    return "https://wa.me/%s?text=%s" % (wa_num, quote(T[lang]["wa"]))


def faq_item(lang):
    q, a, more = T[lang]["faq"]
    return (q, a, "#geschenk", more)


def bar_active(today=None):
    today = today or datetime.date.today()
    return today < datetime.date.fromisoformat(BAR_UNTIL)


def bar_html(lang):
    """Сезонная плашка над шапкой. Скрывается: при сборке после BAR_UNTIL, в браузере — скриптом по дате и после «×»."""
    if not bar_active():
        return ""
    t = T[lang]
    return ('<div class="gbar" id="gbar" hidden><div class="wrap"><a href="#geschenk" data-umami-event="geschenk-banner">'
            '<span class="gb-t">%s</span> <span class="gb-go">%s</span></a>'
            '<button type="button" id="gbar-x" aria-label="%s">&times;</button></div></div>\n'
            '<script>(function(){var b=document.getElementById("gbar");if(!b)return;'
            'if(Date.now()>=Date.parse("%sT00:00:00+01:00"))return;'
            'try{if(sessionStorage.getItem("gbar-x"))return}catch(_){}b.hidden=false;'
            'document.getElementById("gbar-x").addEventListener("click",function(){b.hidden=true;try{sessionStorage.setItem("gbar-x","1")}catch(_){}})})();</script>\n'
            % (esc(t["bar"]), esc(t["bar_go"]), esc(t["bar_close"]), BAR_UNTIL))


def strip_html(lang):
    t = T[lang]
    return ('    <div class="ws-strip gs-strip"><p>🎁 %s</p><a href="#geschenk" data-umami-event="geschenk-paket">%s</a></div>\n'
            % (t["strip"], esc(t["strip_go"])))


def envelope_html(lang):
    t = T[lang]
    return ('      <div class="gs-vis">\n        <div class="genv" id="genv">\n'
            '          <button class="genv-btn" type="button" aria-expanded="false" aria-label="%s" data-a0="%s" data-a1="%s" data-umami-event="geschenk-umschlag">\n'
            '            <span class="genv-back" aria-hidden="true"></span>\n'
            '            <span class="genv-cert" lang="%s"><span class="c-stamp">%s</span><span class="c-lab">%s</span>'
            '<span class="c-title">%s <i>%s</i></span>'
            '<span class="c-row"><span><span class="c-who">%s<b>%s</b></span><span class="c-who">%s<b>%s</b></span></span><span class="c-qr"><img src="/images/qr-%s.svg" alt="" width="66" height="66" loading="lazy" decoding="async"></span><span class="c-sum">100 €</span></span>'
            '<span class="c-foot"><span>olhapolishchuk.de</span><span>№ %s</span></span></span>\n'
            '            <span class="genv-front" aria-hidden="true"></span>\n            <span class="genv-flap" aria-hidden="true"></span>\n'
            '            <span class="genv-seal" aria-hidden="true"><img src="/images/logo-navy-96.webp" alt="" width="96" height="96" loading="lazy" decoding="async"></span>\n'
            '          </button>\n        </div>\n        <p class="genv-hint" id="genv-hint" aria-live="polite" data-h0="%s" data-h1="%s">%s</p>\n      </div>\n'
            % (esc(t["aria0"]), esc(t["aria0"]), esc(t["aria1"]), lang, esc(t["c_stamp"]), esc(t["c_lab"]),
               esc(t["c_title"][0]), esc(t["c_title"][1]), esc(t["c_for"]), esc(t["c_to"]), esc(t["c_from"]), esc(t["c_by"]), lang,
               SAMPLE_NO, esc(t["hint0"]), esc(t["hint1"]), esc(t["hint0"])))


def section_html(lang, wa_num, wa_icon, gift_link=""):
    t = T[lang]
    wa = wa_href(lang, wa_num)
    o = ['<section class="geschenk" id="geschenk">\n  <div class="wrap">\n  <div class="gs-box">\n    <div class="gs-top">\n']
    o.append('      <div class="gs-head">\n        <div class="sec-label">%s</div>\n        <h2 class="sec-title">%s <em>%s</em></h2>\n        <p class="gs-sub">%s</p>\n      </div>\n'
             % (esc(t["label"]), esc(t["h2"][0]), esc(t["h2"][1]), esc(t["sub"])))
    o.append(envelope_html(lang))
    o.append('      <div class="gs-card">\n        <div class="gs-card-h"><span>%s</span><b>100 €</b></div>\n        <p class="gs-card-t">%s</p>\n        <ul class="gs-inc">%s</ul>\n'
             % (esc(t["card_k"]), esc(t["card_t"]), "".join("<li>%s</li>" % esc(x) for x in t["items"])))
    o.append('        ' + worth_html(t))
    o.append('        <p class="gs-card-t">%s</p>\n        <ul class="gs-then">%s</ul>\n        <p class="gs-noabo">%s</p>\n      </div>\n    </div>\n'
             % (esc(t["then_t"]), "".join("<li>%s</li>" % esc(x) for x in t["then"]), esc(t["noabo"])))
    o.append('    <h3 class="gs-how">%s</h3>\n    <ol class="gs-steps">\n' % esc(t["how"]))
    for i, (h, p) in enumerate(t["steps"], 1):
        o.append('      <li><span class="gs-n" aria-hidden="true">%d</span><div><b>%s</b> <span>%s</span></div></li>\n' % (i, esc(h), esc(p)))
    o.append('    </ol>\n    <div class="gs-acts">\n')
    if gift_link:   # когда появится Stripe Payment Link (GIFT_LINK в build_site.py)
        o.append('      <a class="gs-pay" href="%s" target="_blank" rel="noopener" data-umami-event="geschenk-cta">%s</a>\n' % (esc(gift_link), esc(t["btn_pay"])))
    o.append('      <a class="gs-wa" href="%s" target="_blank" rel="noopener" data-umami-event="geschenk-whatsapp">%s%s</a>\n' % (esc(wa), wa_icon, esc(t["btn_wa"])))
    o.append('      <a class="gs-dm" href="%s" target="_blank" rel="noopener" data-umami-event="geschenk-direct">%s%s</a>\n' % (DIRECT, IG_SVG, esc(t["btn_dm"])))
    o.append('    </div>\n    <p class="gs-fine">%s</p>\n  </div>\n  </div>\n</section>\n\n' % esc(t["fine"]))
    o.append(JS)
    return "".join(o)


JS = r"""<script>
(function(){
  var w=document.getElementById('genv'); if(!w) return;
  var b=w.querySelector('.genv-btn'), h=document.getElementById('genv-hint'), t;
  b.addEventListener('click',function(){
    clearTimeout(t);
    var open=!w.classList.contains('is-open');
    w.classList.toggle('is-open',open); w.classList.toggle('is-closing',!open);
    b.setAttribute('aria-expanded',open?'true':'false');
    b.setAttribute('aria-label',open?b.dataset.a1:b.dataset.a0);
    h.textContent=open?h.dataset.h1:h.dataset.h0;
    if(!open) t=setTimeout(function(){w.classList.remove('is-closing')},800);
  });
})();
</script>
"""

CSS = r"""
/* GESCHENK — сертификат 100 € (17.12.2026) */
.gbar{background:var(--ink);color:#fff;font-size:14px}
.gbar .wrap{display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding-top:4px;padding-bottom:4px}
.gbar a{color:#fff;text-align:center;line-height:1.35;padding:6px 0;min-height:40px;display:inline-flex;align-items:center;flex-wrap:wrap;justify-content:center;gap:0 6px}
.gbar .gb-go{color:var(--amber-light);font-weight:700;white-space:nowrap}
.gbar a:hover .gb-t{text-decoration:underline;text-underline-offset:3px}
.gbar button{flex-shrink:0;border:0;background:none;color:rgba(255,255,255,.7);font-size:22px;line-height:1;width:40px;height:40px;cursor:pointer}
.gbar button:hover{color:#fff}
.gs-strip{margin-top:12px;border-color:rgba(212,139,58,.55);background:var(--amber-pale)}
.geschenk{padding:88px 0}
.gs-box{background:linear-gradient(160deg,#FDF6EC 0%,#FBEBD9 100%);border:1px solid rgba(212,139,58,.25);border-radius:22px;padding:48px}
.gs-top{display:grid;grid-template-columns:1.1fr .9fr;grid-template-areas:"head vis" "card vis";gap:8px 48px;align-items:start}
.gs-head{grid-area:head}.gs-vis{grid-area:vis;align-self:center}.gs-card{grid-area:card}
.geschenk .sec-title{margin-bottom:14px;max-width:22ch}
.geschenk .sec-title em{font-style:italic;color:#B4572F}
.gs-sub{color:var(--ink-soft);font-size:17px;max-width:46ch;margin-bottom:24px}
.gs-card{background:#fff;border-radius:16px;padding:26px 28px;box-shadow:0 10px 30px rgba(30,42,74,.07)}
.gs-card-h{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-bottom:1px solid var(--line);padding-bottom:12px;margin-bottom:14px}
.gs-card-h span{font-size:11.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#B4572F}
.gs-card-h b{font-family:'DM Serif Display',serif;font-weight:400;font-size:2.2rem;line-height:1;color:var(--ink)}
.gs-card-t{font-weight:700;margin:4px 0 8px}
.gs-card ul{list-style:none;padding:0;margin:0 0 16px}
.gs-card li{position:relative;padding-left:22px;margin:6px 0;color:var(--ink-soft);font-size:15px;line-height:1.5}
.gs-inc li::before{content:"";position:absolute;left:4px;top:.6em;width:7px;height:7px;border-radius:50%;background:var(--amber)}
.gs-then li::before{content:"→";position:absolute;left:0;top:0;color:#B4572F;font-weight:700}
.gs-worth{border:1px dashed var(--amber);border-radius:12px;padding:12px 16px;margin:0 0 18px;font-size:14.5px}
.gs-worth p{font-weight:700;margin:0 0 6px}
.gs-worth div{display:flex;justify-content:space-between;gap:12px;padding:3px 0;color:var(--ink-soft)}
.gs-worth b{color:var(--ink);white-space:nowrap}
.gs-worth .sum{border-top:1px solid var(--line);margin-top:5px;padding-top:7px}
.gs-worth .now{color:var(--ink);font-weight:700}.gs-worth .now b{color:#B4572F;font-size:17px}
.gs-noabo{font-size:14px;color:var(--ink);background:var(--amber-pale);border-radius:10px;padding:10px 14px;margin:0}
.gs-how{font-family:'DM Serif Display',serif;font-weight:400;font-size:clamp(1.4rem,2.2vw,1.8rem);margin:44px 0 18px}
.gs-steps{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.gs-steps li{display:flex;gap:12px;align-items:flex-start;background:rgba(255,255,255,.7);border-radius:14px;padding:16px;font-size:14.5px;line-height:1.5;color:var(--ink-soft)}
.gs-steps b{display:block;color:var(--ink);font-size:15.5px;margin-bottom:2px}
.gs-n{flex-shrink:0;width:34px;height:34px;border-radius:50%;background:var(--ink);color:#fff;display:flex;align-items:center;justify-content:center;font-family:'DM Serif Display',serif;font-size:17px}
.gs-acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.gs-acts a{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:12px 22px;border-radius:var(--r);font-weight:700;font-size:15px;transition:all .2s}
.gs-acts svg{width:20px;height:20px;flex-shrink:0}
.gs-pay{background:var(--amber);color:#fff;box-shadow:0 10px 26px rgba(212,139,58,.32)}
.gs-pay:hover{background:var(--amber-light)}
.gs-wa{background:#25D366;color:#fff}
.gs-wa:hover{filter:brightness(1.06);transform:translateY(-1px)}
.gs-wa svg{fill:currentColor}
.gs-dm{border:1.5px solid var(--ink);color:var(--ink);background:#fff}
.gs-dm:hover{background:var(--ink);color:#fff}
.gs-fine{margin-top:18px;font-size:12.5px;color:var(--ink-soft);max-width:80ch}

/* конверт → сертификат */
.genv{position:relative;width:min(380px,100%);aspect-ratio:1/.86;container-type:inline-size;margin:0 auto}
.genv-btn{position:absolute;left:0;right:0;bottom:0;width:100%;aspect-ratio:1.56;padding:0;border:0;background:none;cursor:pointer;perspective:900px;-webkit-tap-highlight-color:transparent;transition:transform .25s ease}
.genv-btn:hover{transform:translateY(-3px)}
.genv-btn:focus-visible{outline:3px solid var(--amber);outline-offset:6px;border-radius:10px}
.genv-btn>span{position:absolute;display:block}
.genv-back{inset:0;background:#E6D2BA;border-radius:8px;z-index:1;box-shadow:0 14px 30px rgba(30,42,74,.16)}
.genv-front{inset:0;z-index:3;border-radius:0 0 8px 8px;background:#F5E8D8;clip-path:polygon(0 0,50% 56%,100% 0,100% 100%,0 100%)}
.genv-front::after{content:"";position:absolute;inset:0;background:#EEDDC7;clip-path:polygon(0 100%,50% 50%,100% 100%)}
.genv-flap{left:0;right:0;top:0;height:60%;z-index:4;background:#EBD8C1;clip-path:polygon(0 0,100% 0,50% 100%);transform-origin:50% 0;transform:rotateX(0);transition:transform .45s ease .62s,z-index 0s .84s}
.genv-seal{z-index:5;left:50%;top:60%;width:22cqw;height:22cqw;margin:-11cqw 0 0 -11cqw;border-radius:50%;padding:1.1cqw;background:radial-gradient(circle at 35% 30%,#E3A27E,#C9714B 65%,#A9573A);box-shadow:0 3px 8px rgba(120,50,20,.35);transition:opacity .2s ease .9s,transform .2s ease .9s}
.genv-seal img{display:block;width:100%;height:100%;border-radius:50%}
.genv-cert{left:6%;width:88%;bottom:5%;height:90%;z-index:2;border-radius:10px;background:var(--ink);color:#fff;text-align:left;padding:5.2cqw 5.6cqw 4cqw;box-shadow:0 10px 26px rgba(30,42,74,.3);overflow:hidden}
.genv-cert::before{content:"";position:absolute;inset:2.4cqw;border:1px solid rgba(227,162,126,.35);border-radius:6px;pointer-events:none}
.genv-cert .c-lab{display:block;font-size:2.6cqw;letter-spacing:.2em;text-transform:uppercase;color:#E3A27E;font-weight:600}
.genv-cert .c-title{display:block;font-family:'DM Serif Display',serif;font-size:6.6cqw;line-height:1.1;margin-top:1.6cqw;padding-right:14cqw}
.genv-cert .c-title i{color:#E3A27E}
.genv-cert .c-row{display:flex;justify-content:space-between;align-items:flex-end;margin-top:3cqw;padding-top:3cqw;border-top:1px solid rgba(255,255,255,.15)}
.genv-cert .c-who{display:block;font-size:2.6cqw;color:rgba(255,255,255,.6);line-height:1.9}
.genv-cert .c-who b{font-family:'DM Serif Display',serif;font-style:italic;font-weight:400;font-size:4.6cqw;color:#fff;margin-left:1.6cqw}
.genv-cert .c-qr{display:block;width:16.5cqw;height:16.5cqw;background:#FDF3E6;border-radius:1.4cqw;overflow:hidden;flex-shrink:0;margin:0 1cqw}
.genv-cert .c-qr img{display:block;width:100%;height:100%}
.genv-cert .c-sum{font-family:'DM Serif Display',serif;font-size:11cqw;line-height:1;color:#E3A27E;white-space:nowrap}
.genv-cert .c-foot{display:flex;justify-content:space-between;margin-top:3cqw;font-size:2.5cqw;color:rgba(255,255,255,.55);letter-spacing:.04em}
.genv-cert .c-stamp{position:absolute;right:5cqw;top:4.6cqw;transform:rotate(-12deg);border:1.5px solid rgba(255,255,255,.55);border-radius:4px;padding:.6cqw 1.6cqw;font-size:2.5cqw;letter-spacing:.18em;text-transform:uppercase;font-weight:600;color:rgba(255,255,255,.75)}
.genv.is-open .genv-flap{transform:rotateX(180deg);z-index:1;transition:transform .45s ease,z-index 0s .22s}
.genv.is-open .genv-seal{opacity:0;transform:scale(.6);transition:opacity .15s ease,transform .15s ease}
.genv.is-open .genv-cert{animation:gCertOut 1s cubic-bezier(.3,.7,.25,1) .35s both}
.genv.is-closing .genv-cert{animation:gCertIn .7s cubic-bezier(.5,0,.6,1) both}
@keyframes gCertOut{0%{transform:translateY(0);z-index:2}50%{transform:translateY(-80%) rotate(0);z-index:2}51%{z-index:6}100%{transform:translateY(-36%) rotate(-3deg) scale(1.05);z-index:6;box-shadow:0 22px 40px rgba(30,42,74,.35)}}
@keyframes gCertIn{0%{transform:translateY(-36%) rotate(-3deg) scale(1.05);z-index:6}45%{transform:translateY(-80%) rotate(0);z-index:6}46%{z-index:2}100%{transform:translateY(0);z-index:2}}
.genv-hint{text-align:center;font-size:14px;color:var(--ink-soft);margin:10px 0 0;min-height:1.5em}
.genv-hint::before{content:"✉ ";color:#C9714B}

@media (max-width:980px){.gs-steps{grid-template-columns:repeat(2,1fr)}}
@media (max-width:860px){
  .geschenk{padding:56px 0}
  .gs-box{padding:28px 18px;border-radius:18px}
  .gs-top{grid-template-columns:1fr;grid-template-areas:"head" "vis" "card";gap:8px}
  .gs-vis{margin-bottom:18px}
  .gs-card{padding:20px 18px}
  .gs-acts a{width:100%}
}
@media (max-width:560px){.gs-steps{grid-template-columns:1fr}.gbar{font-size:13.5px}}
@media (prefers-reduced-motion:reduce){
  .genv-btn,.genv-flap,.genv-seal,.gs-acts a{transition:none!important}
  .genv.is-open .genv-cert,.genv.is-closing .genv-cert{animation-duration:.01ms!important;animation-delay:0s!important}
}
@media print{.gbar{display:none}}
"""
