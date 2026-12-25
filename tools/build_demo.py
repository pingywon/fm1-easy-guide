#!/usr/bin/env python3
"""Builds demo/site/ (the Follow-Along app) from demo/src/app.html."""
import os, shutil, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import build  # the guide's own generator; device("demo") draws the clickable panel
import i18n

PAGES = os.environ.get("FM1_PAGES", "https://pingywon.github.io/fm1-easy-guide/")  # a fork can preview elsewhere
VERSION = open(os.path.join(HERE, "VERSION")).read().strip()
SITE = os.path.join(HERE, "demo", "site")


def localized(lang):
    """The same two pages, translated, one folder deeper: demo/site/<lang>/ and demo/site/<lang>/sloop/."""
    for name, folder in (("app.html", lang), ("sloop.html", os.path.join(lang, "sloop"))):
        html = i18n.translate(open(os.path.join(HERE, "demo", "src", name), encoding="utf-8").read(), lang, name)
        html = html.replace("url(../fonts/", "url(../../fonts/").replace("url(fonts/", "url(../fonts/")
        for k, v in (("{{PANEL}}", build.device("demo")), ("{{VERSION}}", VERSION), ("{{PAGES}}", PAGES)):
            html = html.replace(k, v)
        os.makedirs(os.path.join(SITE, folder), exist_ok=True)
        open(os.path.join(SITE, folder, "index.html"), "w", encoding="utf-8").write(html)


def main():
    shutil.rmtree(SITE, ignore_errors=True)
    os.makedirs(os.path.join(SITE, "fonts"))
    html = open(os.path.join(HERE, "demo", "src", "app.html")).read()
    for k, v in (("{{PANEL}}", build.device("demo")), ("{{VERSION}}", VERSION), ("{{PAGES}}", PAGES)):
        assert k in html, k
        html = html.replace(k, v)
    open(os.path.join(SITE, "index.html"), "w").write(html)
    for f in os.listdir(os.path.join(HERE, "fonts")):
        if f.endswith(".woff2"):
            shutil.copy(os.path.join(HERE, "fonts", f), os.path.join(SITE, "fonts", f))
    os.makedirs(os.path.join(SITE, "sloop"))
    sl = open(os.path.join(HERE, "demo", "src", "sloop.html")).read()
    for k, v in (("{{PANEL}}", build.device("demo")), ("{{VERSION}}", VERSION), ("{{PAGES}}", PAGES)):
        assert k in sl, k
        sl = sl.replace(k, v)
    open(os.path.join(SITE, "sloop", "index.html"), "w").write(sl)
    for lang in i18n.LANGS:
        localized(lang)
    open(os.path.join(SITE, "_headers"), "w").write(
        "/*\n  X-Robots-Tag: noindex, nofollow\n  Cache-Control: no-cache\n  X-Content-Type-Options: nosniff\n")
    open(os.path.join(SITE, "version.txt"), "w").write(VERSION + "\n")
    print(f"demo/site built, v{VERSION}, {len(html)} + sloop {len(sl)} bytes, also in: {' '.join(i18n.LANGS)}")


if __name__ == "__main__":
    main()
