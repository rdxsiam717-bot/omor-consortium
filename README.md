# Omor Consortium website

Parent investment company website in planning stage. Ideas only. Nothing is incorporated
yet. Zero capital is committed. Version 2.5.0 rebuilt from scratch on 1 January 2027 to
match the approved Monolith premium concept exactly.

Live address after deployment: https://hriduan-workspace.github.io/omor-consortium/

## Locked design

Monolith premium. Dark theme uses black graphite with indigo plus electric cyan plus
amber gold hairlines. Light theme uses warm ivory with graphite plus indigo plus gold
hairlines. Content plus module order stay identical in both themes. Serif display type
pairs with clean sans body type. System font stacks only. Inline SVG arch plus blueprint
linework only. No external images. No external fonts. No trackers.

Header carries the gold monogram plus OMOR CONSORTIUM wordmark plus parent investment
company micro-label plus seven-item navigation plus pill theme toggle plus gold explore
button plus circular OC badge. Hero carries the monumental BUILDING BANGLADESH headline
with gradient final word plus glass planning panel plus stats strip. Twelve company cards
sit in a six-column grid on wide screens. The Foundation panel follows with independence
stated in full. Numbered sections run 01 to 08 with no gap. Section 05 covers the
Foundation pledge so the sequence stays coherent.

## Structure

- `/` home with hero plus stats plus companies plus Foundation plus numbered sections
- `/about/` principles plus planned ownership plus sustainability plus careers
- `/companies/` twelve venture profiles with planned holdings plus honest status
- `/foundation/` independent charity showcase plus ten percent pledge plus routes
- `/governance/` reserved matters plus audit design plus planned ownership
- `/news/` verified updates only. Honestly empty at planning stage
- `/contact/` honest contact page. Public details read Not stated today
- `404.html` custom not-found page with route search. Never linked in navigation

Clean directory URLs everywhere. No file-name links in navigation. Internal links stay
relative so the site works at a domain root plus under the GitHub Pages project subpath
with zero rewriting.

## One central base URL configuration

`site.config.json` at the repository root is the single source for every public URL.

```json
{
  "base_url": "https://hriduan-workspace.github.io/omor-consortium",
  "foundation_url": null,
  "companies": {
    "technogalaxy": "https://technogalaxy.tech/",
    "gameverse": "https://game-verse.live/",
    "unibuddy": null
  }
}
```

`build_site.py` reads this one file at build time. It drives canonical tags plus Open
Graph URLs plus Twitter URLs plus `sitemap.xml` plus the robots sitemap line plus JSON-LD
url fields plus share links. Sister-company links render from the same config map.
`null` means Not stated today. Internal links stay clean plus relative so they never need
rewriting.

## Custom domain later. The exact one-place change

Custom domain connection is skipped today by owner direction. When Hriduan is ready the
switch takes one edit plus one rebuild plus one redeploy.

1. Edit only `base_url` in `site.config.json`. Set it to the custom domain origin. Shape: `https://` followed by the real approved domain with no trailing path.
2. Set `foundation_url` plus sister-company URLs in the same file once those sites are
   live plus approved. Leave `null` wherever a URL is still Not stated.
3. Run `python3 build_site.py`. Every canonical plus social URL plus sitemap entry plus
   robots line plus JSON-LD url plus share link updates from that one value.
4. Run `python3 tests/run_tests.py`. The switch test proves the new base reaches every
   public URL field with internal relative links unchanged.
5. Add a `CNAME` file only if the GitHub Pages publishing source requires it. The Actions
   workflow in this repo does not require a committed CNAME file. Never guess this step.
6. In GitHub repository Settings open Pages. Set the custom domain there. Point DNS at
   GitHub Pages per GitHub guidance. Apex domains use A records to GitHub Pages addresses.
   Subdomains use a CNAME record to `hriduan-workspace.github.io`. Wait for the certificate.
   Then enforce HTTPS.
7. Push to `main` after Hriduan approves that update. The workflow rebuilds plus tests
   plus deploys. Verify live title plus canonical plus sitemap plus robots plus key routes
   plus theme parity plus mobile layout plus interlinks before reporting live.

Zero other edits are needed. That is the design promise of the central config.

## Local run

```bash
python3 build_site.py
python3 tests/run_tests.py
python3 -m http.server 8000
```

Then open `http://127.0.0.1:8000/`. Subpath check: serve the parent folder with this
folder named `omor-consortium` plus open `/omor-consortium/`.

## Tests

`tests/run_tests.py` uses the standard library only. Coverage includes routes plus
relative link resolution plus anchor resolution plus clean URLs plus unique metadata plus
JSON-LD parsing plus comma rule plus religious-event ban plus stand-in absence plus
Foundation independence plus pledge copy plus theme tokens plus contrast ratios plus
sitemap shape plus performance budget plus the temp-build base_url switch proof.

Performance budget: HTML plus CSS plus JavaScript under 250 KB. No external requests.

## Deployment boundary

Push plus GitHub Pages verification were authorised by Hriduan on 1 January 2027 for the
v2.5.0 rebuild update only. Every later update needs fresh approval before push. The
workflow `.github/workflows/pages.yml` rebuilds from `site.config.json` plus runs tests
plus deploys through GitHub Pages Actions on push to `main`. Pages source must be set to
GitHub Actions in repository Settings. Custom domain stays disconnected until Hriduan
directs otherwise.

## Interlink map

Omor Consortium is the central hub. TechnoGalaxy plus GameVerse link out to live websites
from the central config. Every other company links to its internal profile anchor with
website Not stated. Farzana Foundation connects only to the Consortium directly. Donate plus
event plus volunteer plus transparency routes point to Foundation page anchors with
external routes Not stated. Shared network footer lists all twelve companies with roles on
every page.

## Acceptance gates

Build passes. Tests pass with zero failures. Clean URL check passes. Dark plus light
module parity holds. Responsive behaviour covers mobile plus tablet plus laptop plus PC
plus TV widths. Accessibility checks cover keyboard path plus focus visibility plus
contrast plus reduced motion plus heading order. Screenshot verification in a real
browser remains an open gate. Hriduan approval is recorded before every push.
