# -*- coding: utf-8 -*-
"""Лид-магнит «Работа после работы»: чек-лист + калькулятор (только RU; UK — позже отдельной страницей).
Задание: E:\\PROJECTS\\Uslugi\\kanaele\\threads-olgapol1205\\kontent\\pinterest-rabota-posle-raboty\\BRIEF-stranica-rabota-posle-raboty.md
На страницу ведут 7 пинов r01–r07 (с 08.01.2027). Адрес: /ru/blog/rabota-posle-raboty.html
Якоря: #zapis #socseti #doverie #raschet #sajt. PDF: /ru/blog/rabota-posle-raboty.pdf (скачивается без e-mail).
Калькулятор — чистый JS, ничего не отправляет и не сохраняет (Datenschutz не меняется).
События Umami: calc-used, pdf-download, whatsapp-click, instagram-click.
В RSS (авто-пины) НЕ попадает (no_feed): пины этой серии публикуются вручную по плану с 08.01.
"""
import html
from urllib.parse import quote

WA_NUM = "380666578075"
INSTAGRAM = "https://www.instagram.com/olha.polishchuk.web/"
WA_TEXT = 'Здравствуйте! Я из чек-листа "Работа после работы", хочу бесплатный демо-сайт.'
PDF = "/ru/blog/rabota-posle-raboty.pdf"

SECTIONS = [
    ("zapis", "Клиенты и запись", [
        "Отвечаю на «а есть окошко?» в переписке",
        "Записываю клиенток вручную в тетрадь или заметки",
        "Напоминаю о записи накануне",
        "Отвечаю на «сколько стоит?» и «сколько длится?»",
        "Объясняю, как меня найти и где припарковаться",
        "Переношу и отменяю записи в переписке",
    ]),
    ("socseti", "Соцсети и реклама", [
        "Фотографирую работы и обрабатываю фото",
        "Придумываю, что написать в пост",
        "Пишу тексты для постов и Stories",
        "Думаю, где взять новых клиенток",
        "Настраиваю или оплачиваю рекламу и не понимаю, работает ли она",
        "Придумываю акции, чтобы заполнить пустые окна",
    ]),
    ("doverie", "Видимость и доверие", [
        "Прошу отзывы (или забываю попросить)",
        "Обновляю цены в нескольких местах",
        "Ищу, что должно быть в Impressum (обязательная страница с данными владельца), и переживаю, правильно ли",
        "Объясняю новым клиенткам, почему мне можно доверять",
    ]),
]

SITE_DOES = [
    ("Онлайн-запись и напоминания", "клиентка сама выбирает время, напоминание приходит без вас"),
    ("Цены", "в одном месте, меняются за минуту"),
    ("Ответы на частые вопросы", "сколько длится, как подготовиться, можно ли с ребёнком"),
    ("Адрес и карта", "как вас найти и где припарковаться"),
    ("Отзывы", "собраны на виду, а не в Stories"),
    ("Impressum", "обязательная страница с данными владельца — на месте"),
    ("Профиль в Google", "вас находят те, кто ищет «маникюр рядом»"),
]


def _e(s):
    return html.escape(s, quote=True)


def _checklist():
    o = []
    n = 0
    for sid, title, items in SECTIONS:
        o.append('<section class="rr-sec" id="%s"><h2>%s</h2><ul class="rr-list">' % (sid, _e(title)))
        for it in items:
            n += 1
            o.append('<li><label class="rr-item"><input type="checkbox" class="rr-cb" id="rr%d"><span>%s</span></label>'
                     '<label class="rr-min"><input type="number" inputmode="numeric" min="0" max="3000" step="5" class="rr-m" aria-label="%s — минут в неделю" placeholder="0"><span>мин/нед</span></label></li>'
                     % (n, _e(it), _e(it)))
        o.append('</ul></section>')
    return "".join(o)


def _calc():
    return ('<section class="rr-calc" id="raschet"><h2>Посчитайте, сколько это стоит</h2>'
            '<p>Минуты из списка выше складываются сами. Можно и просто вписать общее время.</p>'
            '<div class="rr-fields">'
            '<label>Минут в неделю<input type="number" inputmode="numeric" min="0" max="10000" step="5" id="rr-total" placeholder="например, 270"></label>'
            '<label>Ваша цена за час, €<input type="number" inputmode="decimal" min="0" max="500" step="1" id="rr-rate" placeholder="например, 40"></label>'
            '</div>'
            '<button type="button" class="rr-btn" id="rr-go">Посчитать</button>'
            '<div class="rr-res" id="rr-res" aria-live="polite" hidden><p class="rr-h" id="rr-h"></p>'
            '<p class="rr-big">Столько стоит ваша работа после работы: <b id="rr-eur">0</b> в месяц</p></div>'
            '<p class="rr-ex">45 минут в день × 6 дней = 18 часов в месяц; при 40 € в час это 720 €. Это пример.</p>'
            '<p class="rr-note">Калькулятор считает прямо в браузере: ничего не отправляется и не сохраняется.</p>'
            '</section>')


def _site():
    li = "".join('<li><b>%s</b> — %s</li>' % (_e(a), _e(b)) for a, b in SITE_DOES)
    return ('<section class="rr-site" id="sajt"><h2>7 дел, которые сайт делает без вас</h2><ol class="rr-seven">%s</ol></section>' % li)


def _cta():
    wa = "https://wa.me/%s?text=%s" % (WA_NUM, quote(WA_TEXT))
    return ('<section class="rr-cta" id="demo"><h2>Бесплатный демо-сайт для вашего дела</h2>'
            '<p>Пришлите ссылку на ваш Instagram — за 2–3 рабочих дня соберу демо-сайт с вашими фото и услугами. Понравится — договоримся о цене письменно. Нет — демо удаляю, вы ничего не должны.</p>'
            '<div class="rr-btns"><a class="rr-wa" href="%s" target="_blank" rel="noopener" data-umami-event="whatsapp-click">Написать в WhatsApp</a>'
            '<a class="rr-ig" href="%s" target="_blank" rel="noopener" data-umami-event="instagram-click">Instagram @olha.polishchuk.web</a></div></section>'
            % (_e(wa), INSTAGRAM))


def _pdf():
    return ('<div class="rr-pdf"><div><b>Чек-лист для печати (PDF)</b><span>Распечатайте и отмечайте ручкой. Без e-mail и регистрации.</span></div>'
            '<a href="%s" download data-umami-event="pdf-download">Скачать PDF</a></div>' % PDF)


BODY = "\n\n".join([
    "Отметьте всё, что делаете сами после работы, и впишите, сколько минут в неделю на это уходит.",
    _pdf(),
    _checklist(),
    _calc(),
    _site(),
    _cta(),
])

CSS = """
article.post section[id]{scroll-margin-top:84px}
.rr-sec{margin:34px 0 0}
.rr-list{list-style:none;margin:14px 0 0 !important;padding:0;display:flex;flex-direction:column;gap:8px}
.rr-list li{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px 10px 14px;margin:0 !important}
.rr-list li::before{display:none !important}
.rr-item{display:flex;align-items:flex-start;gap:12px;cursor:pointer;flex:1;line-height:1.45;font-size:15.5px}
.rr-item input{width:22px;height:22px;flex-shrink:0;margin-top:1px;accent-color:#D48B3A;cursor:pointer}
.rr-item input:checked+span{color:var(--ink);font-weight:500}
.rr-min{display:flex;align-items:center;gap:6px;flex-shrink:0;font-size:12.5px;color:var(--ink-soft)}
.rr-min input{width:70px;min-height:40px;border:1px solid var(--line);border-radius:8px;padding:6px 8px;font:inherit;font-size:15px;text-align:right;color:var(--ink)}
.rr-calc{margin:40px 0 0;background:var(--ink);color:#fff;border-radius:18px;padding:28px 26px;background-image:radial-gradient(circle at 100% 0%,rgba(212,139,58,.25),transparent 55%)}
.rr-calc h2{color:#fff;margin-top:0 !important}
.rr-calc p{color:rgba(255,255,255,.8)}
.rr-fields{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
.rr-fields label{display:flex;flex-direction:column;gap:6px;font-size:13px;color:rgba(255,255,255,.75);letter-spacing:.03em}
.rr-fields input{min-height:48px;border-radius:10px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.08);color:#fff;font:inherit;font-size:18px;padding:8px 12px}
.rr-fields input:focus{outline:2px solid #E8A84F;outline-offset:1px}
.rr-btn{min-height:50px;padding:0 30px;border:0;border-radius:10px;background:#D48B3A;color:#fff;font:inherit;font-weight:700;font-size:16px;cursor:pointer}
.rr-btn:hover{background:#E8A84F}
.rr-res{margin-top:18px;background:rgba(255,255,255,.08);border-radius:12px;padding:16px 18px}
.rr-res p{margin:0 !important}
.rr-big{font-size:1.15rem;color:#fff !important;margin-top:6px !important}
.rr-big b{font-family:'DM Serif Display','Playfair Display',serif;font-size:2rem;color:#E8A84F;font-weight:400;white-space:nowrap}
.rr-ex{font-size:14px;margin-top:16px !important}
.rr-note{font-size:12.5px;opacity:.7}
.rr-site{margin:40px 0 0}
.rr-seven{margin:14px 0 0 22px !important}
.rr-seven li{margin-bottom:8px}
.rr-cta{margin:40px 0 0;background:var(--amber-pale);border-radius:18px;padding:28px 26px}
.rr-cta h2{margin-top:0 !important}
.rr-btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:16px}
.rr-btns a{min-height:50px;display:inline-flex;align-items:center;justify-content:center;padding:0 22px;border-radius:10px;font-weight:700;text-decoration:none !important}
.rr-wa{background:#25D366;color:#fff !important}
.rr-ig{border:1.5px solid var(--ink);color:var(--ink) !important;background:#fff}
.rr-pdf{display:flex;align-items:center;justify-content:space-between;gap:16px;border:1.5px dashed rgba(30,42,74,.25);border-radius:12px;padding:14px 18px;margin:18px 0 0}
.rr-pdf b{display:block}.rr-pdf span{font-size:13.5px;color:var(--ink-soft)}
.rr-pdf a{flex-shrink:0;min-height:44px;display:inline-flex;align-items:center;padding:0 18px;border-radius:10px;background:var(--ink);color:#fff !important;font-weight:700;text-decoration:none !important}
@media(max-width:560px){
 .rr-list li{flex-direction:column;align-items:stretch;gap:8px}
 .rr-min{justify-content:flex-end}
 .rr-fields{grid-template-columns:1fr}
 .rr-calc,.rr-cta{padding:22px 18px}
 .rr-pdf{flex-direction:column;align-items:flex-start}
 .rr-btns a{width:100%}
}
"""

JS = r"""<script>
(function(){
var rows=[].slice.call(document.querySelectorAll('.rr-list li')),tot=document.getElementById('rr-total'),rate=document.getElementById('rr-rate'),
go=document.getElementById('rr-go'),res=document.getElementById('rr-res'),eur=document.getElementById('rr-eur'),hh=document.getElementById('rr-h'),manual=false;
if(!tot)return;
function num(v){v=parseFloat(String(v).replace(',','.'));return isFinite(v)&&v>0?v:0}
function sum(){var s=0;rows.forEach(function(r){var cb=r.querySelector('.rr-cb'),m=r.querySelector('.rr-m');if(cb.checked)s+=num(m.value)});return s}
function upd(){if(!manual){var s=sum();tot.value=s?s:''}}
rows.forEach(function(r){var cb=r.querySelector('.rr-cb'),m=r.querySelector('.rr-m');
 m.addEventListener('input',function(){if(num(m.value)>0)cb.checked=true;upd()});cb.addEventListener('change',upd)});
tot.addEventListener('input',function(){manual=tot.value!==''});
function fmt(x,d){return x.toLocaleString('ru-RU',{maximumFractionDigits:d})}
go.addEventListener('click',function(){var m=num(tot.value),r=num(rate.value);
 var h=m/60*4,e=h*r;
 hh.textContent=fmt(m,0)+' мин в неделю = '+fmt(h,1)+' ч в месяц'+(r?' × '+fmt(r,2)+' € в час':'');
 eur.textContent=fmt(Math.round(e),0)+'\u00a0€';res.hidden=false;
 if(!r){rate.focus()}
 try{window.umami&&umami.track('calc-used')}catch(_){}});
})();
</script>
"""

RABOTA_POST = {
    "date": "2026-12-17",
    "image": {"ru": "images/blog/rabota-posle-raboty-og.png"},
    "no_feed": True,
    "no_cta": True,
    "css": CSS,
    "js": JS,
    "ru": dict(
        slug="rabota-posle-raboty.html",
        mins=4,   # тело — в основном HTML чек-листа; время чтения задаём вручную
        title="Работа после работы: чек-лист и калькулятор для мастера",
        seo_title="Работа после работы: чек-лист и калькулятор для мастера",
        desc="16 дел, которые мастер делает сам после смены. Отметьте свои и посчитайте, сколько это в евро в месяц. Бесплатный чек-лист и PDF.",
        excerpt="16 дел, которые мастер делает сам после смены: запись, соцсети, отзывы, Impressum. Отметьте свои и посчитайте, сколько это стоит в евро в месяц.",
        lead="Для тех, у кого заказов много, а вечеров нет. Вы мастер. Или ещё секретарь, фотограф и рекламщик?",
        body=BODY,
    ),
}
