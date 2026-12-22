"""Эффекты сайта 21.12.2026 (задание Uslugi/zadanie-MySite-2026-12-21-effekty-menu.md, утверждено Олей):
  1) заставка: имя пишется от руки + счётчик 0–100 (только главные, один раз за визит, пропуск нажатием);
  2) большое меню на весь экран по кнопке-бургеру (все страницы с header_html);
  3) «живые» кнопки: заливка при наведении/нажатии + стрелка в кружке (.btn-demo, .pkg-btn);
  4) карточки «Три шага» с крупными номерами 01/02/03, плавно появляются.
Черновик: Claude outputs/menu-effekty/menu-effekty-RU.html. Основа — библиотека Uslugi/vorlagen/effekty-demo (№ 4, 20, 3, 1),
перенесена сюда, чтобы сайт не зависел от библиотеки. Шрифт меню — уже подключённый DM Serif Display (кириллица — Playfair).
"""
import html
import re
from urllib.parse import quote

INSTAGRAM = "https://www.instagram.com/olha.polishchuk.web/"


def esc(s):
    return html.escape(s, quote=True)


# ------------------------------------------------------------------ 1. Заставка
PRE_SUB = {"de": "Webseiten · Google-Profil · Düsseldorf",
           "ru": "Сайты · Google-профиль · Düsseldorf",
           "uk": "Сайти · Google-профіль · Düsseldorf"}
PRE_MS = 1300

PRE_CSS = r"""
@font-face{font-family:'Marck';font-display:block;src:url(/fonts/marck-script-latin-400-normal.woff2) format('woff2');unicode-range:U+0000-00FF}
.pre{position:fixed;inset:0;z-index:1000;background:#1E2A4A;color:#fff;display:none;place-items:center;cursor:pointer;transition:transform 1s cubic-bezier(.76,0,.24,1)}
.pre.on{display:grid}.pre.go{transform:translateY(-100%)}
.pre-name{font-family:'Marck',cursive;font-size:clamp(46px,11vw,130px);line-height:1.1;white-space:nowrap;text-align:center;clip-path:inset(0 100% 0 0);animation:pre-w 1.2s .1s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes pre-w{to{clip-path:inset(0 0 0 0)}}
.pre-sub{font-size:11px;letter-spacing:.35em;text-transform:uppercase;color:#F3C98F;opacity:.85;margin-top:10px;text-align:center;padding:0 16px}
.pre-n{position:absolute;right:clamp(20px,5vw,72px);bottom:26px;font-family:'DM Serif Display',Georgia,serif;font-style:italic;font-size:clamp(40px,7vw,90px);line-height:1}
.pre-bar{position:absolute;left:0;bottom:0;height:3px;background:#E8A84F;width:0}
@media print{.pre{display:none!important}}
"""


def pre_html(lang):
    """Сразу после <body>. Без JS не показывается; показывается один раз за визит и не показывается при «уменьшить движение»."""
    return ('<div class="pre" id="pre" aria-hidden="true"><div><div class="pre-name">Olha Polishchuk</div><div class="pre-sub">%s</div></div>'
            '<div class="pre-n">0</div><div class="pre-bar"></div></div>\n'
            '<script>(function(){var p=document.getElementById("pre"),s=false;try{s=!!sessionStorage.getItem("op-pre");sessionStorage.setItem("op-pre","1")}catch(e){}'
            'var rm=false;try{rm=matchMedia("(prefers-reduced-motion: reduce)").matches}catch(e){}'
            'if(s||rm||/[?&]nopre/.test(location.search)){p.remove();return}p.classList.add("on");'
            'var n=p.querySelector(".pre-n"),b=p.querySelector(".pre-bar"),t0=performance.now(),D=%d,done=false;'
            'function end(){if(done)return;done=true;p.classList.add("go");document.dispatchEvent(new Event("pre-done"));setTimeout(function(){p.remove()},1100)}'
            'p.addEventListener("click",end);'
            '(function f(t){if(done)return;var v=Math.min(100,Math.round((t-t0)/D*100));n.textContent=v;b.style.width=v+"%%";if(v<100)requestAnimationFrame(f);else end()})(t0)})();</script>\n'
            % (esc(PRE_SUB[lang]), PRE_MS))


# ------------------------------------------------------------------ 2. Большое меню
MENU_HINT = {"de": ["so funktioniert's", "Preise ab 19 €", "Webseiten für Studios", "", ""],
             "ru": ["как это работает", "цены от 19 €", "сайты для студий", "", ""],
             "uk": ["як це працює", "ціни від 19 €", "сайти для студій", "", ""]}
# Телефон в меню: демо по очереди. Файлы images/shots/<демо>-p.webp — 540×4015 (снято с /demo/<демо>/ в мобильном размере, 22.12.2026).
MENU_PICS = [("/images/shots/rose-p.webp", "ROSÉ"), ("/images/shots/midna-p.webp", "MIDNA"), ("/images/shots/elle-p.webp", "Elle's"),
             ("/images/shots/salbei-p.webp", "SALBEI"), ("/images/shots/lila-p.webp", "LILA")]
MENU_TXT = {"de": dict(cta="Kostenlose Demo für Ihre Webseite", close="Menü schließen", demo="Demo"),
            "ru": dict(cta="Бесплатное демо вашего сайта", close="Закрыть меню", demo="Демо"),
            "uk": dict(cta="Безкоштовне демо вашого сайту", close="Закрити меню", demo="Демо")}

MENU_CSS = r"""<style>
.burger{display:inline-flex!important}
.bm{position:fixed;inset:0;z-index:900;background:#1E2A4A;color:#fff;display:flex;flex-direction:column;padding:14px clamp(20px,5vw,72px) 24px;overflow:auto;
 clip-path:circle(0% at calc(100% - 44px) 34px);visibility:hidden;transition:clip-path .9s cubic-bezier(.76,0,.24,1),visibility 0s .9s}
.bm.open{clip-path:circle(150% at calc(100% - 44px) 34px);visibility:visible;transition:clip-path .9s cubic-bezier(.76,0,.24,1),visibility 0s}
.bm-top{display:flex;align-items:center;justify-content:space-between;max-width:1300px;width:100%;margin:0 auto;min-height:50px}
.bm-brand{display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px;color:#fff}
.bm-brand img{width:36px;height:36px}
.bm-x{width:46px;height:46px;border-radius:50%;border:0;background:#fff;color:#1E2A4A;cursor:pointer;display:grid;place-items:center}
.bm-x svg{width:20px;height:20px}.bm-x:focus-visible,.bm a:focus-visible{outline:2px solid #E8A84F;outline-offset:3px}
.bm-grid{flex:1;display:grid;grid-template-columns:1.4fr 1fr;gap:40px;align-items:center;max-width:1300px;width:100%;margin:24px auto 0}
.bm-list{list-style:none;counter-reset:m;margin:0;padding:0}
.bm-list li{counter-increment:m;overflow:hidden}
.bm-list a{display:flex;align-items:baseline;gap:18px;font-family:'DM Serif Display',Georgia,serif;font-size:clamp(38px,min(6.2vw,9vh),92px);line-height:1.15;white-space:nowrap;letter-spacing:-.01em;color:#fff;transform:translateY(110%);transition:transform .9s cubic-bezier(.2,.8,.2,1),color .3s}
.bm-list a::before{content:"0" counter(m);font-family:'DM Sans',sans-serif;font-size:13px;letter-spacing:.2em;opacity:.45;transform:translateY(-1.6em)}
.bm-list a small{font-family:'DM Sans',sans-serif;font-size:14px;opacity:.55;align-self:center;white-space:normal}
.bm-list a:hover{color:#F3C98F;font-style:italic}
.bm.open .bm-list a{transform:none}
.bm-list li:nth-child(2) a{transition-delay:.06s}.bm-list li:nth-child(3) a{transition-delay:.12s}.bm-list li:nth-child(4) a{transition-delay:.18s}.bm-list li:nth-child(5) a{transition-delay:.24s}.bm-list li:nth-child(6) a{transition-delay:.3s}
.bm-pic{justify-self:center;margin:0;display:flex;flex-direction:column;align-items:center;gap:14px;opacity:0;transform:translateY(40px) scale(.95);transition:opacity .8s .3s,transform 1.2s .3s cubic-bezier(.2,.8,.2,1)}
.bm.open .bm-pic{opacity:1;transform:none}
.bm-ph{position:relative;height:clamp(380px,64vh,640px);aspect-ratio:9/18.6;box-sizing:border-box;padding:9px;border-radius:46px;background:#0B1020;box-shadow:0 0 0 2px #46547F,0 30px 70px rgba(0,0,0,.45)}
.bm-ph::before,.bm-ph::after{content:"";position:absolute;background:#46547F;border-radius:3px;width:4px}
.bm-ph::before{left:-5px;top:21%;height:52px}.bm-ph::after{right:-5px;top:26%;height:74px}
.bm-scr{position:relative;width:100%;height:100%;border-radius:37px;overflow:hidden;background:#2D3F6B;container-type:size}
.bm-bar{position:absolute;left:0;right:0;top:0;height:34px;z-index:2;background:#0B1020;color:#fff;font-size:12px;font-weight:600;display:flex;align-items:center;padding:0 22px}
.bm-bar::after{content:"";position:absolute;left:50%;top:8px;width:32%;height:18px;border-radius:12px;background:#000;transform:translateX(-50%);box-shadow:inset 0 0 0 1px #222B47}
.bm-scr img{position:absolute;left:0;top:34px;width:100%;height:auto;transition:opacity .4s}
.bm-scr img.run{animation:bm-sc 9s 1.4s cubic-bezier(.45,0,.55,1) both}
@keyframes bm-sc{to{transform:translateY(calc(-100% + 100cqh - 34px))}}
.bm-pic figcaption{color:rgba(255,255,255,.75);font-size:14px}
.bm-foot{max-width:1300px;width:100%;margin:30px auto 0;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:18px;padding-top:22px;border-top:1px solid rgba(255,255,255,.16);font-size:14px;opacity:0;transition:opacity .6s .5s}
.bm.open .bm-foot{opacity:1}
.bm-row{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px}
.bm-link{display:inline-flex;align-items:center;gap:8px;min-height:44px;color:rgba(255,255,255,.85)}
.bm-link:hover{color:#F3C98F}.bm-link svg{width:20px;height:20px}
.bm-lang{display:flex;padding:3px;border-radius:999px;border:1px solid rgba(255,255,255,.16)}
.bm-lang a{padding:9px 13px;border-radius:999px;font-size:12px;font-weight:700;letter-spacing:.06em;color:rgba(255,255,255,.6)}
.bm-lang a.on{background:#fff;color:#1E2A4A}
.bm .fxb{background:#fff;color:#1E2A4A;box-shadow:none}.bm .fxb::before{background:#D48B3A}.bm .fxb:hover,.bm .fxb:active{color:#fff}
.bm .fxb .ar{background:#1E2A4A;color:#fff}
body.bm-lock{overflow:hidden}
@media(max-width:860px){.bm-grid{grid-template-columns:1fr}.bm-pic{display:none}.bm-list a{font-size:clamp(34px,10.5vw,48px);gap:14px}.bm-list a small{display:none}
 .bm-foot{flex-direction:column;align-items:flex-start}.bm-foot .fxb{width:100%;justify-content:space-between}}
@media(prefers-reduced-motion:reduce){.bm,.bm-list a,.bm-pic,.bm-foot{transition:none!important}.bm-scr img.run{animation:none}}
@media print{.bm{display:none}}
</style>
"""


def menu_html(lang, links, alt, lang_labels, home_href, cta_href, wa_num, wa_text):
    """links: [(href, label, key)] как в шапке; alt: {lang: путь} для языков."""
    t = MENU_TXT[lang]
    hints = MENU_HINT[lang]
    o = [MENU_CSS, '<div class="bm" id="mnav" role="dialog" aria-modal="true" aria-label="Menu" aria-hidden="true" inert>\n'
         '  <div class="bm-top"><a class="bm-brand" href="%s"><img src="/images/logo-white-128.webp" width="36" height="36" alt="" aria-hidden="true">Olha Polishchuk</a>'
         '<button type="button" class="bm-x" aria-label="%s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>\n'
         '  <div class="bm-grid">\n    <ul class="bm-list">\n' % (home_href, esc(t["close"]))]
    for i, (href, label, key) in enumerate(links):
        pic, cap = MENU_PICS[i % len(MENU_PICS)]
        hint = hints[i] if i < len(hints) else ""
        o.append('      <li><a href="%s" data-pic="%s" data-cap="%s">%s%s</a></li>\n'
                 % (href, pic, esc(cap if cap.startswith("Olha") else t["demo"] + " " + cap), esc(label), (' <small>%s</small>' % esc(hint)) if hint else ""))
    p0, c0 = MENU_PICS[0]
    o.append('    </ul>\n    <figure class="bm-pic"><div class="bm-ph" aria-hidden="true"><div class="bm-scr"><div class="bm-bar">9:41</div><img data-src="%s" width="540" height="4015" alt=""></div></div><figcaption>%s</figcaption></figure>\n  </div>\n' % (p0, esc(t["demo"] + " " + c0)))
    o.append('  <div class="bm-foot">\n    <a class="btn-demo" href="%s" data-umami-event="demo-cta-hero" data-umami-event-wo="menu">%s →</a>\n    <div class="bm-row">\n'
             % (cta_href, esc(t["cta"])))
    o.append('      <a class="bm-link" href="https://wa.me/%s?text=%s" target="_blank" rel="noopener" data-umami-event="whatsapp-menu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a9 9 0 0 1-13.4 7.9L3 21l1.2-4.4A9 9 0 1 1 21 12z"/></svg>WhatsApp</a>\n'
             % (wa_num, quote(wa_text)))
    o.append('      <a class="bm-link" href="%s" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>@olha.polishchuk.web</a>\n'
             % INSTAGRAM)
    o.append('      <div class="bm-lang" role="group" aria-label="Language">')
    for l2 in ("de", "ru", "uk"):
        if l2 in alt:
            o.append('<a href="%s" hreflang="%s" lang="%s" translate="no"%s>%s</a>' % (alt[l2], l2, l2, ' class="on" aria-current="true"' if l2 == lang else "", lang_labels[l2]))
    o.append('</div>\n    </div>\n  </div>\n</div>\n\n')
    return buttons("".join(o))


MENU_JS = """<script>
(function(){var h=document.getElementById('hdr'),m=document.getElementById('mnav');if(!h||!m)return;
var b=h.querySelector('.burger'),x=m.querySelector('.bm-x'),img=m.querySelector('.bm-pic img'),cap=m.querySelector('.bm-pic figcaption'),fig=m.querySelector('.bm-pic');
var L=[].slice.call(m.querySelectorAll('.bm-list a[data-pic]')),cur=0,tm=0,rm=false;try{rm=matchMedia('(prefers-reduced-motion: reduce)').matches}catch(e){}
function vis(){return img&&fig&&getComputedStyle(fig).display!=='none'}
function show(i){clearTimeout(tm);if(!vis()||!L.length)return;cur=i%L.length;var a=L[cur];img.style.opacity=0;
 setTimeout(function(){img.classList.remove('run');img.onload=function(){void img.offsetWidth;img.style.opacity=1;img.classList.add('run')};img.src=a.dataset.pic;if(cap)cap.textContent=a.dataset.cap||''},img.getAttribute('src')?300:0);
 if(!rm)tm=setTimeout(function(){show(cur+1)},11500)}
function set(o){m.classList.toggle('open',o);document.body.classList.toggle('bm-lock',o);b.setAttribute('aria-expanded',o?'true':'false');
 m.setAttribute('aria-hidden',o?'false':'true');if(o){m.removeAttribute('inert');show(cur);
 setTimeout(function(){x.focus()},60);try{window.umami&&umami.track('menu-oeffnen')}catch(_){}}else{clearTimeout(tm);m.setAttribute('inert','');b.focus({preventScroll:true});}}
b.addEventListener('click',function(){set(!m.classList.contains('open'))});x.addEventListener('click',function(){set(false)});
m.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){set(false)});
 a.addEventListener('mouseenter',function(){var i=L.indexOf(a);if(i>=0&&i!==cur)show(i)})});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m.classList.contains('open'))set(false)});})();
</script>
"""


# ------------------------------------------------------------------ 3. «Живые» кнопки
BTN_CSS = r"""
.fxb{position:relative;overflow:hidden;isolation:isolate;display:inline-flex;align-items:center;justify-content:center;gap:12px;border-radius:999px!important;transition:color .45s cubic-bezier(.2,.8,.2,1),box-shadow .3s}
.fxb::before{content:"";position:absolute;inset:0;z-index:-1;border-radius:inherit;background:#1E2A4A;transform:translateY(101%);transition:transform .55s cubic-bezier(.2,.8,.2,1)}
.fxb:hover::before,.fxb:active::before,.fxb:focus-visible::before{transform:none}
.fxb:hover,.fxb:active{transform:none!important}
.fxb .ar{width:26px;height:26px;flex:0 0 26px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.2);font-size:14px;line-height:1;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.fxb:hover .ar,.fxb:active .ar{transform:rotate(-45deg)}
.pkg-btn.fxb{padding-left:22px;padding-right:12px;justify-content:space-between}
.pkg-btn.fxb::before{background:var(--amber)}.pkg.feat .pkg-btn.fxb::before,.ctotal .pkg-btn.fxb::before{background:#1E2A4A}
@media(prefers-reduced-motion:reduce){.fxb::before,.fxb .ar{transition:none}}
"""

_BTN = re.compile(r'<a ([^>]*?)class="(btn-demo|pkg-btn)"([^>]*)>(.*?)</a>', re.S)


def buttons(html_text):
    """Добавляет класс fxb и стрелку в кружке ко всем .btn-demo и .pkg-btn."""
    def rep(m):
        inner = m.group(4).rstrip()
        arrow = "→"
        for a in ("→", "↓", "↗"):
            if inner.endswith(a):
                inner, arrow = inner[:-1].rstrip(), a
                break
        return '<a %sclass="%s fxb"%s>%s<span class="ar" aria-hidden="true">%s</span></a>' % (m.group(1), m.group(2), m.group(3), inner, arrow)
    return _BTN.sub(rep, html_text)


# ------------------------------------------------------------------ 4. Карточки «Три шага»
STEPS_CSS = r"""
.stc{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:30px;list-style:none;padding:0}
.stc li{background:#fff;border:1px solid var(--line);border-radius:18px;padding:28px 24px}
.stc b{display:block;font-family:'DM Serif Display',Georgia,serif;font-style:italic;font-weight:400;font-size:46px;color:var(--amber);line-height:1;margin-bottom:12px}
.stc h3{font-size:19px;font-weight:600;margin-bottom:6px}
.stc p{font-size:15px;color:var(--ink-soft);line-height:1.6}
.js-rv .rv{opacity:0;transform:translateY(36px);transition:opacity 1s cubic-bezier(.2,.8,.2,1),transform 1s cubic-bezier(.2,.8,.2,1)}
.js-rv .rv.in{opacity:1;transform:none}
.js-rv .rv.d1{transition-delay:.12s}.js-rv .rv.d2{transition-delay:.24s}
@media(max-width:860px){.stc{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.js-rv .rv{opacity:1;transform:none;transition:none}}
"""

RV_JS_T = """<script>
(function(){if(!('IntersectionObserver' in window))return;document.documentElement.classList.add('js-rv');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.15});
var vh=innerHeight;document.querySelectorAll('%s').forEach(function(el){if(el.closest('.hero,.bm,#hdr,.pre,.demo-slide,.demo-track'))return;
 if(el.getBoundingClientRect().top<vh*.9)return;el.classList.add('rv');var s=el.previousElementSibling;if(s&&s.classList.contains('rv')&&!el.classList.contains('d1')&&!el.classList.contains('d2'))el.classList.add(s.classList.contains('d1')?'d2':'d1')});
document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});})();
</script>
"""


def steps_list(steps):
    """steps: [(заголовок, текст)] → карточки 01/02/03."""
    o = ['    <ol class="stc">\n']
    for i, (h, p) in enumerate(steps):
        o.append('      <li class="rv%s"><b aria-hidden="true">%02d</b><h3>%s</h3><p>%s</p></li>\n' % ((" d%d" % i) if i else "", i + 1, esc(h), esc(p)))
    o.append('    </ol>\n')
    return "".join(o)


MENU_CSS = MENU_CSS.replace("<style>", "<style>" + BTN_CSS + ".bm .btn-demo{min-height:52px;padding:12px 14px 12px 24px;font-weight:700;font-size:15px;text-decoration:none}\n", 1)

# ------------------------------------------------------------------ 5. Заголовок первого экрана выезжает по строкам
H1_CSS = r"""
.hw{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.1em;margin-bottom:-.1em}
.hw>span{display:inline-block;transform:translateY(110%);transition:transform 1.1s cubic-bezier(.2,.8,.2,1)}
.h1-in .hw>span{transform:none}
"""

H1_JS = r"""<script>(function(){var c=document.currentScript.previousElementSibling,h=document.querySelector(".hero h1");
try{if(matchMedia("(prefers-reduced-motion: reduce)").matches)return}catch(e){}
var k=0;function wrap(el){[].slice.call(el.childNodes).forEach(function(n){if(n.nodeType===3){var f=document.createDocumentFragment();
 n.textContent.split(/(\s+)/).forEach(function(w){if(!w)return;if(/^\s+$/.test(w)){f.appendChild(document.createTextNode(" "));return}
 var o=document.createElement("span"),i=document.createElement("span");o.className="hw";i.textContent=w;i.style.transitionDelay=(k++*0.04).toFixed(2)+"s";o.appendChild(i);f.appendChild(o)});
 n.parentNode.replaceChild(f,n)}else if(n.nodeType===1)wrap(n)})}
var els=[h,c].filter(function(x){return x});els.forEach(wrap);
function go(){requestAnimationFrame(function(){requestAnimationFrame(function(){els.forEach(function(x){x.classList.add("h1-in")})})})}
var p=document.getElementById("pre");if(p&&p.classList.contains("on")){document.addEventListener("pre-done",function(){setTimeout(go,250)},{once:true})}else go();})();</script>"""


def hero_h1(html_text):
    """Скрипт после .hero-claim: слова h1 и большого заголовка первого экрана выезжают снизу по очереди."""
    i = html_text.find('<p class="hero-claim">')
    j = html_text.find("</p>", i) if i >= 0 else -1
    return html_text if j < 0 else html_text[:j + 4] + H1_JS + html_text[j + 4:]


# ------------------------------------------------------------------ 1. Плавное появление блоков при прокрутке
RV_SEL = (".sec-label,.sec-title,.sec-sub,.svc,.pkg,.calc,.pr-common,.pr-vs,.pr-full-h,.ws-strip,.after,.af,.case,.demo-car,.also,"
          ".about-img,.about-text,.faq details,.contact-inner>*,.gs-box,.pkg-note")
RV_OFF_CSS = ".js-rv :is(%s){animation:none!important}\n" % RV_SEL

RV_JS = RV_JS_T.replace('%s', RV_SEL)
CSS = PRE_CSS + STEPS_CSS + H1_CSS + RV_OFF_CSS
