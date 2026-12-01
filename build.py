"""Builds the static pages of tafloria.com. Run: python3 build.py"""
import pathlib
ROOT = pathlib.Path(__file__).parent
EMAIL = "support@tafloria.com"
UI = {
  "en": {"home":"Home","privacy":"Privacy","support":"Support","other":"한국어","rights":"© 2026 OortSync, Inc."},
  "ko": {"home":"홈","privacy":"개인정보처리방침","support":"지원","other":"English","rights":"© 2026 OortSync, Inc."},
}
def page(lang, path, title, desc, body):
    t = UI[lang]
    pre = "/ko" if lang == "ko" else ""
    other_pre = "" if lang == "ko" else "/ko"
    other_path = path if path != "/" or lang == "en" else "/"
    cur = lambda p: ' aria-current="page"' if p == path else ""
    html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://tafloria.com{pre}{path}">
<link rel="alternate" hreflang="en" href="https://tafloria.com{path}">
<link rel="alternate" hreflang="ko" href="https://tafloria.com/ko{path}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header><div class="wrap">
<a class="brand" href="{pre}/"><img src="/apple-touch-icon.png" alt="">Tafloria</a>
<nav><a href="{pre}/"{cur('/')}>{t['home']}</a><a href="{pre}/privacy/"{cur('/privacy/')}>{t['privacy']}</a><a href="{pre}/support/"{cur('/support/')}>{t['support']}</a><a href="{other_pre}{path}" hreflang="{'en' if lang=='ko' else 'ko'}">{t['other']}</a></nav>
</div></header>
<main><div class="wrap">
{body.strip()}
</div></main>
<footer><div class="wrap"><span>{t['rights']}</span><a href="mailto:{EMAIL}">{EMAIL}</a></div></footer>
</body>
</html>
"""
    out = ROOT / (lang if lang == "ko" else "") / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")

for lang in ("en", "ko"):
    for path in ("/", "/privacy/", "/support/"):
        src = ROOT / "content" / lang / (("home" if path == "/" else path.strip("/")) + ".html")
        title, desc, body = src.read_text(encoding="utf-8").split("\n---\n", 2)
        page(lang, path, title.strip(), desc.strip(), body)
print("built")
