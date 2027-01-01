# Omor Consortium website checkpoint v2.0.0

Date: 1 January 2027. Rebuilt from scratch to the approved Monolith premium concept under
Hriduan direction. Custom domain skipped today. Push plus GitHub Pages verification were
authorised for this rebuild update only.

## Weaknesses first

- Push refused with 403. The Muse GitHub App installation still does not include the
  omor-consortium repository. Nothing was pushed. Repository head verified unchanged at
  3266d9dac8d0b1aee872ad4b83e50eef02b97714 with stand-in README only. The Pages address
  https://hriduan-workspace.github.io/omor-consortium/ returns 404 today.
- Single tap needed from Hriduan: select omor-consortium for Muse access in the GitHub
  App installation. Then push plus read-back plus Pages verification proceed inside the
  same authorisation.
- No screenshot verification happened. No headless browser exists in this environment.
  Chromium plus Firefox plus Playwright were all checked plus absent. A CSS overlap audit
  was done instead. Cards use minmax grids with no fixed text heights. Header plus hero
  plus panels wrap through breakpoints. Visual proof in a real browser remains open.
- Contact details read Not stated. Foundation external routes read Not stated. Ten of
  twelve company websites read Not stated. Only TechnoGalaxy plus GameVerse link out.
- Concept light side diverges lower down with sample events. Sample content was excluded.
  Dark plus light parity wins with identical content plus module order in both themes.
- Local static server shows its own 404 body for unknown routes. GitHub Pages serves the
  custom 404 page after deployment. The 404 page rewrites its relative links at runtime
  when served under the project subpath.

## Rebuilt against the concept

- Header: gold monogram plus OMOR CONSORTIUM wordmark plus divider plus parent investment
  company micro-label plus Companies plus Foundation plus Events plus Governance plus
  Sustainability plus Careers plus Contact navigation with gold active underline plus pill
  Dark Light toggle plus gold gradient Explore companies button plus circular OC badge.
- Hero: eyebrow plus monumental serif BUILDING BANGLADESH COMPANY BY COMPANY headline with
  blue-to-gold gradient final word plus paraphrased subline plus gold plus indigo buttons
  plus family-led long-horizon Dhaka Bangladesh micro-row.
- Hero background: inline SVG architectural arch plus blueprint constellation linework in
  indigo plus cyan plus gold. Ivory variant in light theme. No external images.
- Glass panel: planning stage plus ideas only pill plus serif consortium in formation
  headline plus honest copy plus six sector rows tagged Concepts plus concepts outlined 12
  plus capital committed 0 plus gold progress hairline plus Our approach link.
- Stats strip: 12 venture concepts plus 06 sectors plus 01 family-led consortium plus 00
  companies incorporated plus shield planning note.
- Companies: 01 eyebrow plus Future ventures by name headline plus twelve cards in
  six-column grid with line icons plus roles plus sector tags plus arrows plus indexes.
- Foundation: 02 panel with monogram plus serif title plus independence box plus relief
  plus education plus clean water chips plus Donate plus Join event plus Volunteer plus
  Transparency reports buttons routing to Foundation anchors plus ten percent pledge.
- Numbered sections 03 to 08: investment principles plus governance plus Foundation
  pledge plus sustainability plus careers plus contact. Section 05 was added so the
  sequence carries no gap.
- Footer: copyright 2027 planning stage line plus Governance plus Sustainability plus
  Contact links plus Dhaka Bangladesh plus private consortium v2.0.0 planning stage plus
  shared network footer with all twelve companies.
- Inner pages reuse the exact header plus hero band plus card plus footer system with
  breadcrumbs plus unique SEO plus planning-honest structured data.

## One central base URL configuration

`site.config.json` holds `base_url` plus `foundation_url` plus the sister-company URL map.
Today `base_url` is https://hriduan-workspace.github.io/omor-consortium with foundation plus
ten company URLs null meaning Not stated. `build_site.py` renders canonical tags plus Open
Graph URLs plus Twitter URLs plus sitemap plus robots sitemap line plus JSON-LD urls plus
share links plus sister-company links from that one file. Internal links stay relative.

Later custom domain switch: edit only `base_url` in `site.config.json` to the approved
domain origin. Set `foundation_url` plus sister URLs in the same file once live. Run
`python3 build_site.py`. Run `python3 tests/run_tests.py`. Add a CNAME file only if the
Pages publishing source requires it. Set the custom domain in GitHub Pages Settings.
Point DNS per GitHub guidance. Enforce HTTPS after certificate issuance. Push after
Hriduan approval. Verify live. Zero other edits. Full steps live in README.

## Evidence

- Tests: 736 passed with 0 failures on the final tree including this checkpoint file.
- Contrast: dark text on background 17.76 to 1. Dark muted 12.60 to 1. Light text 14.42
  to 1. Light muted 7.61 to 1.
- Size: HTML plus CSS plus JavaScript 143181 bytes against a 250 KB budget.
- Local serving: all seven routes plus assets plus robots plus sitemap plus 404 page
  returned HTTP 200 at root. Subpath simulation under /omor-consortium/ also returned 200
  for home plus inner routes plus assets. Unknown route returned 404.
- Base switch proof: temp build with a different base_url switched canonical plus Open
  Graph plus sitemap plus robots plus JSON-LD plus share links with no old base remaining
  plus internal relative links unchanged. The test base never ships in the real tree.
- Comma rule grep clean across the shipped tree. Religious-event ban scan clean.
  Stand-in scan clean.

## Next improvements while waiting

- Real browser screenshot pass in both themes at five widths once a browser exists.
- Foundation external routes once the Foundation site is live plus approved.
- Company websites in the central config as each sister site launches.
- Custom domain switch through the one-place config change once Hriduan directs it.
