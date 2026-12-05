#!/usr/bin/env python3
"""Free, deterministic audit for a static page. No browser, no paid tools.

Usage: python3 tools/audit.py [page-dir]
Checks structure, links, headings, a11y basics, motion wiring, weight and
contrast, and prints JSON. Use the same script before and after a change so
the comparison is honest.
"""
import gzip
import html.parser
import json
import os
import re
import sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")


def find(*names):
    for n in names:
        p = os.path.join(ROOT, n)
        if os.path.exists(p):
            return p
    return None


HTML = find("index.html") or find("public/index.html")
CSS = find("styles.css") or find("src/styles.css")
JS = find("main.js") or find("src/main.js")


def read(p):
    if not p:
        return ""
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(rgb):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = lum(hex_to_rgb(a)), lum(hex_to_rgb(b))
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)


class Parser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.anchors, self.headings = [], [], []
        self.iframes, self.ext_blank = [], []
        self.has_skip = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a":
            self.anchors.append(a)
            if a.get("target") == "_blank":
                self.ext_blank.append(a)
            if "skip" in (a.get("class") or ""):
                self.has_skip = True
        if tag in ("h1", "h2", "h3", "h4"):
            self.headings.append(tag)
        if tag == "iframe":
            self.iframes.append(a)


def main():
    h, c, j = read(HTML), read(CSS), read(JS)
    p = Parser()
    p.feed(h)

    dup_ids = sorted({i for i in p.ids if p.ids.count(i) > 1})
    targets = set(p.ids)
    dead = [a.get("href") for a in p.anchors
            if (a.get("href") or "").startswith("#")
            and a["href"] != "#" and a["href"][1:] not in targets]

    order = {"h1": 1, "h2": 2, "h3": 3, "h4": 4}
    skips, prev = 0, 0
    for t in p.headings:
        lvl = order[t]
        if prev and lvl > prev + 1:
            skips += 1
        prev = lvl

    def size(path):
        return len(read(path).encode()) if path else 0

    raw = size(HTML) + size(CSS) + size(JS)
    gz = sum(len(gzip.compress(read(x).encode(), 9)) for x in (HTML, CSS, JS) if x)

    tokens = dict(re.findall(r"--([a-z0-9-]+):\s*(#[0-9a-fA-F]{3,8})", c))
    bg = tokens.get("bg", "#ffffff")
    ink = tokens.get("ink", "#111111")
    muted = tokens.get("muted", ink)

    metrics = {
        "focus_visible_rules": len(re.findall(r":focus-visible", c)),
        "outline_removed_without_alt": len(re.findall(r"outline:\s*(?:none|0)", c)),
        "skip_link": int(p.has_skip),
        "dead_in_page_anchors": len(dead),
        "duplicate_ids": len(dup_ids),
        "heading_level_skips": skips,
        "h1": p.headings.count("h1"),
        "ext_blank_links": len(p.ext_blank),
        "ext_blank_missing_noopener": sum(
            1 for a in p.ext_blank if "noopener" not in (a.get("rel") or "")),
        "iframes": len(p.iframes),
        "iframes_missing_title": sum(1 for a in p.iframes if not a.get("title")),
        "iframes_missing_lazy": sum(1 for a in p.iframes if a.get("loading") != "lazy"),
        "reduced_motion_block": int("prefers-reduced-motion" in c),
        "reduced_motion_stops_smooth_scroll": int(bool(re.search(
            r"prefers-reduced-motion[^}]+\{[^}]*scroll-behavior:\s*auto", c, re.S))),
        "scroll_margin_for_fixed_nav": int(bool(re.search(
            r"scroll-margin-top|scroll-padding-top", c))),
        "rAF_loops": len(re.findall(r"requestAnimationFrame", j)),
        "js_reduced_motion_branch": int("prefers-reduced-motion" in j),
        "raw_kb": round(raw / 1024, 1),
        "gzip_kb": round(gz / 1024, 1),
        "contrast_ink_on_bg": contrast(ink, bg),
        "contrast_muted_on_bg": contrast(muted, bg),
    }
    if dup_ids:
        metrics["duplicate_id_list"] = dup_ids
    if dead:
        metrics["dead_anchor_list"] = dead
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
