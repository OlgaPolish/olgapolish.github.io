#!/usr/bin/env python3
"""Umami + плашка «Entwurf · Demo von olhapolishchuk.de» на всех /demo/*/index.html (20.12.2026).

Запуск из корня репозитория:  python _build/demo_bar.py
Повторный запуск безопасен: вставки между маркерами <!-- op-umami -->…<!-- /op-umami --> и
<!-- op-demo-bar -->…<!-- /op-demo-bar --> заменяются целиком. Тот же website-id, что у главной;
DNT и localStorage «umami.disabled» скрипт Umami уважает сам.
Плашка — обычный блок в самом конце страницы (не fixed), чтобы не перекрывать кнопки демо.
Язык плашки и ссылки берётся из <html lang>, переключатель языка демо подхватывается.
"""
import os
import re
import sys

UMAMI_SRC = "https://cloud.umami.is/script.js"
UMAMI_ID = "fe1a89e7-ba92-4d19-99cf-5949bb100cdd"

HEAD = ('<!-- op-umami --><script defer src="%s" data-website-id="%s" data-domains="olhapolishchuk.de" '
        'data-do-not-track="true"></script><!-- /op-umami -->' % (UMAMI_SRC, UMAMI_ID))

BAR = r"""<!-- op-demo-bar --><style>
#op-demo-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:12px 18px;background:#1E2A4A;color:#fff;font:15px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;padding:22px 16px 72px;text-align:center}
#op-demo-bar a{color:#fff}
#op-demo-bar .op-l{text-decoration:underline;text-underline-offset:3px}
#op-demo-bar .op-b{display:inline-flex;align-items:center;min-height:46px;padding:11px 22px;border-radius:8px;background:#D48B3A;font-weight:700;text-decoration:none}
#op-demo-bar .op-b:hover{background:#E0A05A}
</style>
<div id="op-demo-bar" data-stil="%(slug)s"><span><span class="op-t"></span> <a class="op-l" href="/"></a></span><a class="op-b" href="/" data-umami-event="demo-page-will" data-umami-event-stil="%(slug)s"></a></div>
<script>(function(){var b=document.getElementById('op-demo-bar');if(!b)return;var s=b.getAttribute('data-stil'),
T={de:['Entwurf · Demo von','So eine Webseite möchte ich →','/'],ru:['Черновик · демо от','Хочу такой же сайт →','/ru/'],uk:['Чернетка · демо від','Хочу такий самий сайт →','/uk/']};
function ap(){var l=(document.documentElement.lang||'de').slice(0,2).toLowerCase();if(l==='ua')l='uk';var x=T[l]||T.de,
q='?utm_source=demo&utm_medium=demo-bar&utm_content='+s+'#contact';b.querySelector('.op-t').textContent=x[0];
var a=b.querySelector('.op-l');a.textContent='olhapolishchuk.de';a.href=x[2]+q;var c=b.querySelector('.op-b');c.textContent=x[1];c.href=x[2]+q;}
ap();if(window.MutationObserver)new MutationObserver(ap).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});})();</script><!-- /op-demo-bar -->"""


def patch(path, slug):
    with open(path, encoding="utf-8") as f:
        s = f.read()
    s = re.sub(r"<!-- op-umami -->.*?<!-- /op-umami -->\n?", "", s, flags=re.S)
    s = re.sub(r"<!-- op-demo-bar -->.*?<!-- /op-demo-bar -->\n?", "", s, flags=re.S)
    i = s.lower().rfind("</head>")
    j = s.lower().rfind("</body>")
    if i < 0 or j < 0:
        raise SystemExit("нет </head> или </body>: " + path)
    s = s[:i] + HEAD + "\n" + s[i:]
    j = s.lower().rfind("</body>")
    s = s[:j] + (BAR % dict(slug=slug)) + "\n" + s[j:]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    d = os.path.join(root, "demo")
    for slug in sorted(os.listdir(d)):
        p = os.path.join(d, slug, "index.html")
        if os.path.isfile(p):
            patch(p, slug)
            print("ok", slug)


if __name__ == "__main__":
    main()
