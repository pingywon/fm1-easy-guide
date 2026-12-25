#!/usr/bin/env python3
"""Build-time translations. i18n/<lang>.json maps exact English source fragments to their translation,
one table per source file, so the English pages stay the only copy of the markup and the code."""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = sorted(f[:-5] for f in os.listdir(os.path.join(HERE, "i18n")) if f.endswith(".json"))


def translate(text, lang, section):
    """Swaps every fragment of the section's table found in text, longest first, in a single pass
    (so a translation is never translated again). Warns about fragments the source no longer has."""
    table = json.load(open(os.path.join(HERE, "i18n", lang + ".json"), encoding="utf-8"))[section]
    keys = sorted(table, key=len, reverse=True)
    used = set()

    def swap(m):
        used.add(m.group(0))
        return table[m.group(0)]

    out = re.sub("|".join(re.escape(k) for k in keys), swap, text)
    for k in keys:
        if k not in used:
            print(f"WARN: i18n/{lang}.json [{section}]: not in the source any more: {k[:70]!r}", file=sys.stderr)
    return out.replace('<html lang="en">', f'<html lang="{lang}">')
