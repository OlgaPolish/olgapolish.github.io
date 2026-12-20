"""Галерея примеров «хочу такой же» (#beispiele) — задание 19.12.2026.

Подключается из build_site.py:  import galerie as G
  G.CSS                       — стили (после RDM.CSS)
  G.section_html(lang, t, wa_num, root) — вся секция #beispiele (карусель + фильтр + «до → после»)
  G.form_stil(lang)           — скрытое поле stil + плашка «Выбран стиль» над формой
  G.JS                        — карусель с фильтром (заменяет старый DEMO_JS), выбор стиля, живой экран, ползунок Instagram
Порядок слайдов меняется одной строкой ORDER (после замера Umami 05.01.2027 — по demo-open).
"""
import html
import os
from urllib.parse import quote

ORDER = ["midna", "lila", "salbei", "elle", "rose", "makova", "feinschliff"]

NAMES = {"midna": "Midna Nails", "lila": "Studio Lila", "salbei": "SALBEI", "elle": "Elle's Beauty Studio",
         "rose": "ROSÉ beauty space", "makova": "MAKOVA", "feinschliff": "Feinschliff"}

NISCHE = {"midna": "naegel", "lila": "haare", "salbei": "naegel", "elle": "naegel wimpern multi",
          "rose": "naegel wimpern", "makova": "multi naegel wimpern", "feinschliff": "naegel"}

# «До → после» (Instagram → сайт): реальная клиентка, согласие Яны получено 20.12.2026.
# Картинки — скриншоты с телефона, ширина 600 px, WebP. Нет файлов → блок не выводится.
INSTA_BEFORE = "/images/insta/jana-vorher.webp"
INSTA_AFTER = "/images/insta/jana-nachher.webp"

TX = {
    "ru": dict(
        btn="Хочу такой — с моими фото →", chosen="Выбран стиль:", change="изменить", remove="Убрать стиль",
        open="Открыть живой сайт ↗", note="Фото, отзывы и данные на примерах — только для образца. Ваше демо я соберу из ваших фото.",
        f_aria="Фильтр по направлению",
        filters=[("all", "Все"), ("naegel", "Ногти"), ("haare", "Волосы"), ("wimpern", "Ресницы и брови"), ("multi", "Студия со многими услугами")],
        own_title="Здесь может быть ваша студия",
        own_text="Бесплатное демо за 2–3 дня — с фото из вашего Instagram. Понравится — оставим, нет — ничего не должны.",
        own_btn="Заказать демо →", own_wa="Написать в WhatsApp", own_frame="Ваша студия · ваши фото",
        own_wa_text="Здравствуйте, Оля! Хочу бесплатное демо сайта. Мой Instagram: ", own_name="Свой дизайн",
        ba_text="Вы присылаете ссылку на Instagram — я делаю из него сайт.",
        ba_who="Настоящий пример: JANA NAILS & Beauty, Дюссельдорф-Бенрат",
        ba_l=("Instagram", "Сайт"), ba_aria="Сравнить Instagram и сайт",
        slides=dict(
            midna=(("Ногти", "DE/UA", "Курсы маникюра"), "Для студии, которая ещё и обучает: цены в два уровня, программа курсов."),
            lila=(("Волосы", "DE/UA/RU", "До/после"), "Для парикмахера: цены по длине волос, галерея до/после, запись в WhatsApp."),
            salbei=(("Ногти", "DE/UA", "Аренда места"), "Для студии, которая сдаёт рабочие места: клиенткам — запись, мастерам — аренда."),
            elle=(("Несколько услуг", "DE/RU", "Цены по мастерам"), "Для студии премиум-класса: прайс по стилистам, правила отмены на виду."),
            rose=(("Ногти, ресницы, брови", "DE/RU", "Анимация лепестков"), "Для нежного, элегантного образа: услуги плитками, подробный прайс."),
            makova=(("Много услуг", "DE/UA", "Свой цветовой стиль"), "Для студии, где всё в одном месте: ногти, массаж, брови, макияж, мастер-классы."),
            feinschliff=(("Ногти", "DE", "Просто и быстро"), "Для мастера, которому нужен понятный сайт: услуги, цены, часы работы, запись."))),
    "uk": dict(
        btn="Хочу такий — з моїми фото →", chosen="Обраний стиль:", change="змінити", remove="Прибрати стиль",
        open="Відкрити живий сайт ↗", note="Фото, відгуки й дані в прикладах — лише для зразка. Ваше демо я зберу з ваших фото.",
        f_aria="Фільтр за напрямом",
        filters=[("all", "Усі"), ("naegel", "Нігті"), ("haare", "Волосся"), ("wimpern", "Вії та брови"), ("multi", "Студія з багатьма послугами")],
        own_title="Тут може бути ваша студія",
        own_text="Безкоштовне демо за 2–3 дні — з фото з вашого Instagram. Сподобається — залишимо, ні — нічого не винні.",
        own_btn="Замовити демо →", own_wa="Написати в WhatsApp", own_frame="Ваша студія · ваші фото",
        own_wa_text="Вітаю, Олю! Хочу безкоштовне демо сайту. Мій Instagram: ", own_name="Власний дизайн",
        ba_text="Ви надсилаєте посилання на Instagram — я роблю з нього сайт.",
        ba_who="Справжній приклад: JANA NAILS & Beauty, Дюссельдорф-Бенрат",
        ba_l=("Instagram", "Сайт"), ba_aria="Порівняти Instagram і сайт",
        slides=dict(
            midna=(("Нігті", "DE/UA", "Курси манікюру"), "Для студії, яка ще й навчає: ціни у два рівні, програма курсів."),
            lila=(("Волосся", "DE/UA/RU", "До/після"), "Для перукаря: ціни за довжиною волосся, галерея до/після, запис у WhatsApp."),
            salbei=(("Нігті", "DE/UA", "Оренда місця"), "Для студії, яка здає робочі місця: клієнткам — запис, майстриням — оренда."),
            elle=(("Кілька послуг", "DE/RU", "Ціни за майстрами"), "Для студії преміум-класу: прайс за стилістами, правила скасування на видноті."),
            rose=(("Нігті, вії, брови", "DE/RU", "Анімація пелюсток"), "Для ніжного, елегантного образу: послуги плитками, докладний прайс."),
            makova=(("Багато послуг", "DE/UA", "Власний колірний стиль"), "Для студії, де все в одному місці: нігті, масаж, брови, макіяж, майстер-класи."),
            feinschliff=(("Нігті", "DE", "Просто й швидко"), "Для майстрині, якій потрібен зрозумілий сайт: послуги, ціни, години роботи, запис."))),
    "de": dict(
        btn="So eine – mit meinen Fotos →", chosen="Gewählter Stil:", change="ändern", remove="Stil entfernen",
        open="Live-Webseite öffnen ↗", note="Fotos, Bewertungen und Angaben in den Beispielen sind nur Muster. Ihr Demo baue ich aus Ihren Fotos.",
        f_aria="Nach Bereich filtern",
        filters=[("all", "Alle"), ("naegel", "Nägel"), ("haare", "Haare"), ("wimpern", "Wimpern & Brauen"), ("multi", "Studio mit vielen Leistungen")],
        own_title="Hier könnte Ihr Studio stehen",
        own_text="Kostenloses Demo in 2–3 Tagen – mit Fotos aus Ihrem Instagram. Gefällt es Ihnen, bleibt es. Wenn nicht, schulden Sie nichts.",
        own_btn="Demo anfragen →", own_wa="Per WhatsApp schreiben", own_frame="Ihr Studio · Ihre Fotos",
        own_wa_text="Hallo Olha! Ich möchte ein kostenloses Webseiten-Demo. Mein Instagram: ", own_name="Eigenes Design",
        ba_text="Sie schicken den Link zu Ihrem Instagram – ich mache daraus eine Webseite.",
        ba_who="Echtes Beispiel: JANA NAILS & Beauty, Düsseldorf-Benrath",
        ba_l=("Instagram", "Webseite"), ba_aria="Instagram und Webseite vergleichen",
        slides=dict(
            midna=(("Nägel", "DE/UA", "Maniküre-Kurse"), "Für ein Studio, das auch ausbildet: Preise in zwei Stufen, Kursprogramm."),
            lila=(("Haare", "DE/UA/RU", "Vorher/Nachher"), "Für Friseurinnen: Preise nach Haarlänge, Vorher/Nachher-Galerie, Termin per WhatsApp."),
            salbei=(("Nägel", "DE/UA", "Platzmiete"), "Für Studios, die Arbeitsplätze vermieten: Kundinnen buchen, Meisterinnen mieten."),
            elle=(("Mehrere Leistungen", "DE/RU", "Preise nach Stylistin"), "Für ein Premium-Studio: Preisliste nach Stylistinnen, Absageregeln gut sichtbar."),
            rose=(("Nägel, Wimpern, Brauen", "DE/RU", "Rosenblätter-Animation"), "Für einen zarten, eleganten Auftritt: Leistungen als Kacheln, ausführliche Preisliste."),
            makova=(("Viele Leistungen", "DE/UA", "Eigenes Farbkonzept"), "Für ein Studio mit allem an einem Ort: Nägel, Massage, Brauen, Make-up, Workshops."),
            feinschliff=(("Nägel", "DE", "Schlicht und schnell"), "Für Meisterinnen, die eine klare Webseite brauchen: Leistungen, Preise, Öffnungszeiten, Termin."))),
}


def esc(s):
    return html.escape(s, quote=True)


def _devices(slug, alt, ev):
    return ('        <div class="dev-wrap">\n'
            '          <a class="case-img dev" href="/demo/%s/" target="_blank" rel="noopener" %s>'
            '<span class="dev-lap"><span class="dev-scr"><img src="/images/shots/%s-d.webp" width="640" height="2000" alt="%s" loading="lazy" decoding="async"></span></span>'
            '<span class="dev-base"></span>'
            '<span class="dev-ph"><span class="dev-scr"><img src="/images/shots/%s-m.webp" width="200" height="2666" alt="" loading="lazy" decoding="async"></span></span></a>\n'
            % (slug, ev, slug, esc(alt), slug))


def _slide(lang, slug, alt, i, n, of):
    x = TX[lang]
    chips, who = x["slides"][slug]
    name = NAMES[slug]
    ev = 'data-umami-event="demo-open" data-umami-event-stil="%s"' % slug
    o = ['      <div class="case has-img demo-slide" data-nische="%s" role="group" aria-roledescription="slide" aria-label="%d %s %d">\n' % (NISCHE[slug], i, of, n),
         _devices(slug, alt, ev),
         '          <a class="dev-chip" href="/demo/%s/" target="_blank" rel="noopener" %s>%s</a>\n        </div>\n' % (slug, ev, esc(x["open"])),
         '        <div>\n          <h3><a href="/demo/%s/" target="_blank" rel="noopener" %s>%s</a></h3>\n' % (slug, ev, esc(name)),
         '          <div class="g-chips">%s</div>\n' % "".join("<span>%s</span>" % esc(c) for c in chips),
         '          <p class="g-who">%s</p>\n' % esc(who),
         '          <a class="btn-demo g-will" href="#contact" data-stil-pick="%s" data-stil-name="%s" data-umami-event="demo-will" data-umami-event-stil="%s">%s</a>\n'
         % (slug, esc(name), slug, esc(x["btn"])),
         '        </div>\n      </div>\n']
    return "".join(o)


def _own_slide(lang, wa_num, i, n, of):
    x = TX[lang]
    wa = "https://wa.me/%s?text=%s" % (wa_num, quote(x["own_wa_text"]))
    fr = '<span class="g-frame">%s</span>' % esc(x["own_frame"])
    return ('      <div class="case has-img demo-slide g-own" data-nische="all" role="group" aria-roledescription="slide" aria-label="%d %s %d">\n' % (i, of, n)
            + '        <div class="dev-wrap"><div class="case-img dev dev-empty" aria-hidden="true"><span class="dev-lap"><span class="dev-scr">%s</span></span>'
              '<span class="dev-base"></span><span class="dev-ph"><span class="dev-scr">%s</span></span></div></div>\n' % (fr, fr)
            + '        <div>\n          <h3>%s</h3>\n          <p class="g-who">%s</p>\n' % (esc(x["own_title"]), esc(x["own_text"]))
            + '          <div class="g-acts"><a class="btn-demo g-will" href="#contact" data-stil-pick="eigene" data-stil-name="%s" data-umami-event="demo-will" data-umami-event-stil="eigene">%s</a>'
              '<a class="g-wa" href="%s" target="_blank" rel="noopener" data-umami-event="demo-whatsapp" data-umami-event-wo="galerie">%s</a></div>\n'
              % (esc(x["own_name"]), esc(x["own_btn"]), esc(wa), esc(x["own_wa"]))
            + '        </div>\n      </div>\n')


def _insta(lang, root):
    x = TX[lang]
    if not all(os.path.exists(os.path.join(root, p.lstrip("/"))) for p in (INSTA_BEFORE, INSTA_AFTER)):
        return ""
    return ('    <div class="iba-wrap">\n      <p class="iba-cap">%s</p>\n'
            '      <div class="iba" style="--p:50%%">'
            '<img class="iba-a" src="%s" width="600" height="1171" alt="" loading="lazy" decoding="async">'
            '<div class="iba-b"><img src="%s" width="600" height="1171" alt="" loading="lazy" decoding="async"></div>'
            '<span class="iba-l">%s</span><span class="iba-l r">%s</span>'
            '<input type="range" min="0" max="100" value="50" aria-label="%s"><div class="iba-knob" aria-hidden="true"></div></div>\n'
            '      <p class="iba-who">%s</p>\n    </div>\n'
            % (esc(x["ba_text"]), INSTA_AFTER, INSTA_BEFORE, esc(x["ba_l"][0]), esc(x["ba_l"][1]), esc(x["ba_aria"]), esc(x["ba_who"])))


def section_html(lang, t, wa_num, root):
    x = TX[lang]
    alts = {d["link"].strip("/").split("/")[-1]: d.get("img_alt", "") for d in t.get("demos", [])}
    slugs = [s for s in ORDER if s in NAMES]
    n = len(slugs) + 1
    of = t["dm_of"]
    o = ['<section class="beispiele" id="beispiele">\n  <div class="wrap">\n    <div class="sec-label">%s</div>\n' % esc(t.get("dm_label", "")),
         '    <div class="demo-car car-first" data-of="%s" role="region" aria-roledescription="carousel" aria-label="%s">\n' % (esc(of), esc(t["dm_title"])),
         '    <div class="demo-head"><div><h2 class="sec-title">%s</h2><p>%s</p></div>' % (esc(t["dm_title"]), esc(t["dm_sub"])),
         '<div class="demo-nav"><button type="button" class="demo-btn" data-dir="-1" aria-label="%s" disabled>&#8592;</button>'
         '<span class="demo-count" aria-live="polite"><b>1</b> / <i>%d</i></span>'
         '<button type="button" class="demo-btn" data-dir="1" aria-label="%s" data-umami-event="demo-karussell">&#8594;</button></div></div>\n'
         % (esc(t["dm_prev"]), n, esc(t["dm_next"])),
         '    <div class="g-filter" role="group" aria-label="%s">%s</div>\n' % (esc(x["f_aria"]), "".join(
             '<button type="button" data-nische="%s" aria-pressed="%s" data-umami-event="demo-filter" data-umami-event-nische="%s">%s</button>'
             % (k, "true" if k == "all" else "false", k, esc(lbl)) for k, lbl in x["filters"])),
         '    <div class="car-view">\n    <div class="demo-track" tabindex="0">\n']
    for i, s in enumerate(slugs, 1):
        o.append(_slide(lang, s, alts.get(s) or NAMES[s], i, n, of))
    o.append(_own_slide(lang, wa_num, n, n, of))
    o.append('    </div>\n'
             '    <button type="button" class="car-side car-prev" data-dir="-1" tabindex="-1" aria-hidden="true" hidden>&#8592;</button>'
             '<button type="button" class="car-side car-next" data-dir="1" tabindex="-1" aria-hidden="true" data-umami-event="demo-karussell" title="%s">&#8594;</button>\n'
             '    </div>\n    <div class="demo-dots" aria-hidden="true"></div>\n    </div>\n' % esc(t.get("swipe", "")))
    o.append('    <p class="g-note">%s</p>\n' % esc(x["note"]))
    o.append(_insta(lang, root))
    o.append('  </div>\n</section>\n\n')
    return "".join(o)


def form_stil(lang):
    x = TX[lang]
    return ('      <input type="hidden" name="stil" value="">\n'
            '      <div class="form-termin form-stil" id="kform-stil" hidden><span><b>%s</b> <span class="fs-val"></span> · <a href="#beispiele">%s</a></span>'
            '<button type="button" aria-label="%s">&times;</button></div>\n' % (esc(x["chosen"]), esc(x["change"]), esc(x["remove"])))


CSS = r"""
/* ГАЛЕРЕЯ ПРИМЕРОВ (20.12.2026): фильтр, чипы, «хочу такой», последний слайд, «до → после» */
.g-filter{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
.g-filter button{border:1.5px solid var(--line);background:#fff;color:var(--ink);border-radius:999px;padding:8px 15px;min-height:40px;font:inherit;font-size:13.5px;font-weight:500;cursor:pointer;transition:all .2s;white-space:nowrap}
.g-filter button:hover{border-color:var(--ink)}
.g-filter button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:#fff}
@media(max-width:700px){.g-filter{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-right:-20px;padding-right:20px}.g-filter::-webkit-scrollbar{display:none}}
.demo-slide[hidden]{display:none!important}
.demo-count i{font-style:normal}
.dev-wrap{position:relative}
.dev-chip{position:absolute;top:16px;right:44px;z-index:2;background:rgba(255,255,255,.95);color:var(--ink);font-size:12.5px;font-weight:600;padding:7px 13px;border-radius:999px;box-shadow:0 6px 18px rgba(30,42,74,.2);transition:all .2s}
.dev-chip:hover{background:var(--ink);color:#fff}
.demo-slide h3{font-family:'DM Serif Display',serif;font-weight:400;font-size:1.7rem;line-height:1.15;margin-bottom:12px}
.demo-slide h3 a{border:0}
.g-chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}
.g-chips span{font-size:12px;font-weight:600;padding:5px 11px;border-radius:999px;background:var(--amber-pale);color:#7A4C17;line-height:1.3}
.g-chips span:first-child{background:var(--ink);color:#fff}
.g-who{font-size:14.5px;color:var(--ink-soft);line-height:1.6;margin:0 0 18px}
.g-acts{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.g-wa{display:inline-flex;align-items:center;min-height:48px;padding:12px 20px;border-radius:var(--r);background:#25D366;color:#fff;font-weight:700;font-size:15px;transition:filter .2s}
.g-wa:hover{filter:brightness(1.06)}
.dev-empty .dev-scr{position:relative;background:#FBF6EF}
.dev-empty .dev-lap .dev-scr{aspect-ratio:16/10}
.g-frame{position:absolute;inset:8px;display:flex;align-items:center;justify-content:center;text-align:center;border:2px dashed rgba(212,139,58,.75);border-radius:4px;color:#9A6424;font-family:'DM Serif Display',serif;font-size:clamp(15px,2vw,22px);line-height:1.2;padding:8px}
.dev-lap .g-frame{padding-right:26%}
.dev-ph .g-frame{inset:5px;font-size:9px;border-radius:9px;border-width:1.5px}
.g-own{background:linear-gradient(150deg,#fff,var(--amber-pale))}
.g-note{font-size:12.5px;color:var(--ink-soft);margin-top:14px;text-align:center}
.dev.hold .dev-scr img{animation-play-state:paused!important}
@media(prefers-reduced-motion:no-preference){.dev.run .dev-scr img{animation-duration:14s}.dev.run .dev-ph .dev-scr img{animation-duration:14s;animation-delay:1s}}
@media(max-width:600px){.g-will{width:100%;justify-content:center;font-size:14.5px;padding:12px 16px}.g-acts .g-wa{width:100%;justify-content:center}}
@media(max-width:900px){.demo-slide h3{font-size:1.45rem}.dev-chip{top:12px;right:38px;font-size:12px;padding:6px 11px}.g-who{margin-bottom:14px}}
.form-stil a{color:#fff;text-decoration:underline;text-underline-offset:3px}
/* «до → после»: Instagram → сайт */
.iba-wrap{margin:56px auto 0;text-align:center}
.iba-cap{font-family:'DM Serif Display',serif;font-size:1.5rem;line-height:1.25;margin:0 auto 20px;max-width:28ch}
.iba{position:relative;width:min(300px,78vw);margin:0 auto;aspect-ratio:600/1171;border-radius:30px;overflow:hidden;border:7px solid #111522;box-shadow:0 22px 50px rgba(30,42,74,.25);background:#fff;touch-action:pan-y}
.iba img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 0}
.iba-b{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--p)) 0 0)}
.iba-l{position:absolute;top:12px;left:10px;z-index:2;background:rgba(17,21,34,.78);color:#fff;font-size:11px;font-weight:600;padding:4px 9px;border-radius:999px}
.iba-l.r{left:auto;right:10px;background:var(--amber)}
.iba input{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:ew-resize;z-index:3}
.iba-knob{position:absolute;top:0;bottom:0;left:var(--p);width:3px;margin-left:-1.5px;background:#fff;box-shadow:0 0 8px rgba(0,0,0,.35);pointer-events:none;z-index:2}
.iba-knob::after{content:"\2194";position:absolute;top:50%;left:50%;translate:-50% -50%;width:40px;height:40px;border-radius:50%;background:#fff;color:var(--ink);font-size:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px rgba(0,0,0,.3)}
.iba-who{font-size:12.5px;color:var(--ink-soft);margin-top:14px}
"""

JS = r"""<script>
(function(){
/* Karussell mit Filter: Zähler und Punkte zählen nur sichtbare Folien */
document.querySelectorAll('.demo-car').forEach(function(car){
var tr=car.querySelector('.demo-track');if(!tr)return;
var bt=car.querySelectorAll('[data-dir]'),dw=car.querySelector('.demo-dots'),cnt=car.querySelector('.demo-count b'),tot=car.querySelector('.demo-count i'),
nx=car.querySelector('.car-next'),of=car.getAttribute('data-of')||'/',fl=car.querySelector('.g-filter'),sl=[],dots=[];
function cur(){var x=tr.scrollLeft,b=0,d=1e9;sl.forEach(function(s,i){var v=Math.abs(s.offsetLeft-tr.offsetLeft-x);if(v<d){d=v;b=i;}});
if(sl.length&&tr.scrollLeft+tr.clientWidth>=tr.scrollWidth-4)b=sl.length-1;return b;}
function upd(){if(!sl.length)return;var i=cur(),last=sl.length-1;bt.forEach(function(b){var f=+b.dataset.dir<0?i===0:i===last;
if(b.classList.contains('car-side'))b.hidden=f;else b.disabled=f;});if(cnt)cnt.textContent=i+1;
if(i>0&&nx)nx.classList.add('used');Array.prototype.forEach.call(dots,function(d,k){d.classList.toggle('on',k===i);});}
function rebuild(){sl=Array.prototype.filter.call(tr.querySelectorAll('.demo-slide'),function(s){return !s.hidden;});
if(dw){dw.innerHTML='';sl.forEach(function(){dw.appendChild(document.createElement('i'));});dots=dw.querySelectorAll('i');}
if(tot)tot.textContent=sl.length;sl.forEach(function(s,k){s.setAttribute('aria-label',(k+1)+' '+of+' '+sl.length);});upd();}
function go(i){if(!sl.length)return;i=Math.max(0,Math.min(sl.length-1,i));tr.scrollTo({left:sl[i].offsetLeft-tr.offsetLeft});}
bt.forEach(function(b){b.addEventListener('click',function(){go(cur()+(+b.dataset.dir));});});
tr.addEventListener('keydown',function(e){if(e.target!==tr)return;if(e.key==='ArrowRight'){e.preventDefault();go(cur()+1);}if(e.key==='ArrowLeft'){e.preventDefault();go(cur()-1);}});
var t;tr.addEventListener('scroll',function(){clearTimeout(t);t=setTimeout(upd,60);},{passive:true});
if(fl)fl.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var n=b.dataset.nische;
fl.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});
tr.querySelectorAll('.demo-slide').forEach(function(s){var ns=' '+(s.dataset.nische||'')+' ';s.hidden=!(n==='all'||ns===' all '||ns.indexOf(' '+n+' ')>-1);});
var sv=tr.style.scrollBehavior;tr.style.scrollBehavior='auto';tr.scrollLeft=0;tr.style.scrollBehavior=sv;rebuild();});
window.addEventListener('resize',upd);rebuild();});
/* «So eine»: Stil ins Formular */
var f=document.getElementById('kform'),chip=document.getElementById('kform-stil');
function setStil(slug,name){if(!f||!f.elements['stil'])return;f.elements['stil'].value=slug||'';
if(chip){chip.querySelector('.fs-val').textContent=name||'';chip.hidden=!slug;}}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-stil-pick]');if(a)setStil(a.getAttribute('data-stil-pick'),a.getAttribute('data-stil-name'));});
if(chip)chip.querySelector('button').addEventListener('click',function(){setStil('','');});
try{var q=new URLSearchParams(location.search),s=(q.get('utm_content')||'').replace(/[^a-z-]/g,'');
if(q.get('utm_source')==='demo'&&s){var el=document.querySelector('[data-stil-pick="'+s+'"]');if(el)setStil(s,el.getAttribute('data-stil-name'));}}catch(_){}
/* Live-Bildschirm: Pause beim Antippen */
document.querySelectorAll('.case-img.dev').forEach(function(d){var h;d.addEventListener('touchstart',function(){d.classList.add('hold');clearTimeout(h);h=setTimeout(function(){d.classList.remove('hold');},4000);},{passive:true});});
/* Instagram → Webseite */
document.querySelectorAll('.iba').forEach(function(b){var i=b.querySelector('input'),sent=false;if(!i)return;
i.addEventListener('input',function(){b.style.setProperty('--p',i.value+'%');if(!sent){sent=true;try{window.umami&&umami.track('insta-vorher-nachher')}catch(_){}}});});
})();
</script>
"""
