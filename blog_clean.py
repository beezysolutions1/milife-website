"""Tidy the imported blog articles at build time (blog.json itself is left as imported).

The source articles were copied from a site that hard-wrapped lines, so one sentence is often
split across a heading and the next paragraph ("...heritage of" / "Ayurvedic practices ...").
This module:
  * joins those split sentences back into one paragraph,
  * turns short "Label:" lines followed by a paragraph into a bold lead-in,
  * splits headings that were run into the start of a paragraph,
  * merges lists that were cut in two,
  * spells the brand one way ("Milife") and fixes a few typos.
"""
import re

SMALL = {"a", "an", "the", "of", "in", "on", "at", "for", "and", "or", "to", "with", "is", "by", "from",
         "vs", "via", "into", "&", "are", "its", "your", "our", "how", "why", "what"}

# Headings that the source ran into the first sentence of a paragraph.
RUN_IN = ["The Power of Ayurveda in Kerala", "Modern Rehabilitation with a Traditional Touch",
          "Resort-Like Facilities for Comfortable Recovery", "Who Can Benefit?", "Location & Contact"]

TYPOS = [(r"\bthe the\b", "the"), (r"\s+:", ":"), (r"\bMiLife\b", "Milife"), (r"\bMILIFE\b", "Milife"),
         (r"\bMi Life\b", "Milife"), (r"\bayurveda hospitals in kerala\b", "Ayurveda hospitals in Kerala")]

BLOCK = re.compile(r"<(h2|h3|h4|p|ul|ol)\b[^>]*>(.*?)</\1>", re.S)


def text(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h)).strip()


def is_fragment_heading(h):
    """A 'heading' that is really the first half of a sentence."""
    t = text(h)
    if re.search(r"[.?!:]$", t):
        return False
    words = re.findall(r"[A-Za-z][\w'’-]*", t)
    lower = [w for w in words if w[0].islower() and w.lower() not in SMALL]
    return len(lower) >= 2 or ("," in t and len(lower) >= 1)


def ends_sentence(h):
    return bool(re.search(r"[.?!:\"”)]$", text(h)))


def clean(html):
    for a, b in TYPOS:
        html = re.sub(a, b, html)
    html = re.sub(r"</ul>\s*<ul>", "", html)
    # list items that were cut mid-sentence
    prev = None
    while prev != html:
        prev = html
        html = re.sub(r"<li>((?:(?!</li>).)*?[^.?!:”\"])</li>\s*<li>([a-z](?:(?!</li>).)*)</li>",
                      lambda m: "<li>" + m.group(1) + ("" if m.group(1).endswith("-") else " ") + m.group(2) + "</li>", html, flags=re.S)
    for hd in RUN_IN:
        html = html.replace(f"<p>{hd} ", f"<h3>{hd}</h3><p>", 1)

    blocks = [(m.group(1), m.group(2).strip()) for m in BLOCK.finditer(html)]
    if not blocks:
        return html
    out = []
    i = 0
    while i < len(blocks):
        tag, inner = blocks[i]
        frag = tag in ("h2", "h3", "h4") and is_fragment_heading(inner) and i + 1 < len(blocks) and blocks[i + 1][0] == "p"
        if frag or tag == "p":
            acc = inner
            j = i + 1
            # keep joining while the sentence is unfinished
            while j < len(blocks) and not ends_sentence(acc):
                nt, ni = blocks[j]
                if nt == "p" and (frag or re.match(r"[a-z(]", text(ni))):
                    acc += " " + ni
                elif nt in ("h2", "h3", "h4") and is_fragment_heading(ni):
                    acc += " " + ni
                else:
                    break
                frag = False
                j += 1
            # an unfinished paragraph followed by fragment heading(s) that continue it
            while not text(acc).endswith(":") and j < len(blocks) and blocks[j][0] in ("h2", "h3", "h4") and is_fragment_heading(blocks[j][1]) \
                    and j + 1 < len(blocks) and blocks[j + 1][0] == "p" and re.match(r"[a-z(]", text(blocks[j + 1][1])):
                acc += " " + blocks[j][1] + " " + blocks[j + 1][1]
                j += 2
            out.append(("p", acc))
            i = j
        else:
            out.append((tag, inner))
            i += 1

    # "Label:" line followed by a paragraph -> bold lead-in
    res = []
    k = 0
    while k < len(out):
        tag, inner = out[k]
        t = text(inner)
        if tag == "p" and t.endswith(":") and len(t.split()) <= 7 and k + 1 < len(out) and out[k + 1][0] == "p" \
                and sum(w[0].isupper() for w in t.split()) >= max(1, len(t.split()) - 2) and "<" not in inner:
            res.append(("p", f"<strong>{inner}</strong> {out[k + 1][1]}"))
            k += 2
            continue
        res.append((tag, inner))
        k += 1
    return "".join(f"<{t}>{x}</{t}>" for t, x in res)


def drop_title_repeat(html, title):
    m = BLOCK.match(html)
    if m and m.group(1) in ("h2", "h3") and re.sub(r"\W+", "", text(m.group(2))).lower() == re.sub(r"\W+", "", title).lower():
        return html[m.end():]
    return html


def clean_title(t):
    for a, b in TYPOS:
        t = re.sub(a, b, t)
    return t
