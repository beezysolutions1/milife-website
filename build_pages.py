#!/usr/bin/env python3
"""Build every page from index.html (the master copy).

    python3 build_pages.py

Writes:
  ar.html        Arabic homepage        (via build_ar.py)
  book.html      English booking page   (from index.html)
  book-ar.html   Arabic booking page    (from ar.html)
"""
import os
import re
import build_ar

BOOK_META = {
    "en": {
        "title": "Book a Consultation | Milife Medicity, Kerala",
        "desc": "Request a consultation with Milife Medicity in Kottakkal, Kerala. A doctor reviews your case and our team replies on WhatsApp in Arabic or English.",
        "canonical": "https://www.milifemedicity.com/en/book-now",
        "home": "index.html", "self": "book.html", "other": "book-ar.html",
        "crumb_home": "Home", "crumb_here": "Book a consultation",
        "next": "What happens next", "patients": "patients cared for", "rating": "Google rating",
        "photo_alt": "The Milife Medicity main campus in Kottakkal, Kerala at sunrise",
    },
    "ar": {
        "title": "احجز استشارة | ماي لايف مدسيتي، كيرالا",
        "desc": "اطلب استشارة مع ماي لايف مدسيتي في كوتاكال، كيرالا. يراجع طبيب حالتك ويرد عليك فريقنا عبر واتساب بالعربية أو الإنجليزية.",
        "canonical": "https://www.milifemedicity.com/ar/book-now",
        "home": "ar.html", "self": "book-ar.html", "other": "book.html",
        "crumb_home": "الرئيسية", "crumb_here": "احجز استشارة",
        "next": "ماذا يحدث بعد ذلك", "patients": "مريض تلقّوا رعايتنا", "rating": "تقييم Google",
        "photo_alt": "الحرم الرئيسي لماي لايف مدسيتي في كوتاكال، كيرالا عند الشروق",
    },
}


def cut(s, start, end, include_end=True):
    a = s.index(start)
    b = s.index(end, a) + (len(end) if include_end else 0)
    return s[a:b]


def book_page(src, lang):
    m = BOOK_META[lang]
    s = open(src, encoding="utf-8").read()
    head = s[: s.index("<body")]
    head = re.sub(r"<title>.*?</title>", f"<title>{m['title']}</title>", head, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', rf'\g<1>{m["desc"]}\g<2>', head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', rf'\g<1>{m["title"]}\g<2>', head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', rf'\g<1>{m["desc"]}\g<2>', head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', rf'\g<1>{m["canonical"]}\g<2>', head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', rf'\g<1>{m["canonical"]}\g<2>', head)
    head = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*"', '<link rel="alternate" hreflang="en" href="https://www.milifemedicity.com/en/book-now"', head)
    head = re.sub(r'<link rel="alternate" hreflang="ar" href="[^"]*"', '<link rel="alternate" hreflang="ar" href="https://www.milifemedicity.com/ar/book-now"', head)
    head = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*"', '<link rel="alternate" hreflang="x-default" href="https://www.milifemedicity.com/en/book-now"', head)
    head = re.sub(r'\s*<link rel="preload" as="image"[^>]*/>', "", head)
    head = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)

    body_open = s[s.index("<body"): s.index("<header")]
    header = cut(s, "<header", "</header>")
    section = cut(s, '  <section class="close book"', "</section>")
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]

    # on the booking page, "Book" buttons scroll to the form; section links go back to the homepage
    header = header.replace(f'href="{m["self"]}"', 'href="#book"')
    tail = tail.replace(f'href="{m["self"]}"', 'href="#book"')
    for anchor in ("treatments", "doctors", "why", "how", "stories"):
        header = header.replace(f'href="#{anchor}"', f'href="{m["home"]}#{anchor}"')
    # language switch points at the other booking page
    other_home = "ar.html" if lang == "en" else "index.html"
    header = header.replace(f'href="{other_home}"', f'href="{m["other"]}"')

    # pieces reused from the (already translated) homepage
    h_title = re.search(r'<h2 id="close-title">(.*?)</h2>', section).group(1)
    lede = cut(section, '<p class="book-lede">', "</p>")
    form = cut(section, '<form class="book-form"', "</form>")
    done = cut(section, '<div class="book-done"', "</a>\n        </div>")
    direct = cut(section, '<div class="book-direct">', "</a>\n        </div>")
    steps = cut(s, '<ol class="steps', "</ol>").replace('class="steps reveal"', 'class="steps"')
    rv = re.findall(r'<figure class="rv">.*?<blockquote>(.*?)</blockquote>.*?<b>(.*?)</b>', s, flags=re.S)
    quote, who = rv[1]
    gsym = '<svg class="bk-g" aria-hidden="true"><use href="#i-g"/></svg>'

    section = f'''  <section class="bk" id="contact" aria-labelledby="close-title">
    <div class="bk-grid">
      <aside class="bk-visual reveal">
        <img src="images/campus-kottakkal-1200.webp" srcset="images/campus-kottakkal-800.webp 800w, images/campus-kottakkal-1200.webp 1200w, images/campus-kottakkal-1800.webp 1800w" sizes="(max-width: 1000px) 100vw, 44vw" alt="{m['photo_alt']}" width="1200" height="719" fetchpriority="high" />
        <div class="bk-cap">
          <div class="bk-chip">
            <span class="bk-chip-item">{gsym}<b dir="ltr">4.5</b><span class="bk-chip-stars" aria-hidden="true">★★★★<span class="star-half">★</span></span><small>{m['rating']}</small></span>
            <span class="bk-chip-sep" aria-hidden="true"></span>
            <span class="bk-chip-item"><b dir="ltr">30,000+</b><small>{m['patients']}</small></span>
          </div>
        </div>
      </aside>
      <div class="bk-main">
        <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{m["home"]}">{m["crumb_home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{m["crumb_here"]}</span></nav>
        <h1 class="bk-title reveal" id="close-title">{h_title}</h1>
        {lede.replace('class="book-lede"', 'class="bk-lede reveal"')}
        <div class="book-card bk-card reveal" id="book">
        {form}
        {done}
        </div>
        <div class="bk-next reveal">
          <h2>{m["next"]}</h2>
          {steps}
        </div>
        {direct.replace('class="book-direct"', 'class="book-direct bk-direct reveal"')}
      </div>
    </div>
  </section>'''
    page = (head + body_open.replace("<body", '<body class="page-book"', 1) + header + "\n\n<main id=\"main\">\n" + section
            + "\n</main>\n\n" + footer + "\n\n" + tail)
    open(m["self"], "w", encoding="utf-8").write(page)
    print("Wrote", m["self"])


TREAT_META = {
    "en": {
        "title": "Treatments | 21 Treatment Pathways | Milife Medicity, Kerala",
        "desc": "Stroke, spinal cord, brain injury, cerebral palsy, autism and more: 21 rehabilitation and Ayurveda pathways at Milife Medicity in Kottakkal, Kerala.",
        "canonical": "https://www.milifemedicity.com/en/treatments", "alt_en": "https://www.milifemedicity.com/en/treatments", "alt_ar": "https://www.milifemedicity.com/ar/treatments",
        "home": "index.html", "self": "treatments.html", "other": "treatments-ar.html", "book": "book.html",
        "crumb_home": "Home", "crumb_here": "Treatments",
        "h1": "Treatments", "lede": "21 treatment pathways that combine modern rehabilitation with Kerala Ayurveda, for adults and children. One team plans your care from day one.",
        "s1": "21", "s1l": "treatment pathways", "s2": "400+", "s2l": "medical experts", "s3": "4.5", "s3l": "Google rating",
        "cond_h": "Diseases & Disorders we treat", "cond_note": "Don't see your condition? Send us the report and ask.",
        "conds": ["Stroke", "Paralysis", "Spinal cord injury", "Brain injury", "Parkinson's disease", "Multiple sclerosis", "Guillain-Barré syndrome", "Neuropathy", "Muscle diseases", "Back pain", "Slip disc", "Neck pain", "Sciatica", "Frozen shoulder", "Arthritis", "Sports injuries", "Cerebral palsy", "Autism", "Developmental delay", "Speech problems", "Infertility", "Women's health", "Urinary problems", "Psoriasis", "Skin diseases", "Eye and ear problems", "Dental problems", "Piles", "Fistula", "Older-age health problems", "Diabetes (supportive care)", "Kidney failure (supportive care)"],
        "cta_h": "Not sure which pathway fits?", "cta_p": "Send us your reports. A Milife doctor reviews your case and suggests the right programme.",
    },
    "ar": {
        "title": "العلاجات | 21 مسارًا علاجيًا | ماي لايف مدسيتي، كيرالا",
        "desc": "الجلطة الدماغية، الحبل الشوكي، إصابات الدماغ، الشلل الدماغي، التوحد وغيرها: 21 مسارًا للتأهيل والأيورفيدا في ماي لايف مدسيتي في كوتاكال، كيرالا.",
        "canonical": "https://www.milifemedicity.com/ar/treatments", "alt_en": "https://www.milifemedicity.com/en/treatments", "alt_ar": "https://www.milifemedicity.com/ar/treatments",
        "home": "ar.html", "self": "treatments-ar.html", "other": "treatments.html", "book": "book-ar.html",
        "crumb_home": "الرئيسية", "crumb_here": "العلاجات",
        "h1": "العلاجات", "lede": "21 مسارًا علاجيًا تجمع بين التأهيل الحديث والأيورفيدا الكيرالية، للكبار والأطفال. فريق واحد يخطط لرعايتك من اليوم الأول.",
        "s1": "21", "s1l": "مسارًا علاجيًا", "s2": "400+", "s2l": "خبير طبي", "s3": "4.5", "s3l": "تقييم Google",
        "cond_h": "الأمراض والاضطرابات التي نعالجها", "cond_note": "لا ترى حالتك؟ أرسل لنا التقرير واسأل.",
        "conds": ["الجلطة الدماغية", "الشلل", "إصابة الحبل الشوكي", "إصابة الدماغ", "مرض باركنسون", "التصلب المتعدد", "متلازمة غيلان باريه", "اعتلال الأعصاب", "أمراض العضلات", "آلام الظهر", "الانزلاق الغضروفي", "آلام الرقبة", "عرق النسا", "تيبّس الكتف", "التهاب المفاصل", "الإصابات الرياضية", "الشلل الدماغي", "التوحد", "تأخر النمو", "مشكلات النطق", "العقم", "صحة المرأة", "مشكلات المسالك البولية", "الصدفية", "الأمراض الجلدية", "مشكلات العين والأذن", "مشكلات الأسنان", "البواسير", "الناسور", "مشكلات صحة كبار السن", "السكري (رعاية داعمة)", "الفشل الكلوي (رعاية داعمة)"],
        "cta_h": "لست متأكدًا من المسار المناسب؟", "cta_p": "أرسل لنا تقاريرك. يراجع طبيب من ماي لايف حالتك ويقترح البرنامج المناسب لك.",
    },
}


def page_head(s, m):
    head = s[: s.index("<body")]
    head = re.sub(r"<title>.*?</title>", f"<title>{m['title']}</title>", head, flags=re.S)
    for pat, val in ((r'(<meta name="description" content=")[^"]*(")', m["desc"]), (r'(<meta property="og:title" content=")[^"]*(")', m["title"]),
                     (r'(<meta property="og:description" content=")[^"]*(")', m["desc"]), (r'(<link rel="canonical" href=")[^"]*(")', m["canonical"]),
                     (r'(<meta property="og:url" content=")[^"]*(")', m["canonical"])):
        head = re.sub(pat, rf"\g<1>{val}\g<2>", head)
    head = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*"', f'<link rel="alternate" hreflang="en" href="{m["alt_en"]}"', head)
    head = re.sub(r'<link rel="alternate" hreflang="ar" href="[^"]*"', f'<link rel="alternate" hreflang="ar" href="{m["alt_ar"]}"', head)
    head = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*"', f'<link rel="alternate" hreflang="x-default" href="{m["alt_en"]}"', head)
    head = re.sub(r'\s*<link rel="preload" as="image"[^>]*/>', "", head)
    head = re.sub(r'\s*<script type="application/ld\+json">.*?</script>', "", head, flags=re.S)
    return head


def treatments_page(src, lang):
    m = TREAT_META[lang]
    s = open(src, encoding="utf-8").read()
    head = page_head(s, m)
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-treat"', 1)
    header = cut(s, "<header", "</header>")
    for anchor in ("doctors", "why", "how", "stories", "contact"):
        header = header.replace(f'href="#{anchor}"', f'href="{m["home"]}#{anchor}"')
    other_home = "ar.html" if lang == "en" else "index.html"
    header = header.replace(f'href="{other_home}"', f'href="{m["other"]}"')
    header = header.replace(f'<a href="{m["self"]}">', f'<a href="{m["self"]}" aria-current="page">')

    tsec = cut(s, '  <section class="band" id="treatments"', "</section>")
    tsec = re.sub(r'\s*<div class="section-head reveal">.*?</div>\n', "\n", tsec, count=1, flags=re.S)
    tsec = re.sub(r'\s*<div class="pathways-foot">.*?</div>', "", tsec, count=1, flags=re.S)
    tsec = tsec.replace('class="tgrid reveal" id="tgrid"', 'class="tgrid reveal" id="tgrid" data-all')
    tsec = tsec.replace('<section class="band" id="treatments"', '<section class="band tp-list" id="treatments"', 1)
    tsec = tsec.replace('aria-labelledby="treat-title"', 'aria-labelledby="tp-title"')
    how = cut(s, '  <section class="band band--forest" id="how"', "</section>")
    cta = cut(s, '  <section class="close cta-band"', "</section>")
    cta = re.sub(r'(<h2 id="cta-title">).*?(</h2>)', rf"\g<1>{m['cta_h']}\g<2>", cta)
    cta = re.sub(r'(<h2 id="cta-title">.*?</h2>\s*<p>).*?(</p>)', rf"\g<1>{m['cta_p']}\g<2>", cta, flags=re.S)
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]

    hero = f'''  <section class="tp-hero" aria-labelledby="tp-title">
    <div class="wrap">
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{m["home"]}">{m["crumb_home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{m["crumb_here"]}</span></nav>
      <div class="tp-head">
        <div class="reveal">
          <h1 id="tp-title">{m["h1"]}</h1>
          <p class="tp-lede">{m["lede"]}</p>
        </div>
        <ul class="tp-stats reveal">
          <li><span class="tps-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19V5M4 19h16M8 15l3-4 3 2 5-6"/></svg></span><span class="tps-body"><b dir="ltr"><span data-count="{m['s1']}">{m['s1']}</span></b><span class="tps-l">{m["s1l"]}</span></span></li>
          <li><span class="tps-ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="8" r="3"/><circle cx="16.5" cy="9" r="2.5"/><path d="M2.5 20a5.5 5.5 0 0 1 11 0M13.5 19.5a4.5 4.5 0 0 1 8 0"/></svg></span><span class="tps-body"><b dir="ltr"><span data-count="400" data-suffix="+">400+</span></b><span class="tps-l">{m["s2l"]}</span></span></li>
          <li><span class="tps-ic tps-ic--g" aria-hidden="true"><svg><use href="#i-g"/></svg></span><span class="tps-body"><b dir="ltr"><span data-count="45" data-decimals="1">4.5</span><i class="tps-stars" aria-hidden="true">★★★★<span class="star-half">★</span></i></b><span class="tps-l">{m["s3l"]}</span></span></li>
        </ul>
      </div>
    </div>
  </section>
'''
    import html as _H
    cond = (f'  <section class="ip-sec tp-cond"><div class="wrap"><h2 class="ip-h">{m["cond_h"]}</h2><ul class="ip-tags reveal">'
            + "".join(f"<li>{_H.escape(c)}</li>" for c in m["conds"]) + f'</ul><p class="ip-muted ip-note">{_H.escape(m["cond_note"])}</p>'
            + f'<a class="link tp-therapies" href="{"therapies.html" if lang == "en" else "therapies-ar.html"}">{"Ayurveda & other therapies" if lang == "en" else "الأيورفيدا والعلاجات الأخرى"}<svg><use href="#i-arrow"/></svg></a></div></section>\n')
    page = head + body_open + header + '\n\n<main id="main">\n' + hero + tsec + "\n" + cond + "\n" + how + "\n\n" + cta + "\n</main>\n\n" + footer + "\n\n" + tail
    open(m["self"], "w", encoding="utf-8").write(page)
    print("Wrote", m["self"])


NO_PHOTO = {"motor-neurone-disease-rehabilitation", "metabolic-lifestyle-disorders", "dialysis-medical-support", "infertility-support"}


REF_SLUG = {"infertility-support": "infertility-support-programs", "dialysis-medical-support": "dialysis-modern-medical-support"}
REL_LINK = {"Physiotherapy": "therapy-physiotherapy", "Ozone Therapy": "therapy-ozone-therapy", "Hijama & Cupping": "therapy-unani-hijama",
            "Ayurveda & Panchakarma": "therapy-ayurveda", "Yoga & Naturopathy": "therapy-yoga", "Hydrotherapy": "therapies",
            "Reflexology": "therapies", "Speech & Language Therapy": "therapies", "Occupational Therapy": "therapies"}


def pathway_extra(slug, name, lang, sfx):
    """About this pathway + 4-phase care journey (behind Read more) + related therapies, from milife.adnora.in."""
    import json, os, html as H
    e = H.escape
    ref = json.load(open("treat_ref.json", encoding="utf-8"))
    r = ref.get(REF_SLUG.get(slug, slug))
    ar = json.load(open("i18n/treat_ar.json", encoding="utf-8")) if lang == "ar" and os.path.exists("i18n/treat_ar.json") else None
    if lang == "ar" and not ar:
        return ""
    k = 0 if lang == "en" else 1
    L = dict(about=("About this pathway", "عن هذا المسار"), journey=("How your pathway unfolds", "كيف يسير مسارك العلاجي"),
             more=("Read more", "اقرأ المزيد"), less=("Show less", "عرض أقل"), rel=("Related therapies & specialities", "علاجات وتخصصات ذات صلة"))
    t = {kk: v[k] for kk, v in L.items()}
    any_r = next(iter(ref.values()))
    phases = any_r["phases"] if k == 0 else ar["phases"]
    intro = ("Every Milife pathway follows a structured four-phase care journey managed by a dedicated lead consultant." if k == 0 else ar["phases_intro"])
    steps = "".join(f'<li><span class="dt-ph-n" dir="ltr">0{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>' for i, (a, b) in enumerate(phases))
    about = (r["about"] if k == 0 else ar["about"].get(REF_SLUG.get(slug, slug), "")) if r else ""
    close = ((r["close"] if k == 0 else ar["close_template"].replace("{name}", name)) if r else "")
    rel = ""
    if r and r["related"]:
        chips = "".join(f'<li><a href="{REL_LINK.get(x, "specialities")}{sfx}.html">{e(x if k == 0 else ar["related"].get(x, x))}</a></li>' for x in r["related"])
        rel = f'<div class="dt-rel"><p class="dt-rel-h">{t["rel"]}</p><ul class="th-chips">{chips}</ul></div>'
    about_html = f'<h2 class="ip-h">{t["about"]}</h2><p class="dt-about-p">{e(about)}</p>' if about else f'<h2 class="ip-h">{t["journey"]}</h2>'
    return f'''  <section class="ip-sec dt-path">
    <div class="wrap dt-path-in">
      {about_html}
      <details class="rm"><summary><span class="rm-more">{t["more"]}</span><span class="rm-less">{t["less"]}</span></summary>
        <div class="rm-body">{f'<h3 class="th-h">{t["journey"]}</h3>' if about else ""}<p>{e(intro)}</p><ol class="dt-phases">{steps}</ol>{f'<p class="dt-close">{e(close)}</p>' if close else ""}</div>
      </details>
      {rel}
    </div>
  </section>
'''


def detail_pages(src, lang):
    import html as H
    from urllib.parse import quote
    from pathways import P, L, CATS
    k = 0 if lang == "en" else 1
    t = L[lang]
    s = open(src, encoding="utf-8").read()
    home = "index.html" if lang == "en" else "ar.html"
    tpage = "treatments.html" if lang == "en" else "treatments-ar.html"
    suffix = "" if lang == "en" else "-ar"
    header0 = cut(s, "<header", "</header>")
    for anchor in ("doctors", "why", "how", "stories", "contact"):
        header0 = header0.replace(f'href="#{anchor}"', f'href="{home}#{anchor}"')
    header0 = header0.replace(f'<a href="{tpage}">', f'<a href="{tpage}" aria-current="page">')
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-detail"', 1)
    book = "book.html" if lang == "en" else "book-ar.html"
    e = H.escape

    for i, p in enumerate(P):
        self_f = f"treatment-{p['slug']}{suffix}.html"
        other_f = f"treatment-{p['slug']}{'' if lang == 'ar' else '-ar'}.html"
        other_home = "ar.html" if lang == "en" else "index.html"
        header = header0.replace(f'href="{other_home}"', f'href="{other_f}"')
        name, h1, feel = p["name"][k], p["h1"][k], p["feel"][k]
        cat = CATS[p["cat"]][k]
        seo = {"title": h1 + t["title_suffix"], "desc": feel[:155].rsplit(" ", 1)[0] + "…",
               "canonical": f"https://www.milifemedicity.com/{lang}/treatments/{p['slug']}",
               "alt_en": f"https://www.milifemedicity.com/en/treatments/{p['slug']}",
               "alt_ar": f"https://www.milifemedicity.com/ar/treatments/{p['slug']}"}
        head = page_head(s, seo)
        hello = (f"Hello Milife Medicity, I would like to ask about {name}." if lang == "en"
                 else f"مرحبًا ماي لايف مدسيتي، أرغب في الاستفسار عن {name}.")
        wa = "https://wa.me/919526360000?text=" + quote(hello)
        work = "".join(f'<li><span class="dt-n" dir="ltr">0{j + 1}</span><span>{e(w)}</span></li>' for j, w in enumerate(p["work"][k]))
        who = "".join(f"<li>{e(w)}</li>" for w in p["who"][k])
        others = [q for q in P if q["cat"] == p["cat"] and q["slug"] != p["slug"]][:3]
        if len(others) < 3:
            others += [q for q in P if q["slug"] != p["slug"] and q not in others][: 3 - len(others)]
        more = "".join(f'<a href="treatment-{q["slug"]}{suffix}.html"><span>{e(q["name"][k])}</span><svg aria-hidden="true"><use href="#i-arrow"/></svg></a>' for q in others)
        has_photo = p["slug"] not in NO_PHOTO
        photo_html = (f'<figure class="dt-photo reveal"><img src="images/tx-{p["slug"]}-1300.webp" srcset="images/tx-{p["slug"]}-700.webp 700w, images/tx-{p["slug"]}-1300.webp 1300w" sizes="(max-width: 900px) 100vw, 46vw" alt="{e(name)} at Milife Medicity" width="1300" height="975" fetchpriority="high" /></figure>') if has_photo else ""
        path_html = pathway_extra(p["slug"], name, lang, suffix)
        main = f'''  <section class="dt-hero" aria-labelledby="dt-title">
    <div class="wrap {"dt-hero-grid" if has_photo else "dt-hero-solo"}">
      <div>
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{home}">{t["home"]}</a><span aria-hidden="true">/</span><a href="{tpage}">{t["treatments"]}</a><span aria-hidden="true">/</span><span aria-current="page">{e(name)}</span></nav>
      <p class="dt-cat reveal">{e(cat)}</p>
      <h1 class="reveal" id="dt-title">{e(h1)}</h1>
      <p class="dt-feel reveal">{e(feel)}</p>
      <div class="dt-actions reveal">
        <a class="btn btn--forest" href="{book}"><svg><use href="#i-cal"/></svg>{t["book"]}</a>
        <a class="btn btn--line" href="{wa}" rel="noopener"><svg><use href="#i-wa"/></svg>{t["wa"]}</a>
      </div>
      </div>
      {photo_html}
    </div>
  </section>

  <section class="dt-body">
    <div class="wrap dt-grid">
      <div class="dt-block dt-work reveal">
        <h2>{t["work"]}</h2>
        <ol>{work}</ol>
      </div>
      <div class="dt-side">
        <div class="dt-block dt-who reveal">
          <h2>{t["who"]}</h2>
          <ul>{who}</ul>
        </div>
        <div class="dt-block dt-expect reveal">
          <h2>{t["expect"]}</h2>
          <p>{e(p["expect"][k])}</p>
          <p class="dt-note">{t["note"]}</p>
        </div>
      </div>
    </div>
  </section>

{path_html}
  <section class="dt-cta" aria-label="{t["book"]}">
    <div class="wrap dt-cta-in reveal">
      <p class="dt-cta-line">{e(p["cta"][k])}</p>
      <div class="dt-actions">
        <a class="btn btn--gold" href="{book}"><svg><use href="#i-cal"/></svg>{t["book"]}</a>
        <a class="btn btn--line-light" href="{wa}" rel="noopener"><svg><use href="#i-wa"/></svg>{t["wa"]}</a>
      </div>
    </div>
  </section>

  <nav class="dt-more" aria-label="{t["more"]}">
    <div class="wrap">
      <p class="dt-more-h">{t["more"]}</p>
      <div class="dt-more-list">{more}<a class="dt-more-all" href="{tpage}"><span>{t["all"]}</span><svg aria-hidden="true"><use href="#i-arrow"/></svg></a></div>
    </div>
  </nav>
'''
        page = head + body_open + header + '\n\n<main id="main">\n' + main + "</main>\n\n" + footer + "\n\n" + tail
        open(self_f, "w", encoding="utf-8").write(page)
    print(f"Wrote {len(P)} {lang} treatment pages")


def inner_pages(src, lang):
    import html as H
    import build_ar
    from pages import PAGES, CONTACT, LBL
    k = 0 if lang == "en" else 1
    t = LBL[lang]
    e = H.escape
    sfx = "" if lang == "en" else "-ar"
    s = open(src, encoding="utf-8").read()
    home = "index.html" if lang == "en" else "ar.html"
    book = "book.html" if lang == "en" else "book-ar.html"
    wa = "https://wa.me/919526360000"
    ar_text = dict(build_ar.TEXT)
    header0 = cut(s, "<header", "</header>")
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-inner"', 1)
    gsym = '<svg aria-hidden="true"><use href="#i-g"/></svg>'

    def cta_html(h, p):
        p_html = f"<p>{e(p)}</p>" if p else ""
        return f'''  <section class="ip-cta">
    <div class="wrap ip-cta-in reveal">
      <div><h2>{e(h)}</h2>{p_html}</div>
      <div class="dt-actions">
        <a class="btn btn--gold" href="{book}"><svg><use href="#i-cal"/></svg>{t["book"]}</a>
        <a class="btn btn--line-light" href="{wa}" rel="noopener"><svg><use href="#i-wa"/></svg>{t["wa"]}</a>
      </div>
    </div>
  </section>
'''

    def block(b):
        typ = b["type"]
        hh = f'<h2 class="ip-h">{e(b["h"][k])}</h2>' if b.get("h") else ""
        if typ == "stats":
            items = "".join(f'<li><b dir="ltr">{n}</b><span>{e(l[k])}</span></li>' for n, l in b["items"])
            return f'<section class="ip-sec"><div class="wrap"><ul class="ip-stats reveal">{items}</ul></div></section>'
        if typ == "split":
            if b.get("img"):
                f, alt = b["img"]
                return (f'<section class="ip-sec"><div class="wrap ip-split ip-split--img reveal"><figure class="dt-photo"><img src="images/{f}-700.webp" srcset="images/{f}-700.webp 700w, images/{f}-1300.webp 1300w" sizes="(max-width: 900px) 92vw, 44vw" alt="{e(alt[k])}" width="700" height="525" loading="lazy" decoding="async" /></figure>'
                        f'<div><h2 class="ip-h">{e(b["h"][k])}</h2><p class="ip-big">{e(b["p"][k])}</p></div></div></section>')
            return f'<section class="ip-sec"><div class="wrap ip-split reveal"><h2 class="ip-h">{e(b["h"][k])}</h2><p class="ip-big">{e(b["p"][k])}</p></div></section>'
        if typ == "cards":
            def card(it):
                a, c = it[0], it[1]
                img = (f'<span class="ip-card-img"><img src="images/{it[2]}-700.webp" srcset="images/{it[2]}-700.webp 700w, images/{it[2]}-1300.webp 1300w" '
                       f'sizes="(max-width: 640px) 92vw, 31vw" alt="{e(a[k])}" width="700" height="525" loading="lazy" decoding="async" /></span>') if len(it) > 2 else ""
                return f'<li{" class=\"has-img\"" if img else ""}>{img}<h3>{e(a[k])}</h3><p>{e(c[k])}</p></li>'
            items = "".join(card(it) for it in b["items"])
            return f'<section class="ip-sec"><div class="wrap">{hh}<ul class="ip-cards reveal">{items}</ul></div></section>'
        if typ == "checks":
            items = "".join(f"<li>{e(x[k])}</li>" for x in b["items"])
            return f'<section class="ip-sec"><div class="wrap">{hh}<ul class="ip-checks reveal">{items}</ul></div></section>'
        if typ == "tags":
            items = "".join(f"<li>{e(x[k])}</li>" for x in b["items"])
            return f'<section class="ip-sec"><div class="wrap">{hh}<ul class="ip-tags reveal">{items}</ul></div></section>'
        if typ == "steps":
            items = "".join(f'<li><span class="ip-n" dir="ltr">{i + 1}</span><div><h3>{e(a[k])}</h3><p>{e(c[k])}</p></div></li>' for i, (a, c) in enumerate(b["items"]))
            return f'<section class="ip-sec"><div class="wrap">{hh}<ol class="ip-steps reveal">{items}</ol></div></section>'
        if typ == "gallery":
            items = "".join(f'<figure class="ip-g"><img src="images/{f}-700.webp" srcset="images/{f}-700.webp 700w, images/{f}-1300.webp 1300w" sizes="(max-width: 640px) 92vw, (max-width: 1000px) 46vw, 31vw" alt="{e(c[k])}" width="700" height="525" loading="lazy" decoding="async" /><figcaption>{e(c[k])}</figcaption></figure>' for f, c in b["items"])
            return f'<section class="ip-sec"><div class="wrap">{hh}<div class="ip-gallery reveal">{items}</div></div></section>'
        if typ == "photostrip":
            fig = lambda f, a: f'<figure class="ay-ph"><img src="images/{f}-600.webp" srcset="images/{f}-600.webp 600w, images/{f}-1000.webp 1000w" sizes="(max-width: 640px) 72vw, 30vw" alt="{a}" width="600" height="450" loading="lazy" decoding="async" /></figure>'
            g1 = "".join(fig(f, e(b["alt"][k])) for f in b["items"])
            g2 = "".join(fig(f, "") for f in b["items"])
            return (f'<section class="ip-sec"><div class="wrap">{hh}</div><div class="rv-marquee ay-strip reveal"><div class="rv-track">'
                    f'<div class="rv-group">{g1}</div><div class="rv-group" aria-hidden="true">{g2}</div></div></div></section>')
        if typ == "mini":
            items = "".join(f'<li><b>{e(a[k])}</b><span>{e(c[k])}</span></li>' for a, c in b["items"])
            return f'<section class="ip-sec"><div class="wrap">{hh}<ul class="ip-mini reveal">{items}</ul><p class="ip-muted ip-note">{"Every Ayurveda treatment starts with a doctor\'s check-up." if k == 0 else "يبدأ كل علاج أيورفيدي بفحص الطبيب."}</p></div></section>'
        if typ == "tour360":
            import tour, json as J
            L = TOUR_LBL[lang]
            first = tour.SCENES[0]
            loc0 = tour.loc_of(first[1])
            groups = cats = ""
            iv = lambda key: 5 if key in tour.SIGN_FIXED else (4 if key in tour.AI_UPSCALED else 3)   # cache version of posters/thumbs (4 = AI-upscaled set)
            fv = lambda key: 4 if key in tour.SIGN_FIXED else 3 if key in tour.AI_UPSCALED else (2 if lowres(key) else 0)   # cache version of the cube faces
            def lowres(key, _c={}):
                if key not in _c:
                    from PIL import Image
                    with Image.open(f"images/360/{key}/f.jpg") as im: _c[key] = im.size[0] < 1500   # originals were 512 px (enlarged + sharpened); full-res faces are 2048
                return _c[key]
            gnum = {}
            for g, gloc, gl in tour.GROUPS:
                if g == "walk": continue   # reached only by in-scene arrows, never listed
                gnum[gloc] = gnum.get(gloc, 0) + 1
                sc = [(key, lab) for key, gg, lab in tour.SCENES if gg == g]
                items = "".join(f'<li><button type="button" class="vt-th" data-scene="{key}" data-now="{L["now"]}" aria-pressed="{'true' if key == first[0] else 'false'}">'
                                f'<span class="vt-th-img"><img src="images/360/{key}/t-480.webp?v={iv(key)}" srcset="images/360/{key}/t-480.webp?v={iv(key)} 480w, images/360/{key}/t-720.webp?v={iv(key)} 720w, images/360/{key}/t.webp?v={iv(key)} 960w" sizes="(max-width: 640px) 66vw, 300px" alt="" width="960" height="720" loading="lazy" decoding="async" /></span><span class="vt-th-t">{e(lab[k])}</span></button></li>'
                                for key, lab in sc)
                first_g = gnum[gloc] == 1
                groups += (f'<div class="vt-group" data-loc="{gloc}" data-g="{g}"{"" if gloc == loc0 and first_g else " hidden"}>'
                           f'<h2 class="vt-gh sr-only">{e(gl[k])}</h2><ul class="vt-list">{items}</ul></div>')
                cats += (f'<button type="button" class="vt-cat" data-loc="{gloc}" data-g="{g}" aria-pressed="{'true' if gloc == loc0 and first_g else 'false'}"'
                         f'{"" if gloc == loc0 else " hidden"}>{e(gl[k])}</button>')
            locs = "".join(f'<button type="button" class="vt-loc" data-loc="{l}" aria-pressed="{'true' if l == loc0 else 'false'}"><span class="vt-loc-n">{e(ll[k])}</span></button>'
                           for l, ll in tour.LOCATIONS)
            locnames = J.dumps({l: ll[k] for l, ll in tour.LOCATIONS}, ensure_ascii=False)
            data = J.dumps([[key, lab[k], tour.PITCH.get(key, 0), int(os.path.isdir(f"images/360/{key}/vr")), tour.YAW.get(key, 0), tour.loc_of(gg), [list(x) for x in tour.LINKS.get(key, [])], int(lowres(key)), fv(key)]
                            for key, gg, lab in tour.SCENES], ensure_ascii=False)
            ic = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
            n0 = sum(1 for _, gg, _ in tour.SCENES if tour.loc_of(gg) == loc0 and gg != "walk")
            intro = (f'<div class="vt-intro">{b.get("crumb", "")}<p class="vt-kicker">{L["kicker"]}</p>'
                     f'<h1 id="ip-title">{e(b["h1"])}</h1><p class="vt-lede">{e(b["lede"])}</p>'
                     f'<button type="button" class="vt-start" id="vtStart"><span class="vt-start-i">{ic('<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="9" ry="3.6"/><path d="M12 3v18"/>')}</span><span>{L["start"]}</span></button><button type="button" class="vt-vr2" id="vtVR2" hidden>{L["vr"]}</button></div>') if b.get("h1") else \
                    f'<div class="vt-intro"><button type="button" class="vt-start" id="vtStart"><span class="vt-start-i">{ic('<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="9" ry="3.6"/><path d="M12 3v18"/>')}</span><span>{L["start"]}</span></button></div>'
            return f'''<section class="ip-sec vt vt--lux vt--cine" aria-labelledby="ip-title">
    <div class="vt-stage" id="vtStage" data-go="{L["go"]}">
      <div class="vt-viewer" id="vtViewer" dir="ltr">
        <picture><source media="(orientation: portrait)" srcset="images/360/{first[0]}/poster-m.webp?v={iv(first[0])}" /><img class="vt-poster" src="images/360/{first[0]}/poster.webp?v={iv(first[0])}"{"" if lowres(first[0]) else f' srcset="images/360/{first[0]}/poster.webp?v={iv(first[0])} 1600w, images/360/{first[0]}/poster-2x.webp?v={iv(first[0])} 2880w" sizes="100vw"'} alt="{e(first[2][k])}" width="1600" height="900" fetchpriority="high" /></picture>
        <div class="vt-pano" id="vtPano"></div>
      </div>
      <div class="vt-ui">
        <div class="vt-top"><div class="vt-locs" role="group" aria-label="{L["campus"]}">{locs}</div></div>
        <div class="wrap vt-ui-in">
          {intro}
          <div class="vt-bar">
            <p class="vt-now"><small><span id="vtLoc">{e(dict(tour.LOCATIONS)[loc0][k])}</span><span class="vt-dot" aria-hidden="true"></span><span class="vt-idx" id="vtIdx" dir="ltr">01 / {n0:02d}</span></small><b id="vtName">{e(first[2][k])}</b></p>
            <div class="vt-ctrl">
              <button type="button" class="vt-btn vt-nav" id="vtPrev" aria-label="{L["prev"]}">{ic('<path d="m15 6-6 6 6 6"/>')}</button>
              <button type="button" class="vt-btn vt-nav" id="vtNext" aria-label="{L["next"]}">{ic('<path d="m9 6 6 6-6 6"/>')}</button>
              <span class="vt-sep" aria-hidden="true"></span><button type="button" class="vt-btn vt-only-live vt-zoom" id="vtOut" aria-label="{L["out"]}">{ic('<path d="M5 12h14"/>')}</button>
              <button type="button" class="vt-btn vt-only-live vt-zoom" id="vtIn" aria-label="{L["in"]}">{ic('<path d="M12 5v14M5 12h14"/>')}</button>
              <button type="button" class="vt-btn" id="vtGyro" aria-pressed="false" aria-label="{L["gyro"]}" hidden>{ic('<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/>')}</button>
              <button type="button" class="vt-btn vt-btn--vr" id="vtVR" data-all="{L["vr_all"]}" data-exit="{L["vr_exit"]}" data-close="{L["vr_close"]}" data-loading="{L["vr_loading"]}" data-rotate="{L["vr_rotate"]}" data-put="{L["vr_put"]}" aria-label="{L["vr"]}" hidden>{ic('<path d="M3 8.5A2.5 2.5 0 0 1 5.5 6h13A2.5 2.5 0 0 1 21 8.5v6a2.5 2.5 0 0 1-2.5 2.5h-3.2l-1.9-2.6a1.7 1.7 0 0 0-2.8 0L8.7 17H5.5A2.5 2.5 0 0 1 3 14.5z"/><circle cx="8" cy="11.5" r="1.6"/><circle cx="16" cy="11.5" r="1.6"/>')}<span class="vt-vr-l">{L["vr"]}</span><span class="vt-vr-s" aria-hidden="true">VR</span></button>
              <button type="button" class="vt-btn" id="vtFull" aria-pressed="false" aria-label="{L["full"]}">{ic('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>')}</button>
            </div>
          </div>
        </div>
        <p class="vt-hint" role="status">{L["hint"]}</p>
      </div>
    </div>
    <div class="wrap vt-places">
      <div class="vt-places-h"><p class="vt-kicker">{L["explore_k"]}</p><h2>{L["explore"]}</h2></div>
      <div class="vt-cats-row">
        <div class="vt-cats" role="group" aria-label="{L["places_l"]}">{cats}</div>
        <div class="vt-sc"><button type="button" class="vt-btn vt-sc-b" data-d="-1" aria-label="{L["prev"]}">{ic('<path d="m15 6-6 6 6 6"/>')}</button><button type="button" class="vt-btn vt-sc-b" data-d="1" aria-label="{L["next"]}">{ic('<path d="m9 6 6 6-6 6"/>')}</button></div>
      </div>
      <div class="vt-groups">{groups}</div>
    </div>
  <script type="application/json" id="vtData">{data}</script>
  <script type="application/json" id="vtLocs">{locnames}</script>
  <link rel="stylesheet" href="vendor/pannellum/pannellum.css" />
  <script defer src="vendor/pannellum/pannellum.js"></script>
  <script defer src="tour.js"></script>
</section>'''
        if typ == "tourteaser":
            import tour
            L = TOUR_LBL[lang]
            tour_f = "virtual-tour.html" if lang == "en" else "virtual-tour-ar.html"
            key = tour.SCENES[0][0]; tv = 5 if key in tour.SIGN_FIXED else (4 if key in tour.AI_UPSCALED else 3)
            return (f'<section class="ip-sec"><div class="wrap"><a class="vt-teaser reveal" href="{tour_f}">'
                    f'<img src="images/360/{key}/poster.webp?v={tv}" srcset="images/360/{key}/poster.webp?v={tv} 1600w, images/360/{key}/poster-2x.webp?v={tv} 2880w" sizes="(min-width: 1200px) 1160px, 100vw" alt="" width="1600" height="900" loading="lazy" decoding="async" />'
                    f'<span class="vt-teaser-in"><small>360°</small><b>{L["teaser"]}</b><span class="vt-teaser-go">{L["open"]}<svg><use href="#i-arrow"/></svg></span></span></a></div></section>')
        if typ == "campusgallery":
            import gallery_data as G
            camps = [c for c in G.CAMPUSES if any(x["c"] == c[0] for x in G.PHOTOS)]
            tour_f = "virtual-tour.html" if lang == "en" else "virtual-tour-ar.html"
            cbtn = "".join(f'<button type="button" class="gx-camp-b" data-c="{cid}" aria-pressed="{"true" if i == 0 else "false"}">{e(nm[k])}</button>'
                           for i, (cid, nm) in enumerate(camps))
            kbtn = "".join(f'<button type="button" class="gx-cat" data-k="{kid}" aria-pressed="{"true" if kid == "all" else "false"}">{e(nm[k])}</button>'
                           for kid, nm in G.CATS)
            def item(x):
                f, cap = x["f"], x["cap"][k]
                return (f'<a class="lb-item gx-it" data-c="{x["c"]}" data-k="{x["k"]}" href="images/gal/{f}-2000.webp" data-cap="{e(cap)}">'
                        f'<img src="images/gal/{f}-640.webp" srcset="images/gal/{f}-640.webp 640w, images/gal/{f}-1200.webp 1200w, images/gal/{f}-2000.webp 2000w" '
                        f'sizes="(max-width: 640px) 46vw, (max-width: 1000px) 46vw, 31vw" alt="{e(cap)}" width="640" height="480" loading="lazy" decoding="async" />'
                        f'<span>{e(cap)}</span></a>')
            items = "".join(item(x) for x in G.PHOTOS)
            lbl = G.LBL
            return (f'<section class="ip-sec gx"><div class="wrap">{hh}'
                    f'<div class="gx-bar"><div class="gx-camps" role="group" aria-label="{e(lbl["campus"][k])}">{cbtn}</div>'
                    f'<div class="gx-cats" role="group" aria-label="{e(lbl["show"][k])}">{kbtn}</div></div>'
                    f'<div class="gx-grid">{items}</div>'
                    f'<p class="gx-360"><a href="{tour_f}" data-tour="{e(lbl["tour"][k])}">{e(lbl["tour"][k].replace("%s", camps[0][1][k]))}</a></p>'
                    f'</div></section>')
        if typ == "lightbox":
            items = "".join(f'<a class="lb-item" href="images/{lg}.webp" data-cap="{e(c[k])}"><img src="images/{sm}.webp" alt="{e(c[k])}" width="700" height="525" loading="lazy" decoding="async" /><span>{e(c[k])}</span></a>' for sm, lg, c in b["items"])
            return f'<section class="ip-sec"><div class="wrap">{hh}<div class="lb-grid reveal">{items}</div></div></section>'
        if typ == "rooms":
            rows = "".join(f'<tr><th scope="row">{e(a[k])}</th><td>{e(c[k])}</td><td>{e(d[k])}</td></tr>' for a, c, d in b["items"])
            return (f'<section class="ip-sec"><div class="wrap">{hh}<div class="ip-table reveal"><table><thead><tr><th scope="col">{t["room"]}</th>'
                    f'<th scope="col">{t["inside"]}</th><th scope="col">{t["good"]}</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>')
        if typ == "campuses":
            g = cut(s, '<div class="campus-grid campus-grid--3">', "</figure>\n      </div>")
            return f'<section class="band band--forest campuses ip-campuses"><div class="wrap"><h2 class="ip-h">{t["campuses"]}</h2>{g}</div></section>'
        if typ == "doctors":
            g = cut(s, '<ul class="doc-grid">', "</ul>")
            return f'<section class="ip-sec"><div class="wrap">{g}</div></section>'
        if typ == "reviews":
            figs = re.findall(r'<figure class="rv">.*?</figure>', cut(s, '<div class="rv-group">', "</div>\n        <div class=\"rv-group\""), flags=re.S)
            rating = (f'<a class="ip-rating reveal" href="https://maps.app.goo.gl/PLM1qGicKzAZytnm6" rel="noopener"><span class="rating-g">{gsym}</span>'
                      f'<b dir="ltr">4.5</b><span class="ip-stars" aria-hidden="true">★★★★<span class="star-half">★</span></span><small>{t["rating"]}</small></a>')
            def strip(items, rev):
                hidden = [re.sub(r'alt="[^"]*"', 'alt=""', f) for f in items]
                cls = "rv-marquee ip-marquee" + (" is-rev" if rev else "")
                return (f'<div class="{cls}"><div class="rv-track"><div class="rv-group">{"".join(items)}</div>'
                        f'<div class="rv-group" aria-hidden="true">{"".join(hidden)}</div></div></div>')
            row2 = figs[3:] + figs[:3]
            return (f'<section class="ip-sec ip-sec--stories"><div class="wrap">{rating}</div>'
                    f'<div class="ip-strips reveal">{strip(figs, False)}{strip(row2[::-1], True)}</div></section>')
        if typ == "faq":
            items = "".join(f'<details class="ip-q"><summary>{e(q[k])}<span class="ip-q-ic" aria-hidden="true"></span></summary><p>{e(a[k])}</p></details>' for q, a in b["items"])
            return f'<section class="ip-sec"><div class="wrap"><div class="ip-faq reveal">{items}</div></div></section>'
        if typ == "contact":
            C = CONTACT
            ph = lambda n: f'<a href="tel:{n.replace(" ", "")}"><bdi dir="ltr">{n}</bdi></a>'
            return f'''<section class="ip-sec"><div class="wrap ip-contact reveal">
      <a class="ip-c ip-c--wa" href="{wa}" rel="noopener"><span class="ip-c-ic"><svg><use href="#i-wa"/></svg></span><small>{C["wa"][k]}</small><b><bdi dir="ltr">+91 9526 360 000</bdi></b></a>
      <div class="ip-c"><span class="ip-c-ic"><svg><use href="#i-phone"/></svg></span><small>{C["call"][k]}</small><b>{ph("+91 9526 360 000")}</b><span class="ip-c-more">{ph("+91 9847 111 378")} · {ph("+91 8129 87 1761")}</span></div>
      <div class="ip-c"><span class="ip-c-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/></svg></span><small>{C["email"][k]}</small><b><a href="mailto:care@milifemedicity.com">care@milifemedicity.com</a></b><span class="ip-c-more"><a href="mailto:info@milifemedicity.com">info@milifemedicity.com</a></span></div>
    </div>
    <div class="wrap"><p class="ip-hours reveal">{e(C["hours"][k])}</p></div>
    <div class="wrap ip-visit reveal"><h2 class="ip-h">{C["visit"][k]}</h2><p class="ip-big">{e(C["addr"][k])}</p><p class="ip-muted">{e(C["airport"][k])}</p>
      <a class="campus-map ip-map" href="https://maps.app.goo.gl/tFrNhu9sHwB9RAxRA" rel="noopener">{C["map"][k]}<svg><use href="#i-arrow"/></svg></a></div></section>'''
        return ""

    for pg in PAGES:
        self_f = f'{pg["slug"]}{sfx}.html'
        other_f = f'{pg["slug"]}{"-ar" if lang == "en" else ""}.html'
        other_home = "ar.html" if lang == "en" else "index.html"
        header = header0.replace(f'href="{other_home}"', f'href="{other_f}"', 1) if f'class="ls-opt" href="{other_home}"' in header0 else header0
        header = header.replace(f'class="ls-opt" href="{other_home}"', f'class="ls-opt" href="{other_f}"')
        header = header.replace(f'<a href="{self_f}">', f'<a href="{self_f}" aria-current="page">')
        seo = {"title": pg["title"][k], "desc": pg["lede"][k][:155],
               "canonical": f'https://www.milifemedicity.com/{lang}/{pg["slug"]}',
               "alt_en": f'https://www.milifemedicity.com/en/{pg["slug"]}', "alt_ar": f'https://www.milifemedicity.com/ar/{pg["slug"]}'}
        head = page_head(s, seo)
        ph = pg.get("photo")
        photo_html = (f'<figure class="dt-photo reveal"><img src="images/{ph[0]}-1300.webp" srcset="images/{ph[0]}-700.webp 700w, images/{ph[0]}-1300.webp 1300w" sizes="(max-width: 900px) 100vw, 46vw" alt="{e(ph[1][k])}" width="1300" height="975" fetchpriority="high" /></figure>') if ph else ""
        hero = f'''  <section class="ip-hero{' ip-hero--photo' if ph else ''}" aria-labelledby="ip-title">
    <div class="wrap{' dt-hero-grid' if ph else ''}"><div>
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{home}">{t["home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{e(pg["nav"][k])}</span></nav>
      <h1 class="reveal" id="ip-title">{e(pg["h1"][k])}</h1>
      <p class="ip-lede reveal">{e(pg["lede"][k])}</p>
    </div>{photo_html}</div>
  </section>
'''
        if pg.get("immersive"):
            hero = ""
            for bl in pg["blocks"]:
                bl.update(h1=pg["h1"][k], lede=pg.get("short", pg["lede"])[k], crumb=f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">{t["home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{e(pg["nav"][k])}</span></nav>')
        body = "\n".join(block(b) for b in pg["blocks"])
        cta = cta_html(pg["cta"][0][k], pg["cta"][1][k] if pg["cta"][1] else None) if pg["cta"] else ""
        page = head + body_open + header + '\n\n<main id="main">\n' + hero + body + "\n" + cta + "</main>\n\n" + footer + "\n\n" + tail
        open(self_f, "w", encoding="utf-8").write(page)
    print(f"Wrote {len(PAGES)} {lang} inner pages")


TOUR_LBL = {
    "en": dict(start="Begin the tour", kicker="360° virtual tour", now="Now viewing", prev="Previous view", next="Next view", out="Zoom out", **{"in": "Zoom in"},
               gyro="Look around by moving your phone", full="Full screen",
               hint="Drag to look around, and follow the arrows to walk through.", places="places", places_l="Places", campus="Choose a campus", explore="Explore every space", explore_k="All places", go="Go to",
               teaser="Walk through Milife in 360°", open="Start the virtual tour",
               vr="Enter VR", vr_all="All places", vr_exit="Exit VR", vr_close="Close", vr_loading="Loading…",
               vr_rotate="Turn your phone sideways to use a VR viewer", vr_put="Place your phone in your VR viewer. Look at a button for a moment, or tap, to choose it."),
    "ar": dict(start="ابدأ الجولة", kicker="جولة افتراضية 360°", now="تشاهد الآن", prev="المنظر السابق", next="المنظر التالي", out="تصغير", **{"in": "تكبير"},
               gyro="انظر حولك بتحريك هاتفك", full="ملء الشاشة",
               hint="اسحب للنظر حولك، واتبع الأسهم للتجوّل في المكان.", places="مكانًا", places_l="الأماكن", campus="اختر الحرم", explore="استكشف كل الأماكن", explore_k="كل الأماكن", go="انتقل إلى",
               teaser="تجوّل في ماي لايف بزاوية 360°", open="ابدأ الجولة الافتراضية",
               vr="الواقع الافتراضي", vr_all="كل الأماكن", vr_exit="خروج", vr_close="إغلاق", vr_loading="جارٍ التحميل…",
               vr_rotate="أدر هاتفك أفقيًا لاستخدام نظارة الواقع الافتراضي", vr_put="ضع هاتفك في نظارة الواقع الافتراضي. انظر إلى الزر لحظة، أو اضغط، لاختياره."),
}


LEGAL = [("privacy", "Privacy Policy", "سياسة الخصوصية"), ("refund", "Refund Policy", "سياسة الاسترداد"),
         ("cancellation", "Cancellation Policy", "سياسة الإلغاء"), ("pricing", "Pricing", "الأسعار"),
         ("terms", "Terms & Conditions", "الشروط والأحكام")]


def legal_pages(src, lang):
    import html as H, json
    e = H.escape
    pol = json.load(open("legal.json", encoding="utf-8"))
    import os
    pol_ar = json.load(open("i18n/legal_ar.json", encoding="utf-8")) if lang == "ar" and os.path.exists("i18n/legal_ar.json") else {}
    KV_AR = {"Email": "البريد الإلكتروني", "Phone / WhatsApp": "الهاتف / واتساب", "Phone": "الهاتف", "Website": "الموقع الإلكتروني",
             "Address": "العنوان", "Organisation": "الجهة", "Location": "الموقع", "Consultation form": "نموذج الاستشارة"}
    s = open(src, encoding="utf-8").read()
    sfx = "" if lang == "en" else "-ar"
    home = "index.html" if lang == "en" else "ar.html"
    contact = f"contact{sfx}.html"
    header0 = cut(s, "<header", "</header>")
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-legal"', 1)
    names = {k: (en, ar) for k, en, ar in LEGAL}
    by_title = {en: k for k, en, ar in LEGAL}
    for slug, en, ar in LEGAL:
        d = pol[slug]
        da = pol_ar.get(slug)
        if da and len(da["body"]) != len(d["body"]): da = None
        NUM = (lambda t: re.sub(r"^(\d+(?:\.\d+)*\.?)\s", r'<bdi dir="ltr">\1</bdi> ', t)) if da else (lambda t: t)
        tr = (lambda i, x: da["body"][i].replace("+91 98765 43210", "+91 9526 360 000")) if da else (lambda i, x: x)
        self_f, other_f = f"{slug}{sfx}.html", f"{slug}{'-ar' if lang == 'en' else ''}.html"
        other_home = "ar.html" if lang == "en" else "index.html"
        header = header0.replace(f'class="ls-opt" href="{other_home}"', f'class="ls-opt" href="{other_f}"')
        out, in_list, toc = [], False, []
        lines = d["body"]
        for i, raw in enumerate(lines):
            line = raw.replace("+91 98765 43210", "+91 9526 360 000")
            if re.match(r"^\d+\. ", line):
                if in_list: out.append("</ul>"); in_list = False
                n = len(toc) + 1; toc.append(tr(i, line))
                out.append(f'<h2 id="s{n}">{NUM(e(tr(i, line)))}</h2>'); continue
            if re.match(r"^\d+\.\d+ ", line):
                if in_list: out.append("</ul>"); in_list = False
                out.append(f"<h3>{NUM(e(tr(i, line)))}</h3>"); continue
            if line in by_title and line != en:
                if not in_list: out.append('<ul class="lg-links">'); in_list = True
                out.append(f'<li><a href="{by_title[line]}{sfx}.html">{e(line if not da else names[by_title[line]][1])}</a></li>'); continue
            prev = lines[i - 1] if i else ""
            para_start = ("Full cancellation", "Refund processing", "Please share", "Submitting", "If you", "Items not listed", "Cancellation and refund",
                          "To make a request", "After you submit", "Related information", "For a personalised", "We may suspend", "Our team may", "Full card numbers")
            after_h3 = bool(re.match(r"^\d+\.\d+ ", prev)) or (in_list and bool(re.match(r"^\d+\.\d+ ", lines[max(0, i - 2)])))
            is_item = (prev.endswith(":") or in_list or after_h3) and not line.startswith(para_start) and len(line) < 230 and not line.endswith(":") and not re.match(r"^(Email|Phone|Website|Address|Organisation|Location|Consultation form)", line)
            if is_item:
                if not in_list: out.append("<ul>"); in_list = True
                out.append(f"<li>{e(tr(i, line))}</li>"); continue
            if in_list: out.append("</ul>"); in_list = False
            m = re.match(r"^(Email|Phone / WhatsApp|Phone|Website|Address|Organisation|Location|Consultation form): (.*)$", line)
            if m:
                k2, v = m.groups()
                if da and k2 in ("Address", "Organisation", "Location") and ": " in tr(i, line): v = tr(i, line).split(": ", 1)[1]
                if k2 == "Email": v = f'<a href="mailto:{v}">{e(v)}</a>'
                elif k2.startswith("Phone"): v = f'<a href="tel:+919526360000"><bdi dir="ltr">{e(v)}</bdi></a>'
                elif v == "Contact Us": v = f'<a href="{contact}">{"Contact Us" if not da else "تواصل معنا"}</a>'
                else: v = e(v)
                out.append(f'<p class="lg-kv"><b>{e(k2 if not da else KV_AR[k2])}</b><span>{v}</span></p>'); continue
            out.append(f"<p>{e(tr(i, line))}</p>")
        if in_list: out.append("</ul>")
        toc_html = "".join(f'<li><a href="#s{i + 1}">{NUM(e(t))}</a></li>' for i, t in enumerate(toc))
        title = en if lang == "en" else ar
        note = "" if (lang == "en" or da) else '<p class="lg-note" lang="ar" dir="rtl">هذه الوثيقة القانونية متاحة باللغة الإنجليزية، وهي النسخة المعتمدة. للاستفسار باللغة العربية، تواصل معنا عبر واتساب.</p>'
        other = "".join(f'<a href="{k}{sfx}.html"{" aria-current=\"page\"" if k == slug else ""}>{e(names[k][0] if lang == "en" else names[k][1])}</a>' for k, *_ in LEGAL)
        seo = {"title": f"{en} | Milife Medicity" if lang == "en" else f"{ar} | ماي لايف مدسيتي", "desc": (da or d)["lede"][:155],
               "canonical": f"https://www.milifemedicity.com/{lang}/{slug}", "alt_en": f"https://www.milifemedicity.com/en/{slug}", "alt_ar": f"https://www.milifemedicity.com/ar/{slug}"}
        head = page_head(s, seo)
        upd = ("Last updated · " if lang == "en" else "آخر تحديث · ") + (f'<bdi dir="ltr">{e(d["updated"])}</bdi>' if not da else e(da["updated"]))
        main = f'''  <section class="ip-hero" aria-labelledby="ip-title">
    <div class="wrap">
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{home}">{"Home" if lang == "en" else "الرئيسية"}</a><span aria-hidden="true">/</span><span aria-current="page">{e(title)}</span></nav>
      <h1 class="reveal" id="ip-title">{e(title)}</h1>
      <p class="ip-lede reveal">{e(d["lede"]) if lang == "en" else (e(da["lede"]) if da else "")}</p>
      <p class="lg-upd reveal">{upd}</p>
      <nav class="lg-tabs reveal" aria-label="Policies">{other}</nav>
    </div>
  </section>
  <section class="ip-sec lg-sec">
    <div class="wrap lg-grid">
      <aside class="lg-toc"><p>{"On this page" if lang == "en" else "في هذه الصفحة"}</p><ol>{toc_html}</ol></aside>
      <article class="lg-body" {'lang="ar" dir="rtl"' if da else 'lang="en" dir="ltr"'}>{note}{"".join(out)}</article>
    </div>
  </section>
'''
        page = head + body_open + header + '\n\n<main id="main">\n' + main + "</main>\n\n" + footer + "\n\n" + tail
        open(self_f, "w", encoding="utf-8").write(page)
    print(f"Wrote {len(LEGAL)} {lang} legal pages")


BLOG_CATS = {"Recovery Guides": "دليل التعافي", "Neuro Rehab": "تأهيل الأعصاب", "Choosing Care": "اختيار الرعاية",
             "Therapies & Mobility": "العلاجات والحركة", "Pediatric Care": "رعاية الأطفال"}
BLOG_IMG = {"Recovery Guides": ["sp-hero", "tx-ortho-neuro-rehabilitation", "tx-post-surgery-recovery", "tx-multiple-sclerosis-rehabilitation"],
            "Neuro Rehab": ["tx-stroke-recovery", "tx-spinal-cord-injury-rehabilitation", "tx-brain-injury-rehabilitation", "tx-paralysis-rehabilitation"],
            "Choosing Care": ["about-hero", "stay-walkway", "stay-room", "gcc-guest", "about-courtyard", "stay-pool", "stay-lounge", "stay-veranda"],
            "Therapies & Mobility": ["tx-panchakarma", "tx-rejuvenation-lifestyle-programs", "tx-physiotherapy", "tx-pain-management", "tx-sports-injury-rehabilitation"],
            "Pediatric Care": ["tx-cerebral-palsy-rehabilitation", "tx-autism-rehabilitation-support"]}


def blog_pages(src, lang):
    import html as H, json
    e = H.escape
    posts = json.load(open("blog.json", encoding="utf-8"))
    import os
    MONTHS = dict(January="يناير", February="فبراير", March="مارس", April="أبريل", May="مايو", June="يونيو", July="يوليو",
                  August="أغسطس", September="سبتمبر", October="أكتوبر", November="نوفمبر", December="ديسمبر")
    import blog_clean
    for p_ in posts:
        p_["title"] = blog_clean.clean_title(p_["title"]); p_["html"] = blog_clean.drop_title_repeat(blog_clean.clean(p_["html"]), p_["title"])
    for p_ in posts:
        f_ = f'i18n/blog_ar/{p_["slug"]}.json'
        p_["ar"] = json.load(open(f_, encoding="utf-8")) if lang == "ar" and os.path.exists(f_) else None
    TT = lambda p_: p_["ar"]["title"] if p_["ar"] else p_["title"]
    HL = lambda p_: 'lang="ar" dir="rtl"' if p_["ar"] or lang == "en" and False else ('lang="en" dir="ltr"' if lang == "ar" else "")
    DATE = lambda p_: (" ".join(MONTHS.get(w, w) for w in p_["date"].split()) if p_["ar"] else p_["date"])
    s = open(src, encoding="utf-8").read()
    sfx = "" if lang == "en" else "-ar"
    home = "index.html" if lang == "en" else "ar.html"
    book = f"book{sfx}.html"
    header0 = cut(s, "<header", "</header>")
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]
    other_home = "ar.html" if lang == "en" else "index.html"
    T = dict(home="Home" if lang == "en" else "الرئيسية", blog="Blog" if lang == "en" else "المدونة",
             h1="Health guides from our doctors" if lang == "en" else "أدلة صحية من أطبائنا",
             lede=("Simple answers to the questions families ask us about recovery, Ayurveda and treatment in Kerala." if lang == "en"
                   else "إجابات بسيطة على أسئلة العائلات حول التعافي والأيورفيدا والعلاج في كيرالا."),
             all="All" if lang == "en" else "الكل", mins="min read" if lang == "en" else "دقائق قراءة",
             read="Read article" if lang == "en" else "اقرأ المقال",
             note="" if (lang == "en" or all(p_["ar"] for p_ in posts)) else '<p class="lg-note" lang="ar" dir="rtl">بعض مقالات المدونة متاحة حاليًا باللغة الإنجليزية.</p>',
             box_h="Have a question about your own case?" if lang == "en" else "لديك سؤال عن حالتك؟",
             box_p="Send us your report on WhatsApp and a doctor will reply." if lang == "en" else "أرسل لنا تقريرك عبر واتساب وسيرد عليك طبيب.",
             wa="WhatsApp Us" if lang == "en" else "راسلنا على واتساب", book="Book a Consultation" if lang == "en" else "احجز استشارة",
             more="More articles" if lang == "en" else "مقالات أخرى")
    counters = {}
    for p_ in posts:
        pool = BLOG_IMG[p_["cat"]]; i = counters.get(p_["cat"], 0); counters[p_["cat"]] = i + 1
        p_["img"] = pool[i % len(pool)]
    def img_tag(f, alt, sizes, eager=False):
        lazy = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
        return f'<img src="images/{f}-700.webp" srcset="images/{f}-700.webp 700w, images/{f}-1300.webp 1300w" sizes="{sizes}" alt="{e(alt)}" width="700" height="525" {lazy} />'
    catname = lambda c: c if lang == "en" else BLOG_CATS[c]

    # ---- index
    idx_self, idx_other = f"blog{sfx}.html", f"blog{'-ar' if lang == 'en' else ''}.html"
    header = header0.replace(f'class="ls-opt" href="{other_home}"', f'class="ls-opt" href="{idx_other}"')
    cats = list(dict.fromkeys(p_["cat"] for p_ in posts))
    chips = f'<button type="button" class="chip" aria-pressed="true" data-bf="all">{T["all"]}</button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-bf="{e(c)}">{e(catname(c))}</button>' for c in cats)
    feat, rest = posts[0], posts[1:]
    def card(p_, big=False):
        return (f'<article class="bl-card{" bl-card--big" if big else ""}" data-cat="{e(p_["cat"])}"><a href="blog-{p_["slug"]}{sfx}.html">'
                f'<span class="bl-img">{img_tag(p_["img"], TT(p_), "(max-width: 640px) 92vw, (max-width: 1000px) 46vw, 31vw")}</span>'
                f'<span class="bl-meta"><b>{e(catname(p_["cat"]))}</b> · <bdi dir="ltr">{p_["mins"]}</bdi> {T["mins"]}</span>'
                f'<h2 {HL(p_)}>{e(TT(p_))}</h2><span class="bl-go">{T["read"]}<svg aria-hidden="true"><use href="#i-arrow"/></svg></span></a></article>')
    seo = {"title": "Blog | Health Guides | Milife Medicity" if lang == "en" else "المدونة | ماي لايف مدسيتي", "desc": T["lede"][:155],
           "canonical": f"https://www.milifemedicity.com/{lang}/blog", "alt_en": "https://www.milifemedicity.com/en/blog", "alt_ar": "https://www.milifemedicity.com/ar/blog"}
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-blog"', 1)
    main = f'''  <section class="ip-hero" aria-labelledby="ip-title">
    <div class="wrap">
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{home}">{T["home"]}</a><span aria-hidden="true">/</span><span aria-current="page">{T["blog"]}</span></nav>
      <h1 class="reveal" id="ip-title">{T["h1"]}</h1>
      <p class="ip-lede reveal">{T["lede"]}</p>
    </div>
  </section>
  <section class="ip-sec bl-sec">
    <div class="wrap">
      {T["note"]}
      <div class="path-filter bl-filter reveal" role="group">{chips}</div>
      <div class="bl-grid reveal">{card(feat, True)}{"".join(card(x) for x in rest)}</div>
    </div>
  </section>
'''
    open(idx_self, "w", encoding="utf-8").write(page_head(s, seo) + body_open + header + '\n\n<main id="main">\n' + main + "</main>\n\n" + footer + "\n\n" + tail)

    # ---- articles
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-article"', 1)
    for n, p_ in enumerate(posts):
        self_f, other_f = f'blog-{p_["slug"]}{sfx}.html', f'blog-{p_["slug"]}{"-ar" if lang == "en" else ""}.html'
        header = header0.replace(f'class="ls-opt" href="{other_home}"', f'class="ls-opt" href="{other_f}"')
        rel = [x for x in posts if x["cat"] == p_["cat"] and x is not p_][:3]
        if len(rel) < 3: rel += [x for x in posts if x is not p_ and x not in rel][: 3 - len(rel)]
        body_html = p_["ar"]["html"] if p_["ar"] else p_["html"]
        if p_["ar"]:  # isolate Latin runs so brackets/punctuation sit correctly in RTL
            body_html = re.sub(r"(?<=>)([^<]+)", lambda m: re.sub(r"\(([A-Za-z][^()<>]*)\)", r'(<bdi dir="ltr">\1</bdi>)', m.group(1)), body_html)
        first_p = re.search(r"<p>(.*?)</p>", body_html)
        desc = re.sub("<[^>]+>", "", first_p.group(1))[:150] if first_p else TT(p_)
        t_ = TT(p_) + (" | ماي لايف مدسيتي" if p_["ar"] and len(TT(p_)) < 40 else "")
        seo = {"title": (t_[:56] + "…") if len(t_) > 58 else t_, "desc": desc,
               "canonical": f'https://www.milifemedicity.com/{lang}/blog/{p_["slug"]}', "alt_en": f'https://www.milifemedicity.com/en/blog/{p_["slug"]}',
               "alt_ar": f'https://www.milifemedicity.com/ar/blog/{p_["slug"]}'}
        main = f'''  <section class="ip-hero ar-hero" aria-labelledby="ip-title">
    <div class="wrap ar-narrow">
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{home}">{T["home"]}</a><span aria-hidden="true">/</span><a href="{idx_self}">{T["blog"]}</a></nav>
      <p class="bl-meta reveal"><b>{e(catname(p_["cat"]))}</b> · {(f'<bdi dir="ltr">{e(p_["date"])}</bdi>') if not p_["ar"] else e(DATE(p_))} · <bdi dir="ltr">{p_["mins"]}</bdi> {T["mins"]}</p>
      <h1 class="reveal" id="ip-title" {HL(p_)}>{e(TT(p_))}</h1>
    </div>
  </section>
  <section class="ip-sec ar-sec">
    <div class="wrap ar-narrow">
      <figure class="dt-photo ar-photo reveal">{img_tag(p_["img"], TT(p_), "(max-width: 900px) 92vw, 760px", True)}</figure>
      {T["note"] if not p_["ar"] and lang == "ar" else ""}
      <article class="lg-body ar-body" {HL(p_) if lang == "ar" else 'lang="en" dir="ltr"'}>{body_html}</article>
      <aside class="ar-box reveal"><div><h2>{T["box_h"]}</h2><p>{T["box_p"]}</p></div>
        <div class="dt-actions"><a class="btn btn--gold" href="https://wa.me/919526360000" rel="noopener"><svg><use href="#i-wa"/></svg>{T["wa"]}</a><a class="btn btn--line-light" href="{book}"><svg><use href="#i-cal"/></svg>{T["book"]}</a></div></aside>
    </div>
  </section>
  <section class="ip-sec ar-more">
    <div class="wrap"><h2 class="ip-h">{T["more"]}</h2><div class="bl-grid">{"".join(card(x) for x in rel)}</div></div>
  </section>
'''
        open(self_f, "w", encoding="utf-8").write(page_head(s, seo) + body_open + header + '\n\n<main id="main">\n' + main + "</main>\n\n" + footer + "\n\n" + tail)
    print(f"Wrote blog index + {len(posts)} {lang} articles")


def seo_files():
    """sitemap.xml (with en/ar hreflang pairs) and robots.txt for the live site."""
    import glob, datetime
    base = "https://www.milifemedicity.com"
    today = datetime.date.today().isoformat()
    def url_for(f, lang):
        stem = f[:-5]
        if stem in ("index", "ar"): return f"{base}/{lang}"
        stem = stem[:-3] if stem.endswith("-ar") else stem
        if stem.startswith("treatment-"): return f"{base}/{lang}/treatments/{stem[10:]}"
        if stem == "book": return f"{base}/{lang}/book-now"
        if stem.startswith("blog-"): return f"{base}/{lang}/blog/{stem[5:]}"
        if stem.startswith("therapy-"): return f"{base}/{lang}/therapies/{stem[8:]}"
        if stem.startswith("story-"): return f"{base}/{lang}/stories/{stem[6:]}"
        return f"{base}/{lang}/{stem}"
    en_pages = sorted(f for f in glob.glob("*.html") if not f.endswith("-ar.html") and f != "ar.html")
    rows = []
    for f in en_pages:
        en, ar = url_for(f, "en"), url_for(f, "ar")
        alt = f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/><xhtml:link rel="alternate" hreflang="ar" href="{ar}"/><xhtml:link rel="alternate" hreflang="x-default" href="{en}"/>'
        pr = "1.0" if f == "index.html" else ("0.9" if f.startswith(("treatment", "book")) else "0.7")
        if f in ("privacy.html", "refund.html", "cancellation.html", "pricing.html", "terms.html"): pr = "0.3"
        for u in (en, ar):
            rows.append(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority>{alt}</url>")
    open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n")
    print(f"Wrote sitemap.xml ({len(rows)} URLs) and robots.txt")



# ---- Therapy detail pages (content from milife.adnora.in, EN + AR) ----------
THERAPY_MAIN = ["ayurveda", "physiotherapy", "yoga", "unani-hijama", "acupuncture", "ozone-therapy", "halotherapy", "chelation-therapy"]
THERAPY_AYUR = ["panchakarma", "abhyanga", "shirodhara", "njavarakizhi", "pizhichil", "kativasthi", "marma-therapy", "nasya", "udvarthanam",
                "ushma-sweda", "sarvanga-takra-dhara", "shirovasti", "tarpana", "bidalaka", "agnikarma", "raktamoksha", "snehapana", "vamana",
                "virechana", "vasti", "uttara-vasti"]
THERAPY_IMG = {"ayurveda": "ay-1-1000", "physiotherapy": "tx-physiotherapy-1300", "yoga": "garden-lotus-1400", "unani-hijama": "ay-7-1000",
               "acupuncture": "sp-hero-1300", "ozone-therapy": "sp-hero-1300", "halotherapy": "sp-hero-1300", "chelation-therapy": "sp-hero-1300",
               "panchakarma": "tx-panchakarma-1300", "abhyanga": "ay-1-1000", "shirodhara": "ay-4-1000", "njavarakizhi": "ay-5-1000",
               "pizhichil": "ay-6-1000", "kativasthi": "ay-1-1000", "marma-therapy": "ay-8-1000", "nasya": "ay-8-1000", "udvarthanam": "ay-1-1000",
               "ushma-sweda": "ay-5-1000", "sarvanga-takra-dhara": "ay-6-1000", "shirovasti": "ay-3-1000", "tarpana": "ay-8-1000",
               "bidalaka": "ay-8-1000", "agnikarma": "ay-2-1000", "raktamoksha": "ay-7-1000", "snehapana": "ay-7-1000", "vamana": "ay-2-1000",
               "virechana": "ay-7-1000", "vasti": "ay-2-1000", "uttara-vasti": "ay-2-1000"}


def _therapy_names():
    """English/Arabic display names taken from the Therapies page content (pages.py)."""
    from pages import PAGES
    pg = next(p_ for p_ in PAGES if p_["slug"] == "therapies")
    cards = next(b for b in pg["blocks"] if b["type"] == "cards")["items"]
    mini = next(b for b in pg["blocks"] if b["type"] == "mini")["items"]
    names = {slug: it[0] for slug, it in zip(THERAPY_MAIN, cards)}
    names.update({slug: it[0] for slug, it in zip(THERAPY_AYUR, mini)})
    return names


def therapy_pages(src, lang):
    import html as H, json
    e = H.escape
    k = 0 if lang == "en" else 1
    data = json.load(open("therapies.json", encoding="utf-8"))
    names = _therapy_names()
    s = open(src, encoding="utf-8").read()
    sfx = "" if lang == "en" else "-ar"
    home, other_home = ("index.html", "ar.html") if lang == "en" else ("ar.html", "index.html")
    header0 = cut(s, "<header", "</header>")
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-therapy"', 1)
    T = dict(home=("Home", "الرئيسية"), th=("Therapies", "العلاجات المساندة"), main=("Therapy", "علاج"), ayur=("Ayurveda therapy", "علاج أيورفيدي"),
             more=("Read more", "اقرأ المزيد"), less=("Show less", "عرض أقل"), dep=("Ayurveda therapies", "العلاجات الأيورفيدية"),
             others=("Other therapies", "علاجات أخرى"), moreay=("More Ayurveda therapies", "علاجات أيورفيدية أخرى"),
             ask=("Ask a doctor about", "اسأل الطبيب عن"), askp=("Every therapy starts with a doctor's check-up. Tell us your condition and we'll suggest the right plan.",
                                                             "يبدأ كل علاج بفحص الطبيب. أخبرنا بحالتك وسنقترح الخطة المناسبة."),
             book=("Book a Consultation", "احجز استشارة"), wa=("WhatsApp Us", "راسلنا على واتساب"), view=("View", "عرض"))
    t = {kk: v[k] for kk, v in T.items()}

    def render(items):
        out, i = [], 0
        while i < len(items):
            tag, txt = items[i]
            if tag == "LI":
                lis = []
                while i < len(items) and items[i][0] == "LI":
                    lis.append(items[i][1]); i += 1
                cls = "ip-tags" if len(lis) > 10 else "ip-checks"
                out.append(f'<ul class="{cls} th-list">' + "".join(f"<li>{e(x)}</li>" for x in lis) + "</ul>")
                continue
            if tag in ("H2", "H3", "H4"):
                out.append(f'<h3 class="th-h">{e(txt)}</h3>')
            elif tag == "BLOCKQUOTE":
                out.append(f'<blockquote class="th-quote">{e(txt)}</blockquote>')
            else:
                out.append(f"<p>{e(txt)}</p>")
            i += 1
        return out

    for slug, d in data.items():
        items = [list(x) for x in d[lang]]
        if items and items[0][0] == "H1":
            items = items[1:]
        is_ayur = slug in THERAPY_AYUR
        name = names[slug][k]
        # Ayurveda: departments become a linked grid, not long text
        deps = []
        if slug == "ayurveda":
            cut_at = next((i for i, x in enumerate(items) if x[0] == "H2"), len(items))
            items = items[:cut_at]
            deps = THERAPY_AYUR
        lede = ""
        if items and items[0][0] == "P":
            first = items.pop(0)[1]
            mt = re.search(r"^(.{40,220}?[.!؟?])\s+([A-Z\"“(؀-ۿ].+)$", first, re.S)
            if mt:
                lede = mt.group(1)
                items.insert(0, ["P", mt.group(2)])
            elif len(first) <= 200:
                lede = first
            else:
                items.insert(0, ["P", first])
        blocks = render(items)
        visible, hidden = blocks[:2], blocks[2:]
        body = "".join(visible)
        if hidden:
            body += (f'<details class="rm"><summary><span class="rm-more">{t["more"]}</span><span class="rm-less">{t["less"]}</span></summary>'
                     f'<div class="rm-body">{"".join(hidden)}</div></details>')
        dep_html = ""
        if deps:
            def blurb(sl):
                ps = [x[1] for x in data[sl][lang] if x[0] == "P"]
                b = ps[0] if ps else ""
                cutp = b.find(". ", 60)
                return (b[:cutp + 1] if 0 < cutp < 170 else (b[:150].rsplit(" ", 1)[0] + "…")) if len(b) > 170 else b
            cards = "".join(f'<li><a class="th-card" href="therapy-{sl}{sfx}.html"><h3>{e(names[sl][k])}</h3><p>{e(blurb(sl))}</p>'
                            f'<span class="th-go">{t["more"]}<svg aria-hidden="true"><use href="#i-arrow"/></svg></span></a></li>' for sl in deps)
            dep_html = f'<section class="ip-sec"><div class="wrap"><h2 class="ip-h">{t["dep"]}</h2><ul class="ip-cards th-grid">{cards}</ul></div></section>'
        pool = [x for x in (THERAPY_AYUR if is_ayur else THERAPY_MAIN) if x != slug]
        chips = "".join(f'<li><a href="therapy-{x}{sfx}.html">{e(names[x][k])}</a></li>' for x in pool)
        rel = (f'<section class="ip-sec th-rel"><div class="wrap"><h2 class="ip-h">{t["moreay"] if is_ayur else t["others"]}</h2>'
               f'<ul class="th-chips">{chips}</ul></div></section>')
        crumb_mid = (f'<a href="therapies{sfx}.html">{t["th"]}</a><span aria-hidden="true">/</span>'
                     + (f'<a href="therapy-ayurveda{sfx}.html">{e(names["ayurveda"][k])}</a><span aria-hidden="true">/</span>' if is_ayur else ""))
        img = THERAPY_IMG.get(slug, "ay-2-1000")
        self_f, other_f = f"therapy-{slug}{sfx}.html", f'therapy-{slug}{"-ar" if lang == "en" else ""}.html'
        header = header0.replace(f'class="ls-opt" href="{other_home}"', f'class="ls-opt" href="{other_f}"')
        wa = "https://wa.me/919526360000?text=" + ("Hello%20Milife%20Medicity%2C%20I%20would%20like%20to%20ask%20about%20" + name.replace(" ", "%20").replace("&", "%26") if k == 0 else "")
        main = f"""  <section class="ip-hero ph-hero" style="--hero-img:url(images/{img}.webp)" aria-labelledby="ip-title">
    <div class="wrap"><div>
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{home}">{t["home"]}</a><span aria-hidden="true">/</span>{crumb_mid}<span aria-current="page">{e(name)}</span></nav>
      <p class="dt-cat reveal">{t["ayur"] if is_ayur else t["main"]}</p>
      <h1 class="reveal" id="ip-title">{e(name)}</h1>
      {f'<p class="ip-lede reveal">{e(lede)}</p>' if lede else ""}
    </div></div>
  </section>
  <section class="ip-sec th-body"><div class="wrap th-narrow">{body}</div></section>
{dep_html}{rel}
  <section class="ip-sec th-ask"><div class="wrap th-askbox"><div><h2 class="ip-h">{t["ask"]} {e(name)}</h2><p>{t["askp"]}</p></div>
    <div class="dt-actions"><a class="btn btn--forest" href="book{sfx}.html"><svg><use href="#i-cal"/></svg>{t["book"]}</a><a class="btn btn--line" href="{wa}" rel="noopener"><svg><use href="#i-wa"/></svg>{t["wa"]}</a></div></div></section>
"""
        src_desc = lede or next((x[1] for x in items if x[0] == "P"), name)
        desc = (src_desc[:150].rsplit(" ", 1)[0] + "…") if len(src_desc) > 155 else src_desc
        seo = {"title": f"{name} | {'Milife Medicity, Kerala' if k == 0 else 'ماي لايف مدسيتي'}", "desc": e(desc),
               "canonical": f"https://www.milifemedicity.com/{lang}/therapies/{slug}", "alt_en": f"https://www.milifemedicity.com/en/therapies/{slug}",
               "alt_ar": f"https://www.milifemedicity.com/ar/therapies/{slug}"}
        page = page_head(s, seo) + body_open + header + '\n\n<main id="main">\n' + main + "</main>\n\n" + footer + "\n\n" + tail
        open(self_f, "w", encoding="utf-8").write(page)

    # Therapies overview page: every card and list item links to its page
    f = f"therapies{sfx}.html"
    ov = open(f, encoding="utf-8").read()
    def link_list(block_cls, order, ov):
        m = re.search(rf'<ul class="{block_cls}[^"]*">(.*?)</ul>', ov, re.S)
        if not m:
            return ov
        lis = re.findall(r"<li>(.*?)</li>", m.group(1), re.S)
        new = "".join(f'<li><a class="th-link" href="therapy-{sl}{sfx}.html">{inner}<span class="th-go">{t["more"]}<svg aria-hidden="true"><use href="#i-arrow"/></svg></span></a></li>'
                      for sl, inner in zip(order, lis))
        return ov[:m.start(1)] + new + ov[m.end(1):]
    ov = link_list("ip-cards", THERAPY_MAIN, ov)
    ov = link_list("ip-mini", THERAPY_AYUR, ov)
    open(f, "w", encoding="utf-8").write(ov)
    print(f"Wrote {len(data)} {lang} therapy pages")


# ---- Round 3: patient-story pages, stories grid, expandable specialities ----
LINK_MAP = {"Physiotherapy": "therapy-physiotherapy", "Ozone Therapy": "therapy-ozone-therapy", "Hijama & Cupping": "therapy-unani-hijama",
            "Ayurveda": "therapy-ayurveda", "Medical Ayurveda": "therapy-ayurveda", "Ayurveda & Panchakarma": "therapy-ayurveda",
            "Yoga & Naturopathy": "therapy-yoga", "Chelation Therapy": "therapy-chelation-therapy", "Pain Management": "treatment-pain-management"}


def round3_pages(src, lang):
    import html as H, json, os
    e = H.escape
    k = 0 if lang == "en" else 1
    en = json.load(open("ref_round3.json", encoding="utf-8"))
    if lang == "ar":
        if not os.path.exists("i18n/round3_ar.json"):
            print("round3: Arabic not ready, skipped"); return
        loc = json.load(open("i18n/round3_ar.json", encoding="utf-8"))
    else:
        loc = en
    s = open(src, encoding="utf-8").read()
    sfx = "" if lang == "en" else "-ar"
    home, other_home = ("index.html", "ar.html") if lang == "en" else ("ar.html", "index.html")
    header0 = cut(s, "<header", "</header>")
    footer = cut(s, '<footer class="footer">', "</footer>")
    tail = s[s.index('<a class="wa-float"'):]
    body_open = s[s.index("<body"): s.index("<header")].replace("<body", '<body class="page-sub page-story"', 1)
    T = dict(home=("Home", "الرئيسية"), stories=("Patient stories", "قصص المرضى"), eyebrow=("Recovery story", "قصة تعافٍ"),
             ch=("The challenge", "التحدي"), care=("The care", "الرعاية"), out=("The outcome", "النتيجة"),
             more=("Read the full story", "اقرأ القصة كاملة"), less=("Show less", "عرض أقل"), rel=("Therapies in this journey", "علاجات في هذه الرحلة"),
             path=("View the pathway", "عرض المسار العلاجي"), ask=("Inspired by this journey?", "ألهمتك هذه الرحلة؟"),
             askp=("Send us the medical report and a Milife doctor will review the case.", "أرسل لنا التقرير الطبي وسيراجع طبيب من ماي لايف الحالة."),
             start=("Start your case review", "ابدأ مراجعة حالتك"), wa=("WhatsApp Us", "راسلنا على واتساب"),
             others=("More recovery stories", "قصص تعافٍ أخرى"), journeys=("Recovery journeys", "رحلات التعافي"), read=("Read story", "اقرأ القصة"),
             gcch=("Care for GCC families", "رعاية لعائلات الخليج"), with_=("Works with", "بالتعاون مع"), all=("All specialities", "جميع التخصصات"))
    t = {kk: v[k] for kk, v in T.items()}
    slugs = list(en["stories"])

    def link_for(label_en):
        return LINK_MAP.get(label_en, "therapies") + sfx + ".html"

    for slug in slugs:
        se, sl = en["stories"][slug], loc["stories"][slug]
        tslug = slug.split("-", 1)[1]
        title = f'{sl["who"]} · {sl["condition"]}'
        glance = "".join(f'<li><span>{lab}</span><p>{e(txt)}</p></li>' for lab, txt in ((t["ch"], sl["challenge"]), (t["care"], sl["care"]), (t["out"], sl["outcome"])))
        acts = "".join(f'<h3 class="th-h">{"Act " + ("I", "II", "III")[i] + " · " if lang == "en" and i < 3 else ""}{e(a)}</h3>' + "".join(f"<p>{e(x)}</p>" for x in ps) for i, (a, ps) in enumerate(sl["acts"]))
        chips = "".join(f'<li><a href="{link_for(le)}">{e(ll)}</a></li>' for le, ll in zip(se["related"], sl["related"]))
        others = [x for x in slugs if x != slug][:3]
        oth = "".join(f'<li><a href="story-{x}{sfx}.html">{e(loc["stories"][x]["condition"])}</a></li>' for x in others)
        self_f, other_f = f"story-{slug}{sfx}.html", f'story-{slug}{"-ar" if lang == "en" else ""}.html'
        header = header0.replace(f'class="ls-opt" href="{other_home}"', f'class="ls-opt" href="{other_f}"')
        main = f"""  <section class="ip-hero ph-hero" style="--hero-img:url(images/tx-{tslug}-1300.webp)" aria-labelledby="ip-title">
    <div class="wrap"><div>
      <nav class="crumbs reveal" aria-label="Breadcrumb"><a href="{home}">{t["home"]}</a><span aria-hidden="true">/</span><a href="stories{sfx}.html">{t["stories"]}</a><span aria-hidden="true">/</span><span aria-current="page">{e(sl["condition"])}</span></nav>
      <p class="dt-cat reveal">{t["eyebrow"]}</p>
      <h1 class="reveal" id="ip-title">{e(title)}</h1>
    </div></div>
  </section>
  <section class="ip-sec th-body"><div class="wrap th-narrow">
    <ul class="st-glance">{glance}</ul>
    <p>{e(sl["intro"])}</p>
    <details class="rm"><summary><span class="rm-more">{t["more"]}</span><span class="rm-less">{t["less"]}</span></summary><div class="rm-body">{acts}</div></details>
    <div class="dt-rel"><p class="dt-rel-h">{t["rel"]}</p><ul class="th-chips">{chips}<li><a href="treatment-{tslug}{sfx}.html">{t["path"]} →</a></li></ul></div>
    <p class="st-note">{e(loc["extra"]["disclaimer"])}</p>
  </div></section>
  <section class="ip-sec th-rel"><div class="wrap"><h2 class="ip-h">{t["others"]}</h2><ul class="th-chips">{oth}</ul></div></section>
  <section class="ip-sec th-ask"><div class="wrap th-askbox"><div><h2 class="ip-h">{t["ask"]}</h2><p>{t["askp"]}</p></div>
    <div class="dt-actions"><a class="btn btn--forest" href="book{sfx}.html"><svg><use href="#i-cal"/></svg>{t["start"]}</a><a class="btn btn--line" href="https://wa.me/919526360000" rel="noopener"><svg><use href="#i-wa"/></svg>{t["wa"]}</a></div></div></section>
"""
        seo = {"title": f'{e(sl["condition"])} | {t["eyebrow"]} | {"Milife Medicity" if k == 0 else "ماي لايف مدسيتي"}', "desc": e(sl["challenge"] + " " + sl["outcome"])[:155],
               "canonical": f"https://www.milifemedicity.com/{lang}/stories/{slug}", "alt_en": f"https://www.milifemedicity.com/en/stories/{slug}",
               "alt_ar": f"https://www.milifemedicity.com/ar/stories/{slug}"}
        page = page_head(s, seo) + body_open + header + '\n\n<main id="main">\n' + main + "</main>\n\n" + footer + "\n\n" + tail
        open(self_f, "w", encoding="utf-8").write(page)

    # Stories page: recovery-journey cards + GCC care row, inserted after the hero
    f = f"stories{sfx}.html"
    ov = open(f, encoding="utf-8").read()
    if "st-grid" not in ov:
        cards = "".join(f'<li><a class="th-card st-card" href="story-{x}{sfx}.html"><span class="st-who" dir="ltr">{e(loc["stories"][x]["who"])}</span>'
                        f'<h3>{e(loc["stories"][x]["condition"])}</h3><p>{e(loc["stories"][x]["outcome"])}</p>'
                        f'<span class="th-go">{t["read"]}<svg aria-hidden="true"><use href="#i-arrow"/></svg></span></a></li>' for x in slugs)
        intro = loc["extra"]["stories_intro"]
        gcc = "".join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in loc["extra"]["gcc"])
        block = (f'<section class="ip-sec st-journeys"><div class="wrap"><h2 class="ip-h">{t["journeys"]}</h2><p class="st-sub">{e(intro[1])}</p>'
                 f'<ul class="ip-cards th-grid st-grid">{cards}</ul><p class="st-note">{e(loc["extra"]["disclaimer"])}</p></div></section>'
                 f'<section class="ip-sec st-gcc"><div class="wrap"><h2 class="ip-h">{t["gcch"]}</h2><ul class="ip-cards">{gcc}</ul></div></section>')
        i = ov.index("</section>", ov.index('class="ip-hero')) + len("</section>")
        ov = ov[:i] + "\n" + block + ov[i:]
        open(f, "w", encoding="utf-8").write(ov)

    # Specialities page: 14 expandable cards replace the tag list
    f = f"specialities{sfx}.html"
    ov = open(f, encoding="utf-8").read()
    if "sp-acc" not in ov:
        def card(i, se_, sl_):
            wl_en = [w.strip() for w in se_["with"].split(",")]
            wl = [w.strip() for w in re.split(r"[،,]", sl_["with"])]
            chips = "".join(f'<li><a href="{link_for(a)}">{e(b)}</a></li>' for a, b in zip(wl_en, wl))
            return (f'<details class="sp-acc"><summary><span class="sp-n" dir="ltr">{i + 1:02d}</span><span class="sp-t"><b>{e(sl_["name"])}</b>'
                    f'<small>{e(sl_["focus"])}</small></span></summary><div class="sp-body"><p class="dt-rel-h">{t["with_"]}</p><ul class="th-chips">{chips}</ul></div></details>')
        acc = "".join(card(i, a, b) for i, (a, b) in enumerate(zip(en["spec"], loc["spec"])))
        tk = loc["extra"]["spec_toolkit"]
        block = (f'<section class="ip-sec sp-all"><div class="wrap"><h2 class="ip-h">{t["all"]}</h2><div class="sp-list">{acc}</div>'
                 f'<div class="sp-tool"><h3 class="th-h">{e(tk[0])}</h3><p>{e(tk[1])}</p></div></div></section>')
        m = re.search(r'<section class="ip-sec"><div class="wrap">(?:(?!</section>).)*?class="ip-tags[^"]*">.*?</section>', ov, re.S)
        if m:
            ov = ov[:m.start()] + block + ov[m.end():]
            open(f, "w", encoding="utf-8").write(ov)
    print(f"Round 3 ({lang}): {len(slugs)} story pages, stories grid, specialities")


# ---- Photo heroes on inner pages (same treatment as the Treatments page) -----
HERO_IMG = {
    "about": "campus-kottakkal-1800", "gcc": "gcc-guest-1300", "stay": "stay-room-1300", "specialities": "sp-hero-1300",
    "doctors": "tx-post-surgery-recovery-1300", "therapies": "ay-1-1000", "gallery": "stay-pool-1300", "stories": "about-courtyard-1300",
    "virtual-tour": "360/eeba41dd/poster",
    "faq": "stay-walkway-1300", "contact": "hero-kottakkal-1600", "blog": "ay-5-1000",
    "privacy": "campus-kottakkal-1200", "refund": "campus-kottakkal-1200", "cancellation": "campus-kottakkal-1200",
    "pricing": "campus-kottakkal-1200", "terms": "campus-kottakkal-1200",
    "treatment-motor-neurone-disease-rehabilitation": "tx-paralysis-rehabilitation-1300",
    "treatment-metabolic-lifestyle-disorders": "tx-obesity-management-weight-loss-1300",
    "treatment-dialysis-medical-support": "sp-hero-1300",
    "treatment-infertility-support": "tx-rejuvenation-lifestyle-programs-1300",
}


def photo_heroes():
    """Give every inner page hero a full photo background with a dark green wash.
    Homepage, Treatments (already done) and the booking page are left alone."""
    import glob
    n = 0
    for f in sorted(glob.glob("*.html")):
        stem = f[:-5]
        base = stem[:-3] if stem.endswith("-ar") else stem
        if base in ("index", "ar", "treatments", "book"):
            continue
        s = open(f, encoding="utf-8").read()
        m = re.search(r'<section class="((?:ip-hero|dt-hero)[^"]*)"', s)
        if not m or "ph-hero" in m.group(1):
            continue
        img = HERO_IMG.get(base)
        if not img:
            hm = re.search(r'images/((?:tx|sp|stay|about|gcc|ay)-[a-z0-9-]+?)-(?:700|1300)\.webp', s[m.start():m.start() + 4000])
            if base.startswith("blog-"):
                hm = re.search(r'<figure class="dt-photo ar-photo[^>]*><img src="images/([a-z0-9-]+?)-700\.webp', s)
            img = (hm.group(1) + "-1300") if hm else "campus-kottakkal-1200"
        extra = {"doctors": " dh-hero", "about": " ab-hero", "stories": " st-hero"}.get(base, "")
        tag = f'<section class="{m.group(1)} ph-hero{extra}" style="--hero-img:url(images/{img}.webp)"'
        s = s[:m.start()] + tag + s[m.end():]
        open(f, "w", encoding="utf-8").write(s)
        n += 1
    print(f"Photo heroes on {n} pages")


def perf_pass():
    """Page-speed pass over every page (runs after all generators, idempotent):
    1. Preload each page's hero photo. Heroes are CSS backgrounds, so without this the browser only finds
       the photo after styles.css has downloaded and parsed (measured: 2-3 s later on a mid-range phone).
    2. Drop the render-blocking Google Fonts request for the 4-letter "عربي" language label; that subset
       is self-hosted as fonts/cairo-label.woff2 ("Cairo Label" in styles.css).
    3. Serve a minified copy of styles.css (styles.min.css, ~23% smaller over the wire). styles.css stays
       the file we edit."""
    import glob, re
    css = open("styles.css", encoding="utf-8").read()
    try:
        import rcssmin
        css = rcssmin.cssmin(css)
    except ImportError:
        print("rcssmin not installed (pip install rcssmin): styles.min.css is an unminified copy")
    open("styles.min.css", "w", encoding="utf-8").write(css)
    label = re.compile(r'\s*<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?family=Cairo:wght@500&amp;text=[^"]*" />')
    n = 0
    for f in glob.glob("*.html"):
        s = open(f, encoding="utf-8").read()
        t = label.sub("", s)
        t = re.sub(r'\s*<link rel="preload" as="image" data-hero[^>]*>', "", t)
        m = re.search(r'--hero-img:url\((images/[^)]+)\)', t)
        t = re.sub(r'href="styles(?:\.min)?\.css(\?v=\w+)?"', 'href="styles.min.css"', t)   # stamp_assets re-adds ?v=
        t = re.sub(r'\s*<link rel="preload" as="image" data-poster[^>]*>', "", t)
        vp = re.search(r'<source media="\(orientation: portrait\)" srcset="([^"]+)" /><img class="vt-poster" src="[^"]+" srcset="([^"]+)" sizes="([^"]+)"', t)
        if vp:   # 360° tour: fetch the first place's photo before thumbnails and fonts compete for bandwidth
            t = t.replace('<link rel="stylesheet" href="styles.min.css"',
                          f'<link rel="preload" as="image" data-poster href="{vp.group(1)}" media="(orientation: portrait)" fetchpriority="high" />\n'
                          f'  <link rel="preload" as="image" data-poster imagesrcset="{vp.group(2)}" imagesizes="{vp.group(3)}" media="(orientation: landscape)" fetchpriority="high" />\n'
                          '  <link rel="stylesheet" href="styles.min.css"', 1)
        if m:
            t = t.replace('<link rel="stylesheet" href="styles.min.css"',
                          f'<link rel="preload" as="image" data-hero href="{m.group(1)}" fetchpriority="high" />\n  <link rel="stylesheet" href="styles.min.css"', 1)
            n += 1
        if t != s:
            open(f, "w", encoding="utf-8").write(t)
    print(f"Speed pass: hero preloads on {n} pages, minified CSS {len(css) // 1024} KB")


def stamp_assets():
    """Add a content version to our CSS/JS links (styles.css?v=1a2b3c4d) so each deploy reaches visitors
    at once instead of browsers reusing yesterday's cached copy."""
    import glob, hashlib, re
    def ver(*files):
        h = hashlib.md5()
        for f in files:
            h.update(open(f, "rb").read())
        return h.hexdigest()[:8]
    v = {"styles.min.css": ver("styles.css"), "main.js": ver("main.js"), "tour.js": ver("tour.js", "tour-vr.js")}
    for f in glob.glob("*.html"):
        s = open(f, encoding="utf-8").read()
        t = s
        for name, h in v.items():
            t = re.sub(r'((?:href|src)="(?:/)?)' + re.escape(name) + r'(?:\?v=\w+)?"', r"\g<1>" + name + "?v=" + h + '"', t)
        if t != s:
            open(f, "w", encoding="utf-8").write(t)


if __name__ == "__main__":
    build_ar.main()
    book_page("index.html", "en")
    book_page("ar.html", "ar")
    treatments_page("index.html", "en")
    treatments_page("ar.html", "ar")
    detail_pages("index.html", "en")
    detail_pages("ar.html", "ar")
    inner_pages("index.html", "en")
    inner_pages("ar.html", "ar")
    legal_pages("index.html", "en")
    legal_pages("ar.html", "ar")
    blog_pages("index.html", "en")
    blog_pages("ar.html", "ar")
    therapy_pages("index.html", "en")
    therapy_pages("ar.html", "ar")
    round3_pages("index.html", "en")
    round3_pages("ar.html", "ar")
    import round4
    round4.run("en")
    round4.run("ar")
    import round5
    round5.run("en")
    round5.run("ar")
    import round6
    round6.run()
    photo_heroes()
    perf_pass()
    stamp_assets()
    seo_files()
