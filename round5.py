# Round 5: the last pieces from the reference site.
# Treatment "at a glance" facts, who-it-helps / what-to-expect lists, treatment card milestones,
# specialities intro and groups, story taglines, and short page lines. Safe to run more than once.
import round4
import html as H
import json
import os
import re

e = H.escape
REF_SLUG = {"infertility-support": "infertility-support-programs", "dialysis-medical-support": "dialysis-modern-medical-support"}
UI = dict(
    glance=("Pathway at a glance", "المسار في لمحة"), care=("Care", "نوع الرعاية"), ms=("Milestones", "المراحل"),
    spec=("Specialities", "التخصصات"), ther=("Therapies", "العلاجات"),
    who=("Who this pathway helps", "لمن هذا المسار"), exp=("What to expect", "ماذا تتوقع"),
    coord=("Speak to a Care Coordinator", "تحدّث مع منسّق الرعاية"),
)


def _strip(s, tag):
    return re.sub(rf"<!--{tag}-->.*?<!--/{tag}-->", "", s, flags=re.S)


def _wrap(tag, html):
    return f"<!--{tag}-->{html}<!--/{tag}-->"


def _edit(path, fn):
    if not os.path.exists(path):
        return
    s = open(path, encoding="utf-8").read()
    s2 = fn(s)
    if s2 != s:
        open(path, "w", encoding="utf-8").write(s2)


def _after(s, anchor, block, start=0):
    i = s.find(anchor, start)
    if i < 0:
        return s
    i += len(anchor)
    return s[:i] + block + s[i:]


def run(lang):
    k = 0 if lang == "en" else 1
    sfx = "" if lang == "en" else "-ar"
    if lang == "en":
        D = json.load(open("ref_round5.json", encoding="utf-8"))
    else:
        if not os.path.exists("i18n/round5_ar.json"):
            print("round5: Arabic not ready, skipped"); return
        D = json.load(open("i18n/round5_ar.json", encoding="utf-8"))
    t = {kk: v[k] for kk, v in UI.items()}
    ref_to_ours = {v: kk for kk, v in REF_SLUG.items()}

    # 1. Treatment pages: at-a-glance facts (visible) + who / what to expect (inside Read more)
    n = 0
    for rslug, v in D["treat"].items():
        slug = ref_to_ours.get(rslug, rslug)
        path = f"treatment-{slug}{sfx}.html"
        if not os.path.exists(path):
            continue
        c = v.get("card") or {}
        rows = []
        for key, lab in (("care", t["care"]), ("milestones", t["ms"]), ("specialities", t["spec"]), ("therapies", t["ther"])):
            items = c.get(key) or (v.get("milestones") if key == "milestones" else None)
            if items:
                sep = ", " if key in ("specialities", "therapies") else " · "
                rows.append(f"<div><dt>{lab}</dt><dd>{sep.join(e(x) for x in items)}</dd></div>")
        tag = f'<p class="dt-tag">{e(c["tag"])}</p>' if c.get("tag") else ""
        glance = f'<div class="dt-glance">{tag}<dl>{"".join(rows)}</dl></div>' if rows or tag else ""
        lists = ""
        for key, lab in (("who", t["who"]), ("expect", t["exp"])):
            if v.get(key):
                lists += f'<div><h3 class="th-h">{lab}</h3><ul class="dt-list">{"".join(f"<li>{e(x)}</li>" for x in v[key])}</ul></div>'
        lists = f'<div class="dt-lists">{lists}</div>' if lists else ""

        def f(s, glance=glance, lists=lists):
            s = _strip(_strip(s, "r5-glance"), "r5-lists")
            i = s.find('<section class="ip-sec dt-path">')
            if i < 0:
                return s
            j = s.find("</p>", s.find('<p class="dt-about-p">', i)) + 4 if '<p class="dt-about-p">' in s[i:i + 4000] else s.find("</h2>", i) + 5
            s = s[:j] + _wrap("r5-glance", glance) + s[j:]
            s = _after(s, '<div class="rm-body">', _wrap("r5-lists", lists), s.find('<section class="ip-sec dt-path">'))
            return s
        _edit(path, f)
        n += 1

    # 2. Treatments list: milestones line on each card
    def f(s):
        s = re.sub(r"<!--r5-ms-->.*?<!--/r5-ms-->", "", s, flags=re.S)
        for rslug, v in D["treat"].items():
            slug = ref_to_ours.get(rslug, rslug)
            ms = (v.get("card") or {}).get("milestones") or v.get("milestones")
            if not ms:
                continue
            href = f'<a href="treatment-{slug}{sfx}.html">'
            i = s.find(href)
            if i < 0:
                continue
            j = s.find("</p>", i) + 4
            s = s[:j] + _wrap("r5-ms", f'<small class="tc-ms">{" · ".join(e(x) for x in ms)}</small>') + s[j:]
        L = D["lines"]
        s = _strip(s, "r5-th")
        i = s.find('<p class="tp-lede">')
        if i > 0:
            s = s[:i] + _wrap("r5-th", f'<p class="tp-kick">{e(L["treat_h"])}</p>') + s[i:]
        return s
    _edit(f"treatments{sfx}.html", f)

    # 3. Specialities: statement + three groups after the hero; coordinator box text
    S = D["spec"]
    groups = "".join(f'<li><h3>{e(a)}</h3><small class="ab-kick">{e(b)}</small><p>{e(c)}</p></li>' for a, b, c in S["groups"])
    block = (f'<section class="ip-sec sp-intro"><div class="wrap reveal"><h2 class="ip-h">{e(S["h1"])}</h2>'
             f'<p class="ip-big">{e(S["lede"])}</p><ul class="ip-cards sp-groups">{groups}</ul>{round4._cta(0 if lang == "en" else 1, "" if lang == "en" else "-ar")}</div></section>\n')

    def f(s):
        s = _strip(s, "r5-spec")
        i = s.find('<section class="ip-sec sp-all">')
        if i > 0:
            s = s[:i] + _wrap("r5-spec", block) + s[i:]
        m = re.search(r'(<section class="ip-cta">\s*<div class="wrap ip-cta-in reveal">\s*<div>)<h2>.*?</h2><p>.*?</p>(</div>)', s, flags=re.S)
        if m:
            s = s[:m.start()] + m.group(1) + f'<h2>{e(S["find_h"])}</h2><p>{e(S["find_p"])}</p>' + m.group(2) + s[m.end():]
            i = s.find('<section class="ip-cta">')
            s = s[:i] + re.sub(r'(<svg><use href="#i-wa"/></svg>)[^<]*(</a>)', lambda mm: mm.group(1) + t["coord"] + mm.group(2), s[i:], count=1)
        return s
    _edit(f"specialities{sfx}.html", f)

    # 4. Story taglines: grid cards and story page heroes
    T = D["story_tag"]

    def f(s):
        for slug, tag in T.items():
            m = re.search(rf'(<a class="th-card st-card" href="story-{re.escape(slug)}{sfx}\.html">.*?</h3>)<p>.*?</p>', s, flags=re.S)
            if m:
                s = s[:m.start()] + m.group(1) + f"<p>{e(tag)}</p>" + s[m.end():]
        return s
    _edit(f"stories{sfx}.html", f)
    for slug, tag in T.items():
        def g(s, tag=tag):
            s = _strip(s, "r5-st")
            i = s.find('id="ip-title"')
            j = s.find("</h1>", i) + 5 if i > 0 else -1
            return s[:j] + _wrap("r5-st", f'<p class="ip-lede reveal">{e(tag)}</p>') + s[j:] if j > 4 else s
        _edit(f"story-{slug}{sfx}.html", g)

    # 5. Short lines from the reference
    L = D["lines"]
    lead = lambda h, p="": f'<div class="wrap r5-lead reveal"><p class="r5-h">{e(h)}</p>{f"<p>{e(p)}</p>" if p else ""}</div>'

    def f(s):  # contact
        s = _strip(s, "r5-ct")
        return _after(s, '<section class="ip-sec">', _wrap("r5-ct", lead(L["contact_h"], L["contact_p"])))
    _edit(f"contact{sfx}.html", f)

    def f(s):  # stories
        s = _strip(s, "r5-sh")
        return _after(s, 'st-journeys"><div class="wrap">', _wrap("r5-sh", f'<p class="r5-h r5-h--in reveal">{e(L["stories_h"])}</p>'))
    _edit(f"stories{sfx}.html", f)

    def f(s):  # homepage FAQ intro
        s = _strip(s, "r5-home")
        return _after(s, '<div class="hf-intro reveal">', _wrap("r5-home", f'<p class="hf-tag">{e(L["home_tag"])}</p>'))
    _edit("index.html" if lang == "en" else "ar.html", f)

    def f(s):  # book
        s = _strip(s, "r5-book")
        i = s.find("<!--/r4-book-->")
        if i < 0:
            return s
        i += len("<!--/r4-book-->")
        return s[:i] + _wrap("r5-book", f'<p class="bk-tag">{e(L["book_tag"])}</p>') + s[i:]
    _edit(f"book{sfx}.html", f)

    def f(s):  # gallery
        s = _strip(s, "r5-ga")
        i = s.find('<section class="ip-sec ga-day">')
        j = s.find("</p>", s.find('<p class="ip-big">', i)) + 4 if i > 0 else -1
        return s[:j] + _wrap("r5-ga", f'<p class="ip-muted ga-sub">{e(L["gallery_p"])}</p>') + s[j:] if j > 4 else s
    _edit(f"gallery{sfx}.html", f)
    # 6. Ayurveda page: each therapy card carries the reference summary in full (clamped visually)
    if D.get("ayur"):
        A = {kk.lower().replace(" ", "-"): v for kk, v in D["ayur"].items()}  # keyed by page slug

        def f(s):
            def rep(m):
                txt = A.get(m.group(2))
                return m.group(1) + (f"<p>{e(txt)}</p>" if txt else m.group(3))
            return re.sub(r'(<a class="th-card" href="therapy-([a-z-]+?)(?:-ar)?\.html"><h3>[^<]+</h3>)(<p>.*?</p>)', rep, s)
        _edit(f"therapy-ayurveda{sfx}.html", f)
    print(f"Round 5 ({lang}): {n} treatment pages, treatment cards, specialities, stories, short lines")
