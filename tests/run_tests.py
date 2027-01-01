#!/usr/bin/env python3
"""Omor Consortium website tests. Standard library only.

Run: python3 tests/run_tests.py
Covers routes plus relative links plus clean URLs plus truth copy plus
contrast plus the one-place base_url switch into a temp build.
"""
import json
import os
import re
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import build_site  # noqa: E402

PAGES = {
    "": "index.html",
    "about/": "about/index.html",
    "companies/": "companies/index.html",
    "foundation/": "foundation/index.html",
    "governance/": "governance/index.html",
    "news/": "news/index.html",
    "contact/": "contact/index.html",
}
passed = 0
failed = []


def check(name, condition, detail=""):
    global passed
    if condition:
        passed += 1
        print("PASS " + name)
    else:
        failed.append(name)
        print("FAIL " + name + (" :: " + str(detail) if detail else ""))


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def luminance(hex_color):
    h = hex_color.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    rgb = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def css_vars(css, selector):
    match = re.search(re.escape(selector) + r"\{(.*?)\}", css, re.S)
    body = match.group(1) if match else ""
    return dict(re.findall(r"(--[\w-]+):(#[0-9a-fA-F]{6})", body))


def internal_hrefs(html):
    hrefs = re.findall(r'(?:href|src)="([^"]+)"', html)
    return [h for h in hrefs if not h.startswith(("http://", "https://", "data:", "mailto:", "#"))]


def resolve(page_rel, href):
    target = href.split("#")[0].split("?")[0]
    anchor = href.split("#", 1)[1] if "#" in href else ""
    if target == "":
        return page_rel, anchor
    base_dir = os.path.dirname(page_rel)
    joined = os.path.normpath(os.path.join(base_dir, target))
    if target.endswith("/") or joined == ".":
        joined = os.path.join("" if joined == "." else joined, "index.html")
    return joined, anchor


def main():
    config = json.load(open(os.path.join(ROOT, "site.config.json"), encoding="utf-8"))
    base = config["base_url"].rstrip("/") + "/"
    check("config base_url present", bool(config.get("base_url")), config)
    check("config foundation_url live", bool(config.get("foundation_url")))
    check("config sister map has 13 entries", len(config.get("companies", {})) == 13)

    html_by_route = {}
    for route, rel in PAGES.items():
        exists = os.path.exists(os.path.join(ROOT, rel))
        check("route exists /" + route, exists, rel)
        if exists:
            html_by_route[route] = read(ROOT, rel)
    check("404 exists", os.path.exists(os.path.join(ROOT, "404.html")))
    check("robots exists", os.path.exists(os.path.join(ROOT, "robots.txt")))
    check("sitemap exists", os.path.exists(os.path.join(ROOT, "sitemap.xml")))

    titles, descriptions = [], []
    for route, html in html_by_route.items():
        title = re.search(r"<title>(.*?)</title>", html, re.S)
        desc = re.search(r'name="description" content="(.*?)"', html, re.S)
        titles.append(title.group(1) if title else "")
        descriptions.append(desc.group(1) if desc else "")
        check("title present /" + route, bool(title and title.group(1).strip()))
        check("description present /" + route, bool(desc and desc.group(1).strip()))
        canonical = re.search(r'rel="canonical" href="([^"]+)"', html)
        check("canonical from config /" + route,
              bool(canonical and canonical.group(1) == base + route),
              canonical.group(1) if canonical else "missing")
        og = re.search(r'property="og:url" content="([^"]+)"', html)
        check("og url from config /" + route, bool(og and og.group(1) == base + route))
        ld = re.search(r'application/ld\+json">(.*?)</script>', html, re.S)
        try:
            data = json.loads(ld.group(1)) if ld else {}
        except ValueError:
            data = {}
        check("json-ld parses with config url /" + route, data.get("url") == base, data)
        check("theme toggle /" + route, "data-theme-toggle" in html)
        check("skip link /" + route, "SkipLink" in html)
        check("slim footer /" + route, "SlimFooter" in html)
        check("share links carry config base /" + route,
              "share" in html.lower() and base.replace(":", "%3A").replace("/", "%2F") in html)
        check("no .html visible links /" + route,
              not re.search(r'href="[^"]*\.html', html))
        check("no root-absolute internal links /" + route,
              not re.search(r'(?:href|src)="/(?!/)', html))
    check("unique titles", len(set(titles)) == len(titles), titles)
    check("unique descriptions", len(set(descriptions)) == len(descriptions))

    # Relative link plus anchor resolution under local root.
    # The same relative shape resolves under the Pages project subpath.
    for route, html in html_by_route.items():
        page_rel = PAGES[route]
        for href in internal_hrefs(html):
            target, anchor = resolve(page_rel, href)
            full = os.path.join(ROOT, target)
            check("link resolves %s -> %s" % (route or "/", href), os.path.exists(full), target)
            if anchor and os.path.exists(full) and target.endswith(".html"):
                check("anchor exists %s -> %s" % (route or "/", href),
                      'id="%s"' % anchor in read(ROOT, target))

    home = html_by_route.get("", "")
    for marker in ["BUILDING", "BANGLADESH,", "Company.", "PLANNING STAGE", "IDEAS ONLY",
                   "A consortium", "in formation.", "Concepts outlined", "Capital committed",
                   "Venture concepts", "Sectors in scope", "Family-led consortium",
                   "Companies incorporated", "Future ventures, by name.",
                   "Twelve concepts for evaluation", "Farzana Foundation",
                   "Independent by design", "never owns charity funds",
                   "Investment principles", "Governance and reserved matters",
                   "Foundation pledge", "Sustainability and community", "Careers", "Contact",
                   "PARENT", "Explore companies", "Dhaka Bangladesh"]:
        check("home concept marker: " + marker, marker.lower() in home.lower())
    check("home company cards = 12", home.count('class="company-card"') == 12,
          home.count('class="company-card"'))
    for comp in build_site.COMPANIES:
        check("home lists " + comp[1], comp[1] in home)
    check("technogalaxy live link from config",
          config["companies"]["technogalaxy"] in home)
    check("gameverse live link from config", config["companies"]["gameverse"] in home)

    foundation = html_by_route.get("foundation/", "")
    for marker in ["independent charity", "separate accounts", "independent audit",
                   "only to Omor Consortium directly", "No\nsubsidiary connects",
                   "Ten percent of audited yearly", "after tax and lawful reserves",
                   "board-approved", "Loss years carry no forced transfer",
                   "Borrowing to donate is never", "Not stated"]:
        check("foundation marker: " + marker.replace("\n", " "),
              marker.lower() in foundation.lower())
    check("foundation independence on home", "independent" in home.lower())

    # Truth plus language scans across shipped text files.
    shipped = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        if ".git" in dirpath:
            continue
        for name in filenames:
            if name.endswith((".html", ".css", ".js", ".md", ".json", ".xml", ".txt", ".yml", ".py")):
                shipped.append(os.path.relpath(os.path.join(dirpath, name), ROOT))
    banned_events = ["halloween", "christmas"]
    placeholders = ["example.com", "example.invalid", "yourdomain", "lorem ipsum",
                    "omorconsortium.com", "TODO", "placeholder"]
    for rel in sorted(shipped):
        if rel == os.path.join("tests", "run_tests.py"):
            continue  # the test file names the banned strings it scans for
        text = read(ROOT, rel)
        check("comma rule " + rel, not re.search(r", (and|or|but) ", text))
        low = text.lower()
        for word in banned_events:
            check("event ban %s in %s" % (word, rel), word not in low)
        for word in placeholders:
            check("no placeholder %s in %s" % (word, rel), word.lower() not in low)

    css = read(ROOT, "assets/site.css")
    for token in ["--bg", "--surface", "--text", "--muted", "--accent", "--border", "--focus"]:
        check("token " + token, token in css)
    check("reduced motion", "prefers-reduced-motion" in css)
    check("focus visible", ":focus-visible" in css)
    check("tap targets 44px", "min-height:44px" in css)
    check("tv breakpoint", "min-width:1800px" in css)
    check("company grid 6 columns", "repeat(6,minmax(0,1fr))" in css)
    check("no fixed height clipping on cards", ".company-card{" in css
          and "height:100%" in css)
    dark = css_vars(css, ":root")
    light = dict(dark)
    light.update(css_vars(css, 'html[data-theme="light"]'))
    for theme, values in [("dark", dark), ("light", light)]:
        for fg, bgname in [("--text", "--bg"), ("--muted", "--bg"),
                           ("--text", "--surface"), ("--muted", "--surface")]:
            ratio = contrast(values[fg], values[bgname])
            check("contrast %s %s on %s = %.2f" % (theme, fg, bgname, ratio), ratio >= 4.5)

    sitemap = read(ROOT, "sitemap.xml")
    locs = re.findall(r"<loc>(.*?)</loc>", sitemap)
    check("sitemap exact routes from config", locs == [base + r for r in build_site.ROUTES], locs)
    robots = read(ROOT, "robots.txt")
    check("robots sitemap from config", ("Sitemap: " + base + "sitemap.xml") in robots)

    total = 0
    for rel in list(PAGES.values()) + ["404.html", "assets/site.css", "assets/site.js"]:
        total += os.path.getsize(os.path.join(ROOT, rel))
    print("html+css+js bytes =", total)
    check("performance budget under 250KB", total < 250_000, total)

    workflow = os.path.join(ROOT, ".github", "workflows", "pages.yml")
    check("pages workflow exists", os.path.exists(workflow))
    if os.path.exists(workflow):
        wf = read(ROOT, ".github/workflows/pages.yml")
        check("workflow deploys pages", "deploy-pages" in wf and "upload-pages-artifact" in wf)
        check("workflow runs tests first", "run_tests.py" in wf)

    # One-place base_url switch proof in a temp build.
    with tempfile.TemporaryDirectory() as tmp:
        switched = json.loads(json.dumps(config))
        switched["base_url"] = "https://example.invalid"
        build_site.build(tmp, switched)
        new_base = "https://example.invalid/"
        for route, rel in PAGES.items():
            html = read(tmp, rel)
            canonical = re.search(r'rel="canonical" href="([^"]+)"', html)
            check("switch canonical /" + route,
                  bool(canonical and canonical.group(1) == new_base + route))
            og = re.search(r'property="og:url" content="([^"]+)"', html)
            check("switch og /" + route, bool(og and og.group(1) == new_base + route))
            ld = re.search(r'application/ld\+json">(.*?)</script>', html, re.S)
            data = json.loads(ld.group(1)) if ld else {}
            check("switch json-ld /" + route, data.get("url") == new_base)
            check("switch share links /" + route,
                  "example.invalid" in html and "hriduan-workspace.github.io/omor-consortium" not in html)
            before = sorted(internal_hrefs(html_by_route[route]))
            after = sorted(internal_hrefs(html))
            check("switch internal links unchanged /" + route, before == after,
                  (before, after))
        temp_sitemap = read(tmp, "sitemap.xml")
        check("switch sitemap", new_base + "about/" in temp_sitemap
              and "hriduan-workspace.github.io" not in temp_sitemap)
        temp_robots = read(tmp, "robots.txt")
        check("switch robots", ("Sitemap: " + new_base + "sitemap.xml") in temp_robots
              and "hriduan-workspace.github.io" not in temp_robots)
        for dirpath, _dirs, filenames in os.walk(tmp):
            for name in filenames:
                text = open(os.path.join(dirpath, name), encoding="utf-8").read()
                check("switch no old base in " + name,
                      "hriduan-workspace.github.io/omor-consortium" not in text)

    print("\n%d passed, %d failed" % (passed, len(failed)))
    if failed:
        print("Failures:")
        for name in failed:
            print(" - " + name)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
