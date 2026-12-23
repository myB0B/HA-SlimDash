"""SlimDash - font size imposed by card_mod / uix on a card.

HA lets a card change its text size with card_mod (``ha-card { font-size: 1.3em }``).
SlimDash gives the card a class ``zNN`` (NN = scale in %) and adds, once per view,
a copy of the font-size / line-height rules of the style sheets scaled by NN %, under
that class. Heights, widths and spacings are not touched (the layout stays the one of
the grid); only the text grows. Everything is plain CSS 2 (works on Android 4.4).
"""
import os
import re

STATIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
FILES = {"t1": ["s.css"], "t2": ["s.css", "c-t2.css"], "t3": ["s.css", "c-t2.css", "c-t3.css"]}

BASE_PX = 14.0          # text size of a HA card (1em of ha-card)
BODY_PX = 18            # font-size of the SlimDash page (s.css)
MIN_PCT, MAX_PCT = 50, 300

_RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")
_COMMENT = re.compile(r"/\*.*?\*/", re.S)
_FS = re.compile(r"(?:^|[;\s])font-size\s*:\s*([\d.]+)\s*(px|em|rem|%)\s*(?:!important)?\s*(?:;|$)")
_PX = re.compile(r"(?:^|[;\s])(font-size|line-height)\s*:\s*([\d.]+)px")
_HOST = re.compile(r"(?:ha-card|:host)\s*\{([^}]*)\}")
_SKIP = re.compile(r"(?:^|[\s>+~])(?:html|body|h2)\b|\.ch\b|:root")
_FIRST = re.compile(r"^(\S+)")
_NUM = r"-?[\d.]+(?:px|em|rem|%)?"
_LEN = re.compile(r"^%s(?:\s+%s){0,3}$" % (_NUM, _NUM))
_SAFE = re.compile(r"^[\w\s.,%#()+\-]+$")
_BAD = re.compile(r"(?i)var\(|calc\(|url\(|env\(|expression|attr\(")
_COLOR = re.compile(r"(?i)^(#[0-9a-f]{3,8}|rgba?\([\d\s.,%]+\)|hsla?\([\d\s.,%deg]+\)|[a-z]{3,20})$")
# Properties applied from card_mod / uix / styles (old WebKit safe), with the accepted values
_SIMPLE = {n: _LEN for n in ("padding", "padding-top", "padding-right", "padding-bottom", "padding-left",
                              "margin", "margin-top", "margin-right", "margin-bottom", "margin-left",
                              "border-radius")}
_SIMPLE.update({"color": _COLOR, "opacity": re.compile(r"^(?:0|1|0?\.\d+)$"),
                "font-weight": re.compile(r"^(?:normal|bold|[1-9]00)$"),
                "text-align": re.compile(r"^(?:left|center|right)$"),
                "letter-spacing": _LEN, "border-width": _LEN})

_cache = {}


def _decls(c):
    """Declarations imposed on the card itself by card_mod / uix (``ha-card {}``, ``:host {}``
    or bare declarations) and by the ``styles: card:`` list of button-card: {property: value}."""
    out = {}
    css = ""
    for k in ("uix", "card_mod"):
        v = c.get(k)
        if isinstance(v, dict) and isinstance(v.get("style"), str):
            css += "\n" + v["style"]
    if css and "{{" not in css and "{%" not in css:
        css = _COMMENT.sub("", css)
        blocks = [m.group(1) for m in _HOST.finditer(css)] if "{" in css else [css]
        for b in blocks:
            for d in b.split(";"):
                n, _, val = d.partition(":")
                n, val = n.strip().lower(), re.sub(r"\s*!important\s*$", "", val.strip())
                if n and val:
                    out[n] = val
    st = c.get("styles")
    if isinstance(st, dict) and isinstance(st.get("card"), list):
        for d in st["card"]:
            if isinstance(d, dict):
                for n, val in d.items():
                    if isinstance(val, (str, int, float)) and not isinstance(val, bool):
                        out.setdefault(str(n).strip().lower(), str(val).strip())
    return out


def percent(c):
    """Scale in % (int) imposed on the card by card_mod / uix / button-card styles, or None."""
    val = _decls(c).get("font-size")
    m = _FS.search("font-size:%s;" % val) if val else None
    if not m:
        return None
    n, unit = float(m.group(1)), m.group(2)
    f = {"px": n / BASE_PX, "em": n, "rem": n * 16 / BASE_PX, "%": n / 100}[unit]
    pct = int(round(f * 100))
    if abs(pct - 100) < 2:
        return None
    return max(MIN_PCT, min(MAX_PCT, pct))


def style(c):
    """Simple CSS of the card (spacing, border radius, colour, alignment...), as inline style."""
    out = []
    for n, val in _decls(c).items():
        ok = _SIMPLE.get(n)
        if ok and _SAFE.match(val) and not _BAD.search(val) and ok.match(val):
            out.append("%s:%s" % (n, val))
    return ";".join(out)


def mark(html, pct=None, css=""):
    """Adds the class zNN and the inline style to the first element of the card."""
    m = re.match(r"^\s*<[A-Za-z0-9]+[^>]*>", html)
    if not m:
        return html
    tag = m.group(0)
    new = tag
    if pct:
        if re.search(r'\sclass="', new):
            new = re.sub(r'(\sclass=")([^"]*)"', lambda x: '%s%s z%d"' % (x.group(1), x.group(2), pct), new, 1)
        else:
            return html
    if css:
        if re.search(r'\sstyle="', new):
            new = re.sub(r'(\sstyle=")([^"]*)"', lambda x: '%s%s;%s"' % (x.group(1), x.group(2).rstrip(";"), css), new, 1)
        else:
            new = new[:-1].rstrip("/").rstrip() + ' style="%s"' % css + new[-1]
    return new + html[m.end():]


def _rules(cls):
    if cls not in _cache:
        out = []
        for name in FILES.get(cls, FILES["t1"]):
            try:
                with open(os.path.join(STATIC, name), encoding="utf-8") as f:
                    text = _COMMENT.sub("", f.read())
            except OSError:
                continue
            for sel, body in _RULE.findall(text):
                sel = sel.strip()
                if not sel or sel.startswith("@"):
                    continue
                props = [(m.group(1), float(m.group(2))) for m in _PX.finditer(body)]
                if not props:
                    continue
                parts = [s.strip() for s in sel.split(",") if s.strip() and not _SKIP.search(s)]
                if parts:
                    out.append((parts, props))
        _cache[cls] = out
    return _cache[cls]


def css(cls, scales):
    """Scaled copy of the font rules for each scale (in %) used by the view."""
    out = []
    for pct in sorted(scales):
        k, z = pct / 100.0, ".z%d" % pct
        out.append("%s{font-size:%.1fpx !important}" % (z, BODY_PX * k))
        for parts, props in _rules(cls):
            decl = ";".join("%s:%.1fpx !important" % (n, v * k) for n, v in props)
            sels = []
            for s in parts:
                sels.append(z + " " + s)                    # inside the card
                m = _FIRST.match(s)
                if m and ":" not in m.group(1):
                    sels.append(m.group(1) + z + s[m.end(1):])   # the card itself
            out.append("%s{%s}" % (",".join(sels), decl))
    return "<style>%s</style>" % "".join(out) if out else ""
