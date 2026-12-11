"""Round 6: use the reference site's own Arabic wording on the Arabic pages.

How it works (post-build, idempotent because the build regenerates the HTML first):
1. ref_ar_map.json holds pairs {English reference line: Arabic reference line}, made by
   aligning each /en/... page of the reference site with its /ar/... twin.
2. For every English page we built and its Arabic twin, the text blocks (p, h1-h4, li, ...) are
   lined up by structure. Where an English block is exactly a reference English line, the
   Arabic block in the same position gets the reference Arabic line.
Blocks that contain links or nested blocks are left alone, so no markup is broken.
"""
import difflib
import glob
import html as H
import json
import re
from html.parser import HTMLParser

BLOCKS = {"p", "h1", "h2", "h3", "h4", "li", "blockquote", "dd", "dt", "figcaption", "summary", "small", "td", "th"}
SKIP = {"script", "style", "svg"}


def norm(t):
    t = H.unescape(t).lower()
    t = t.translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}))
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


class Blocks(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=True)
        self.src = src
        self.starts = [0]
        for line in src.split("\n"):
            self.starts.append(self.starts[-1] + len(line) + 1)
        self.stack, self.out, self.skip = [], [], 0
        self.feed(src)

    def off(self):
        ln, col = self.getpos()
        return self.starts[ln - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        if self.skip:
            return
        for b in self.stack:
            if tag == "a":
                b["link"] = True
            if tag in BLOCKS:
                b["nested"] = True
        if tag in BLOCKS:
            self.stack.append({"tag": tag, "start": self.off() + len(self.get_starttag_text()), "text": [], "link": False, "nested": False})

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip -= 1
            return
        if self.skip or tag not in BLOCKS:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                b = self.stack.pop(i)
                b["end"] = self.off()
                b["text"] = "".join(b["text"])
                self.out.append(b)
                break

    def handle_data(self, data):
        if not self.skip:
            for b in self.stack:
                b["text"].append(data)


def fix_ar(t):
    t = re.sub(r"\.(?=[^\s.\d\"')])", ". ", t)       # space after a full stop
    t = re.sub(r"\s+([،,.؛:])", r"\1", t)             # no space before punctuation
    return re.sub(r"\s+", " ", t).strip()


def run():
    M = {k: v for k, v in json.load(open("ref_ar_map.json", encoding="utf-8")).items()}
    done = 0
    for en in sorted(glob.glob("*.html")):
        if en.endswith("-ar.html") or en == "ar.html":
            continue
        ar = "ar.html" if en == "index.html" else en[:-5] + "-ar.html"
        try:
            se, sa = open(en, encoding="utf-8").read(), open(ar, encoding="utf-8").read()
        except FileNotFoundError:
            continue
        be = sorted(Blocks(se).out, key=lambda b: b["start"])
        ba = sorted(Blocks(sa).out, key=lambda b: b["start"])
        sm = difflib.SequenceMatcher(None, [b["tag"] for b in be], [b["tag"] for b in ba], autojunk=False)
        edits = []
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                continue
            for k in range(i2 - i1):
                e, a = be[i1 + k], ba[j1 + k]
                if e["link"] or e["nested"] or a["link"] or a["nested"] or "<span" in sa[a["start"]:a["end"]]:
                    continue
                tr = M.get(norm(e["text"]))
                if not tr or not re.search(r"[؀-ۿ]", a["text"]):
                    continue
                new = H.escape(fix_ar(tr), quote=False)
                if sa[a["start"]:a["end"]].strip() != new:
                    edits.append((a["start"], a["end"], new))
        for s, t, new in sorted(edits, reverse=True):
            sa = sa[:s] + new + sa[t:]
        if edits:
            open(ar, "w", encoding="utf-8").write(sa)
            done += len(edits)
    print(f"Round 6: {done} Arabic blocks now use the reference Arabic wording")


if __name__ == "__main__":
    run()
