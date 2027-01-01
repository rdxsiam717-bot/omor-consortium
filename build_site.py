#!/usr/bin/env python3
"""Omor Consortium website generator v2.5.0. Standard library only.

Rebuilt from scratch on 1 January 2027 to match the approved Monolith
premium concept. Run: python3 build_site.py
Output: static routes beside this file. Relative links everywhere so the
site works at a local root plus under the GitHub Pages project subpath.
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://hriduan-workspace.github.io/omor-consortium/"
VERSION = "2.5.0"

# slug, name, role line, sector tag, icon key, leadership line, status, url
COMPANIES = [
    ("technogalaxy", "TechnoGalaxy", "Technology platforms with digital services", "TECHNOLOGY", "tech",
     "Mizan is named managing director with a planned 2 percent holding.", "Website live", "https://technogalaxy.tech/"),
    ("gameverse", "GameVerse", "Games with interactive entertainment", "TECHNOLOGY", "game",
     "Abrar is named managing director with a planned 2 percent holding.", "Website live", "https://game-verse.live/"),
    ("unibuddy", "UniBuddy", "Learning with student support", "EDUCATION", "edu",
     "The wife of Hamim is named managing director with a planned 2 percent holding.", "Concept stage", None),
    ("bijlibondhu", "BijliBondhu", "Energy access with smart power", "ENERGY", "energy",
     "Nazmul is named managing director with a planned 2 percent holding.", "Concept stage", None),
    ("auralyn", "Auralyn", "Audio plus media plus creative products", "TECHNOLOGY", "audio",
     "Porag is named managing director with a planned 2 percent holding.", "Concept stage", None),
    ("punom", "Punom", "Applied research with innovation", "RESEARCH", "research",
     "Hamim is named managing director of Punom Research And Development Ventures with a planned 2 percent holding.", "Concept stage", None),
    ("fawzia-agro", "Fawzia Agro", "Food with farming plus supply", "FOOD", "agro",
     "Fawzia holds a planned 10 percent of Fawzia Agro as a gift from the founder.", "Concept stage", None),
    ("prianta-boutique", "Prianta Boutique", "Lifestyle with retail plus design", "CONSUMER", "boutique",
     "Fawzia holds a planned 51 percent as a gift from the founder. The Consortium holds a planned 49 percent.", "Concept stage", None),
    ("saffron-dine", "Saffron Dine", "Food with hospitality", "FOOD", "dine",
     "The mother of the founder holds a planned 10 percent of Saffron Dine.", "Concept stage", None),
    ("dailybasket", "DailyBasket", "Everyday essentials with commerce", "CONSUMER", "basket",
     "The father of the founder holds a planned 10 percent of DailyBasket.", "Concept stage", None),
    ("swifthaul", "SwiftHaul", "Logistics with transport", "TRANSPORT", "haul",
     "Shorif is named managing director with a planned 2 percent holding. His wife is named operations manager with a planned 2 percent holding.", "Concept stage", None),
    ("lexbridge", "Lexbridge", "Legal access with advisory", "SERVICES", "legal",
     "Hridoy is named managing director with a planned 2 percent holding.", "Concept stage", None),
]

SECTORS = [
    ("Technology", "tech"), ("Energy", "energy"), ("Education", "edu"),
    ("Food", "agro"), ("Transport", "haul"), ("Research", "research"),
]

ICONS = {
    "tech": '<path d="M12 3l7 4v10l-7 4-7-4V7z"/><path d="M12 3v18M5 7l7 4 7-4"/>',
    "game": '<path d="M7 8h10a5 5 0 0 1 5 5v1a3 3 0 0 1-5.4 1.8L15 14H9l-1.6 1.8A3 3 0 0 1 2 14v-1a5 5 0 0 1 5-5z"/><path d="M8 11v3M6.5 12.5h3"/><circle cx="16" cy="11.5" r=".6"/><circle cx="18" cy="13.5" r=".6"/>',
    "edu": '<path d="M12 5L2 10l10 5 10-5z"/><path d="M6 12.5V17c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.5M22 10v6"/>',
    "energy": '<path d="M13 2L4 14h6l-1 8 9-12h-6z"/>',
    "audio": '<path d="M4 10v4M8 7v10M12 4v16M16 7v10M20 10v4"/>',
    "research": '<path d="M10 3h4M11 3v6l-5.5 9A2.4 2.4 0 0 0 7.6 21h8.8a2.4 2.4 0 0 0 2.1-3L13 9V3"/><path d="M8 15h8"/>',
    "agro": '<path d="M12 21V9"/><path d="M12 9C12 5 9 3 5 3c0 4 3 6 7 6zM12 13c0-4 3-6 7-6 0 4-3 6-7 6z"/>',
    "boutique": '<path d="M7 4h10l3 5-8 11L4 9z"/><path d="M4 9h16M12 20L8.5 9 12 4l3.5 5z"/>',
    "dine": '<path d="M4 17h16M5 17a7 7 0 0 1 14 0M12 10V8M10 8h4"/><path d="M3 20h18"/>',
    "basket": '<path d="M5 9h14l-1.5 10h-11z"/><path d="M8.5 9L12 4l3.5 5M9 13v3M12 13v3M15 13v3"/>',
    "haul": '<path d="M2 7h12v10H2zM14 10h4l4 4v3h-8"/><circle cx="6.5" cy="18.5" r="1.8"/><circle cx="17.5" cy="18.5" r="1.8"/>',
    "legal": '<path d="M12 4v16M7 20h10M12 6H5m7 0h7"/><path d="M5 6l-2.5 6a3.4 3.4 0 0 0 5 0zM19 6l-2.5 6a3.4 3.4 0 0 0 5 0z"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "heart": '<path d="M12 20s-7-4.3-9-9a5 5 0 0 1 9-3 5 5 0 0 1 9 3c-2 4.7-9 9-9 9z"/>',
    "book": '<path d="M5 4h13a1 1 0 0 1 1 1v15H6a1 1 0 0 1-1-1z"/><path d="M5 17a1 1 0 0 1 1-1h13"/>',
    "drop": '<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.7 3.8 9S14.5 18.4 12 21c-2.5-2.6-3.8-5.7-3.8-9S9.5 5.6 12 3z"/>',
}


def icon(key, cls="icon"):
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" '
            'aria-hidden="true" focusable="false">%s</svg>' % (cls, ICONS[key]))


MONOGRAM = ('<svg class="monogram" viewBox="0 0 48 56" fill="none" stroke="currentColor" '
            'stroke-width="2" aria-hidden="true" focusable="false">'
            '<path d="M24 3l15 7v36l-15 7L9 46V10z"/>'
            '<path d="M24 10l8 4v28l-8 4-8-4V14z"/>'
            '<path d="M24 18v20M17 24h14"/></svg>')

ARCH_SVG = """<svg class="arch-art" viewBox="0 0 900 640" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
<defs><linearGradient id="archGold" x1="0" y1="1" x2="1" y2="0">
<stop offset="0" stop-color="#2b3a9e"/><stop offset=".55" stop-color="#35c4e8"/><stop offset="1" stop-color="#e8bd63"/>
</linearGradient></defs>
<g fill="none" stroke="url(#archGold)" stroke-width="1.4" opacity=".8">
<path d="M430 640V300a150 190 0 0 1 300 0v340"/>
<path d="M465 640V315a115 155 0 0 1 230 0v325"/>
<path d="M500 640V330a80 120 0 0 1 160 0v310"/>
<path d="M395 640V330a185 230 0 0 1 370 0v310" opacity=".45"/>
<path d="M120 640V420h60v220M205 640V360h55v280M285 640V455h70v185" opacity=".55"/>
<path d="M40 640C300 520 560 470 900 380" opacity=".6"/>
<path d="M40 640C340 560 620 520 900 455" opacity=".35"/>
</g>
<g stroke="#7d8fe8" stroke-width=".7" opacity=".55">
<path d="M60 180L240 90l190 70 210-110 200 90M240 90l60 190 130-120M430 160l-40 220 250-90M640 50l60 240"/>
</g>
<g fill="#e8bd63">
<circle cx="60" cy="180" r="2.4"/><circle cx="240" cy="90" r="2.8"/><circle cx="430" cy="160" r="2.4"/>
<circle cx="640" cy="50" r="2.8"/><circle cx="840" cy="140" r="2.4"/><circle cx="300" cy="280" r="2"/>
<circle cx="700" cy="290" r="2"/><circle cx="390" cy="380" r="2"/>
</g>
<g fill="#35c4e8"><circle cx="150" cy="130" r="1.8"/><circle cx="540" cy="105" r="1.8"/><circle cx="770" cy="215" r="1.8"/></g>
</svg>"""


CSS = r"""
:root{
--bg:#05080f;--bg2:#081020;--surface:#0a1226;--surface2:#0d1730;
--text:#f6f1e3;--muted:#c6cde0;--accent:#e0b45c;--accent2:#35c4e8;
--indigo:#2b3a9e;--indigo-text:#aebcf5;--border:#33406b;--focus:#35c4e8;
--gold-grad:linear-gradient(120deg,#f0cd7e,#d9a94a 55%,#b9822e);
--btn-text:#1c1305;--glass:rgba(10,18,38,.78);--shadow:0 24px 60px rgba(0,0,0,.5);
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
--sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
--radius:14px;--wrap:1440px;
}
html[data-theme="light"]{
--bg:#f7f2e7;--bg2:#f1e9d8;--surface:#fffdf7;--surface2:#fbf6ea;
--text:#17203a;--muted:#3f4c6e;--accent:#8a5a12;--accent2:#1d4fa3;
--indigo:#24348f;--indigo-text:#24348f;--border:#d8c9a6;--focus:#1d4fa3;
--glass:rgba(255,253,247,.86);--shadow:0 24px 50px rgba(90,70,20,.16);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font-family:var(--sans);
font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:inherit}
img,svg{max-width:100%}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px;border-radius:4px}
.skip-link{position:absolute;left:1rem;top:-4rem;z-index:60;background:var(--gold-grad);
color:var(--btn-text);padding:.7rem 1.1rem;border-radius:0 0 10px 10px;font-weight:700;
transition:top .2s ease;text-decoration:none}
.skip-link:focus{top:0}
.wrap{max-width:var(--wrap);margin:0 auto;padding-left:clamp(1rem,4vw,3.5rem);
padding-right:clamp(1rem,4vw,3.5rem)}
/* Header */
.site-header{position:sticky;top:0;z-index:50;background:var(--glass);
backdrop-filter:blur(14px);border-bottom:1px solid var(--border)}
.header-row{display:flex;align-items:center;gap:1.1rem;min-height:76px;flex-wrap:wrap;
padding-top:.55rem;padding-bottom:.55rem}
.brand{display:flex;align-items:center;gap:.8rem;text-decoration:none;min-height:44px}
.monogram{width:34px;height:40px;color:var(--accent);flex:none}
.wordmark{font-family:var(--serif);line-height:1.05;letter-spacing:.14em}
.wordmark strong{display:block;font-size:1.35rem;font-weight:600}
.wordmark span{display:block;font-size:.62rem;letter-spacing:.34em;color:var(--muted)}
.brand-divider{width:1px;align-self:stretch;background:var(--border)}
.brand-micro{font-size:.58rem;letter-spacing:.22em;color:var(--muted);line-height:1.7;
text-transform:uppercase}
.main-nav{margin-left:auto;flex:none}
[id]{scroll-margin-top:96px}
.main-nav ul{display:flex;gap:1.35rem;list-style:none;margin:0;padding:0;flex-wrap:nowrap}
.main-nav a{text-decoration:none;font-size:.92rem;padding:.65rem .1rem;min-height:44px;
display:inline-flex;align-items:center;border-bottom:2px solid transparent}
.main-nav a:hover{color:var(--accent)}
.main-nav a[aria-current="page"]{border-bottom-color:var(--accent);color:var(--text);
font-weight:600}
.theme-toggle{display:inline-flex;align-items:center;gap:.45rem;min-height:44px;
padding:.45rem .95rem;border-radius:999px;border:1px solid var(--border);
background:var(--surface);color:var(--text);font:inherit;font-size:.88rem;cursor:pointer}
.theme-toggle:hover{border-color:var(--accent)}
.btn{display:inline-flex;align-items:center;gap:.55rem;min-height:48px;padding:.7rem 1.35rem;
border-radius:10px;text-decoration:none;font-weight:650;font-size:.95rem;
border:1px solid transparent;transition:transform .15s ease}
.btn:hover{transform:translateY(-1px)}
.btn-gold{background:var(--gold-grad);color:var(--btn-text)}
.btn-indigo{background:var(--indigo);color:#ffffff;border-color:var(--indigo)}
.btn-outline{background:transparent;color:var(--text);border-color:var(--border)}
.btn-outline:hover{border-color:var(--accent);color:var(--accent)}
.oc-badge{width:46px;height:46px;flex:none;border:1.5px solid var(--accent);border-radius:50%;
display:grid;place-items:center;font-family:var(--serif);letter-spacing:.08em;color:var(--accent)}
.nav-toggle{display:none;min-height:44px;padding:.5rem 1rem;border-radius:10px;
border:1px solid var(--border);background:var(--surface);color:var(--text);font:inherit;cursor:pointer}
/* Hero */
.hero{position:relative;overflow:hidden;background:
linear-gradient(90deg,rgba(4,7,20,.88) 0%,rgba(4,7,20,.55) 46%,rgba(4,7,20,.08) 78%),
image-set(url("hero-monolith-arch-city-dark-1280.webp") 1x,url("hero-monolith-arch-city-dark.webp") 2x) center right/cover no-repeat,var(--bg)}
html[data-theme="light"] .hero{background:
linear-gradient(90deg,rgba(250,246,236,.92) 0%,rgba(250,246,236,.62) 46%,rgba(250,246,236,.1) 78%),
image-set(url("hero-monolith-arch-city-light-1280.webp") 1x,url("hero-monolith-arch-city-light.webp") 2x) center right/cover no-repeat,var(--bg)}
.arch-art{position:absolute;inset:0;width:100%;height:100%;opacity:.85;pointer-events:none}
html[data-theme="light"] .arch-art{opacity:.4}
.hero-grid{position:relative;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(320px,.75fr);
gap:clamp(1.5rem,4vw,4rem);align-items:center;
padding-top:clamp(2.6rem,6vw,5.2rem);padding-bottom:clamp(2.2rem,5vw,4rem)}
.eyebrow{font-size:.78rem;letter-spacing:.3em;text-transform:uppercase;color:var(--accent);
margin:0 0 1.2rem;font-weight:650}
.eyebrow::before{content:"— "}
.hero h1{font-family:var(--serif);font-weight:600;text-transform:uppercase;
font-size:clamp(2.5rem,11vw,6.2rem);line-height:1.02;letter-spacing:.01em;margin:0 0 1.4rem}
.hero h1 .grad{background:linear-gradient(95deg,#3b6fe0,#35c4e8 38%,#e8bd63 82%);
-webkit-background-clip:text;background-clip:text;color:transparent}
html[data-theme="light"] .hero h1 .grad{background:linear-gradient(95deg,#24348f,#1d6fb8 40%,#b9822e 85%);
-webkit-background-clip:text;background-clip:text;color:transparent}
.hero-sub{font-size:clamp(1.02rem,1.5vw,1.22rem);color:var(--muted);max-width:34rem;margin:0 0 2rem}
.hero-actions{display:flex;gap:1rem;flex-wrap:wrap;margin-bottom:1.8rem}
.micro-row{display:flex;gap:1.4rem;flex-wrap:wrap;font-size:.72rem;letter-spacing:.24em;
text-transform:uppercase;color:var(--muted);margin:0;padding:0;list-style:none}
.micro-row li{display:flex;align-items:center;gap:.5rem}
.micro-row .dot{color:var(--accent)}
/* Glass planning panel */
.glass-panel{background:var(--glass);backdrop-filter:blur(16px);border:1px solid var(--border);
border-radius:18px;padding:clamp(1.3rem,2.4vw,2rem);box-shadow:var(--shadow)}
.panel-top{display:flex;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap}
.panel-eyebrow{font-size:.7rem;letter-spacing:.28em;text-transform:uppercase;color:var(--accent);margin:0}
.pill{display:inline-flex;align-items:center;gap:.4rem;font-size:.68rem;letter-spacing:.18em;
text-transform:uppercase;border:1px solid var(--accent);color:var(--accent);
border-radius:999px;padding:.32rem .75rem;font-weight:700}
.glass-panel h2{font-family:var(--serif);font-size:clamp(1.7rem,2.6vw,2.3rem);font-weight:600;
line-height:1.15;margin:1rem 0 .8rem}
.glass-panel p{color:var(--muted);margin:0 0 1.2rem}
.sector-rows{list-style:none;margin:0;padding:0}
.sector-rows li{display:flex;align-items:center;gap:.8rem;padding:.62rem 0;
border-top:1px solid var(--border);min-height:44px}
.sector-rows .icon{width:20px;height:20px;color:var(--accent);flex:none}
.sector-rows .tag{margin-left:auto;font-size:.78rem;color:var(--muted);letter-spacing:.08em}
.panel-foot{border-top:1px solid var(--border);margin-top:.4rem;padding-top:1rem}
.progress-line{height:2px;background:var(--border);border-radius:2px;margin:.7rem 0 1rem;overflow:hidden}
.progress-line span{display:block;height:100%;width:100%;background:var(--gold-grad)}
.panel-counts{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;
font-size:.85rem;color:var(--muted)}
.panel-counts strong{color:var(--text);font-family:var(--serif);font-size:1.05rem}
.text-link{color:var(--indigo-text);text-decoration:none;font-weight:650;
display:inline-flex;align-items:center;gap:.45rem;min-height:44px}
.text-link:hover{color:var(--accent)}
/* Stats strip */
.stats-strip{border-top:1px solid var(--border);border-bottom:1px solid var(--border);
background:var(--surface2)}
.stats-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) minmax(0,1.6fr)}
.stat{padding:1.4rem 1.2rem;border-left:1px solid var(--border)}
.stat:first-child{border-left:none;padding-left:0}
.stat .num{font-family:var(--serif);font-size:2.1rem;line-height:1;display:block}
.stat .label{color:var(--muted);font-size:.85rem;display:block;margin-top:.45rem}
.stat-note{display:flex;gap:.9rem;align-items:flex-start;padding:1.4rem 0 1.4rem 1.2rem;
border-left:1px solid var(--border);color:var(--muted);font-size:.9rem}
.stat-note .icon{width:26px;height:26px;color:var(--accent);flex:none;margin-top:.15rem}
.stat-note p{margin:0}
/* Sections */
.section{padding-top:clamp(2.8rem,6vw,4.8rem);padding-bottom:clamp(2.8rem,6vw,4.8rem)}
.section-head{display:flex;justify-content:space-between;align-items:flex-end;gap:1.5rem;
flex-wrap:wrap;margin-bottom:2rem}
.section-kicker{font-size:.8rem;color:var(--muted);margin:0 0 .3rem;font-family:var(--serif);
font-style:italic;font-size:1.05rem}
.section-num{font-size:.78rem;letter-spacing:.3em;color:var(--accent);text-transform:uppercase;
margin:0 0 .5rem;font-weight:650}
.section h2.title{font-family:var(--serif);font-size:clamp(2rem,3.6vw,3rem);font-weight:600;
margin:0;line-height:1.12}
.section-note{color:var(--muted);margin:0;display:flex;align-items:center;gap:.6rem}
.lede{color:var(--muted);max-width:46rem;font-size:1.05rem}
/* Company cards */
.company-grid{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:1rem;
list-style:none;margin:0;padding:0}
.company-card{position:relative;display:flex;flex-direction:column;gap:.55rem;height:100%;
background:linear-gradient(165deg,var(--surface2),var(--surface));
border:1px solid var(--border);border-radius:var(--radius);padding:1.15rem;
text-decoration:none;transition:border-color .15s ease}
.company-card:hover{border-color:var(--accent)}
.company-card .icon{width:30px;height:30px;color:var(--accent)}
.company-card .idx{position:absolute;top:1rem;right:1.1rem;font-size:.72rem;
color:var(--muted);letter-spacing:.14em}
.company-card h3{font-family:var(--serif);font-size:1.18rem;font-weight:600;margin:.2rem 0 0;
padding-right:1.6rem;line-height:1.25}
.company-card p{color:var(--muted);font-size:.88rem;margin:0;flex:1}
.card-foot{display:flex;align-items:center;justify-content:space-between;gap:.6rem;margin-top:.4rem}
.sector-tag{font-size:.64rem;letter-spacing:.2em;border:1px solid var(--border);
border-radius:6px;padding:.3rem .55rem;color:var(--muted);text-transform:uppercase}
.card-arrow{color:var(--accent);font-size:1.05rem}
/* Foundation panel */
.foundation-panel{position:relative;overflow:hidden;border:1px solid var(--accent);
border-radius:20px;padding:clamp(1.6rem,3.4vw,2.8rem);
background:radial-gradient(700px 340px at 92% 0%,rgba(43,58,158,.45),transparent 60%),
linear-gradient(160deg,var(--surface2),var(--surface))}
html[data-theme="light"] .foundation-panel{background:
radial-gradient(700px 340px at 92% 0%,rgba(36,52,143,.1),transparent 60%),
linear-gradient(160deg,var(--surface),var(--surface2))}
.foundation-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(300px,.85fr);
gap:clamp(1.5rem,3.5vw,3.5rem);align-items:start;position:relative}
.foundation-title{display:flex;align-items:center;gap:1rem;flex-wrap:wrap}
.foundation-title .monogram{width:40px;height:47px}
.foundation-panel h2{font-family:var(--serif);font-size:clamp(2rem,3.6vw,3rem);
font-weight:600;margin:0;line-height:1.1}
.foundation-sub{color:var(--muted);margin:.7rem 0 1.3rem}
.chips{display:flex;gap:.6rem;flex-wrap:wrap;list-style:none;margin:0 0 1.6rem;padding:0}
.chips li{display:inline-flex;align-items:center;gap:.5rem;border:1px solid var(--border);
border-radius:999px;padding:.5rem .95rem;font-size:.86rem;min-height:44px}
.chips .icon{width:17px;height:17px;color:var(--accent)}
.foundation-actions{display:flex;gap:.8rem;flex-wrap:wrap}
.independence-box{border:1px solid var(--border);border-radius:14px;padding:1.25rem 1.35rem;
background:var(--glass);display:flex;gap:1rem;align-items:flex-start}
.independence-box .icon{width:28px;height:28px;color:var(--accent);flex:none;margin-top:.2rem}
.independence-box p{margin:0;color:var(--muted)}
.independence-box strong{color:var(--text)}
.pledge-line{margin-top:1.2rem;border-top:1px solid var(--border);padding-top:1.1rem;
color:var(--muted)}
.pledge-line strong{color:var(--accent);font-family:var(--serif);font-size:1.5rem}
/* Numbered columns */
.numbered-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;
border-top:1px solid var(--border)}
.numbered-cell{padding:1.8rem 1.6rem;border-bottom:1px solid var(--border)}
.numbered-cell .n{font-family:var(--serif);font-size:2rem;color:var(--accent);line-height:1}
.numbered-cell h3{font-family:var(--serif);font-size:1.3rem;font-weight:600;margin:.7rem 0 .55rem}
.numbered-cell p{color:var(--muted);margin:0 0 .6rem}
/* Inner pages */
.page-band{position:relative;overflow:hidden;background:
radial-gradient(800px 420px at 85% 0%,rgba(43,58,158,.45),transparent 62%),
linear-gradient(160deg,var(--bg2),var(--bg) 75%);
border-bottom:1px solid var(--border)}
html[data-theme="light"] .page-band{background:
radial-gradient(800px 420px at 85% 0%,rgba(36,52,143,.1),transparent 62%),
linear-gradient(160deg,var(--bg2),var(--bg) 75%)}
.page-band-inner{position:relative;padding-top:clamp(2.4rem,5vw,4rem);
padding-bottom:clamp(2rem,4vw,3.2rem)}
.breadcrumbs{font-size:.85rem;color:var(--muted);margin:0 0 1.4rem}
.breadcrumbs ol{display:flex;gap:.55rem;list-style:none;margin:0;padding:0;flex-wrap:wrap}
.breadcrumbs a{color:var(--muted);text-decoration:none;padding:.35rem 0;display:inline-block}
.breadcrumbs a:hover{color:var(--accent)}
.page-band h1{font-family:var(--serif);font-weight:600;font-size:clamp(2.4rem,5vw,4.2rem);
line-height:1.06;margin:0 0 1rem;max-width:52rem}
.prose{max-width:52rem}
.prose h2{font-family:var(--serif);font-size:1.9rem;font-weight:600;margin:2.4rem 0 .8rem}
.prose h3{font-family:var(--serif);font-size:1.35rem;font-weight:600;margin:1.8rem 0 .6rem}
.prose p,.prose li{color:var(--muted)}
.prose strong{color:var(--text)}
.card-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem}
.info-card{background:linear-gradient(165deg,var(--surface2),var(--surface));
border:1px solid var(--border);border-radius:var(--radius);padding:1.4rem}
.info-card .icon{width:28px;height:28px;color:var(--accent)}
.info-card h3{font-family:var(--serif);font-size:1.25rem;font-weight:600;margin:.7rem 0 .5rem}
.info-card p{color:var(--muted);margin:0}
table.ownership{min-width:560px;width:100%;border-collapse:collapse;margin:1.2rem 0}
table.ownership th,table.ownership td{text-align:left;padding:.85rem 1rem;
border-bottom:1px solid var(--border);vertical-align:top}
table.ownership th{font-size:.74rem;letter-spacing:.2em;text-transform:uppercase;color:var(--accent)}
table.ownership td{color:var(--muted)}
table.ownership td:first-child{color:var(--text);font-weight:600}
.table-scroll{overflow-x:auto}
.company-detail{border:1px solid var(--border);border-radius:var(--radius);
padding:1.5rem;background:linear-gradient(165deg,var(--surface2),var(--surface))}
.company-detail h3{font-family:var(--serif);font-size:1.45rem;font-weight:600;margin:.6rem 0 .5rem}
.company-detail p{color:var(--muted);margin:.35rem 0}
.detail-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1rem}
.status-pill{display:inline-block;font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;
border:1px solid var(--accent);color:var(--accent);border-radius:999px;padding:.28rem .7rem;
font-weight:700}
.steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1rem;list-style:none;
margin:1.4rem 0;padding:0}
.steps li{border:1px solid var(--border);border-radius:var(--radius);padding:1.3rem;
background:var(--surface)}
.steps .n{font-family:var(--serif);font-size:1.7rem;color:var(--accent)}
.steps h3{font-family:var(--serif);font-size:1.15rem;margin:.5rem 0 .45rem;font-weight:600}
.steps p{color:var(--muted);margin:0;font-size:.93rem}
.notice{border:1px solid var(--accent);border-radius:var(--radius);padding:1.3rem 1.5rem;
background:var(--surface2);color:var(--muted)}
.notice strong{color:var(--text)}
/* Footer */
.site-footer{border-top:1px solid var(--border);background:var(--bg2);margin-top:0}
.network{padding-top:2.6rem;padding-bottom:2rem}
.network h2{font-size:.76rem;letter-spacing:.3em;text-transform:uppercase;color:var(--accent);
margin:0 0 1.3rem}
.network-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1.1rem 2rem;
list-style:none;margin:0;padding:0}
.network-grid a{text-decoration:none;display:block;padding:.3rem 0;min-height:44px}
.network-grid .name{font-family:var(--serif);font-size:1.05rem;display:block}
.network-grid a:hover .name{color:var(--accent)}
.network-grid .role{color:var(--muted);font-size:.82rem;display:block}
.footer-bar{border-top:1px solid var(--border);padding-top:1.2rem;padding-bottom:1.6rem;
display:flex;gap:1.2rem 2.4rem;flex-wrap:wrap;align-items:center;
font-size:.85rem;color:var(--muted)}
.footer-bar nav{display:flex;gap:1.4rem;flex-wrap:wrap}
.footer-bar a{color:var(--muted);text-decoration:none;padding:.5rem 0;display:inline-block}
.footer-bar a:hover{color:var(--accent)}
.footer-bar .spacer{flex:1}
.share-row{display:flex;gap:1.1rem;flex-wrap:wrap}
.share-row a{color:var(--muted);text-decoration:none;padding:.5rem 0;display:inline-block;min-height:44px}
.share-row a:hover{color:var(--accent)}
/* Reveal */
.js .reveal{opacity:0;transform:translateY(14px);transition:opacity .6s ease,transform .6s ease}
.js .reveal.in{opacity:1;transform:none}
/* Responsive */
@media (max-width:1280px){.company-grid{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:1240px){
.nav-toggle{display:inline-flex;align-items:center}
.main-nav{display:none;width:100%;order:5}
.main-nav.open{display:block;position:absolute;top:100%;left:0;right:0;max-height:calc(100dvh - 76px);overflow:auto;background:var(--glass);backdrop-filter:blur(14px);border-bottom:1px solid var(--border);padding:0 clamp(1rem,4vw,3.5rem)}
.main-nav ul{flex-direction:column;gap:.2rem;padding:.6rem 0}
.main-nav a{width:100%}
}
@media (max-width:1100px){
.hero-grid{grid-template-columns:minmax(0,1fr)}
.glass-panel{max-width:560px;margin-inline:auto;width:100%}
.stats-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.stat-note{grid-column:1/-1;border-left:none;padding-left:0;border-top:1px solid var(--border)}
.stat:nth-child(odd){border-left:none;padding-left:0}
.stat:nth-child(n+3){border-top:1px solid var(--border)}
.foundation-grid{grid-template-columns:minmax(0,1fr)}
.numbered-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.card-grid,.steps{grid-template-columns:repeat(2,minmax(0,1fr))}
.network-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
.brand-micro,.brand-divider{display:none}
}
@media (max-width:900px){
.company-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
.header-row{gap:.7rem}
.oc-badge{display:none}
}
@media (max-width:640px){
.company-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.numbered-grid,.card-grid,.steps,.detail-grid{grid-template-columns:minmax(0,1fr)}
.network-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.stats-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
.stat{padding:1.1rem .8rem}
.hero-actions .btn{flex:1;justify-content:center}
.wordmark strong{font-size:1.12rem}
.site-header .btn-gold{display:none}
.footer-bar .spacer{display:none}
.arch-art{opacity:.35}
.hero{background-position:center}
}
@media (max-width:420px){.company-grid{grid-template-columns:minmax(0,1fr)}}
@media (min-width:1800px){
:root{--wrap:1680px}
html{font-size:18px}
}

/* Concept density pass v2.2.0 */
.header-row{min-height:62px;gap:.85rem;padding-top:.35rem;padding-bottom:.35rem}
.monogram{width:28px;height:33px}.wordmark strong{font-size:1.12rem}
.wordmark span{font-size:.52rem}.brand-micro{font-size:.5rem;line-height:1.55}
.main-nav ul{gap:1.05rem}.main-nav a{font-size:.85rem;padding:.5rem .05rem}
.theme-toggle{min-height:38px;padding:.35rem .8rem;font-size:.82rem}
.site-header .btn{min-height:40px;padding:.5rem 1rem;font-size:.86rem;border-radius:8px}
.oc-badge{width:40px;height:40px;font-size:.85rem}
.hero-grid{grid-template-columns:minmax(0,1.45fr) minmax(300px,.62fr);
padding-top:clamp(1.8rem,3.6vw,3.2rem);padding-bottom:clamp(1.6rem,3vw,2.6rem);gap:clamp(1.2rem,3vw,3rem)}
.hero h1{font-size:clamp(2.4rem,5.2vw,4.7rem);line-height:1.04;margin-bottom:1rem}
.hero-sub{font-size:1rem;max-width:30rem;margin-bottom:1.3rem}
.hero-actions{margin-bottom:1.1rem}.hero .btn{min-height:44px;padding:.6rem 1.15rem}
.glass-panel{max-width:430px;justify-self:end;width:100%;padding:1.25rem 1.35rem;border-radius:14px}
.glass-panel h2{font-size:1.55rem;margin:.7rem 0 .5rem}
.glass-panel p{font-size:.92rem;margin-bottom:.7rem}
.sector-rows li{padding:.38rem 0;min-height:36px;font-size:.9rem}
.panel-foot{padding-top:.7rem}
html[data-theme="light"] .hero h1 .grad{background:linear-gradient(95deg,#24348f,#1d6fb8 45%,#b9822e 90%);
-webkit-background-clip:text;background-clip:text}
.stat{padding:.85rem 1rem}.stat .num{font-size:1.65rem}
.stat .label{font-size:.78rem;margin-top:.25rem}
.stat-note{padding:.85rem 0 .85rem 1rem;font-size:.82rem}
.section{padding-top:clamp(1.8rem,3.6vw,3rem);padding-bottom:clamp(1.8rem,3.6vw,3rem)}
.section-head{margin-bottom:1.2rem}
.section h2.title{font-size:clamp(1.6rem,2.6vw,2.2rem)}
.company-grid{gap:.65rem}
.company-card{padding:.85rem;gap:.35rem;border-radius:10px}
.company-card .icon{width:22px;height:22px}
.company-card h3{font-size:1rem}
.company-card p{font-size:.8rem;line-height:1.45}
.sector-tag{border-radius:999px;font-size:.58rem;padding:.22rem .5rem}
.foundation-panel{padding:clamp(1.2rem,2.4vw,1.9rem);border-radius:16px}
.foundation-panel h2{font-size:clamp(1.7rem,2.8vw,2.3rem)}
.chips{margin-bottom:1rem}.chips li{min-height:38px;padding:.4rem .8rem;font-size:.82rem}
.foundation-actions{gap:.55rem}.foundation-actions .btn{min-height:42px;padding:.55rem 1rem;font-size:.88rem}
.numbered-grid{grid-template-columns:repeat(5,minmax(0,1fr))}
.numbered-cell{padding:1.1rem 1rem}.numbered-cell .n{font-size:1.55rem}
.numbered-cell h3{font-size:1.05rem;margin:.45rem 0 .35rem}
.numbered-cell p{font-size:.88rem}
.footer-bar{border-top:none;padding-top:.9rem;padding-bottom:1rem;font-size:.8rem;gap:.8rem 1.6rem}
@media (max-width:1100px){.glass-panel{justify-self:center}.numbered-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:640px){.numbered-grid{grid-template-columns:minmax(0,1fr)}}

/* Concept compression pass v2.3.0 */
.hero-grid{padding-top:clamp(1.4rem,2.6vw,2.4rem);padding-bottom:clamp(1.2rem,2.2vw,2rem)}
.hero h1{font-size:clamp(2.3rem,4.6vw,4.2rem);margin-bottom:.85rem}
.eyebrow{margin-bottom:.85rem}.hero-sub{margin-bottom:1rem}
.hero-actions{margin-bottom:.85rem}
.glass-panel{max-width:400px;padding:1.05rem 1.2rem}
.glass-panel h2{font-size:1.38rem}
.sector-rows li{min-height:32px;padding:.28rem 0;font-size:.86rem}
.stat{padding:.65rem .9rem}.stat .num{font-size:1.45rem}
.stat-note{padding:.65rem 0 .65rem 1rem}
.section-head{margin-bottom:.9rem}
.company-card{padding:.75rem}.company-card p{font-size:.78rem}
.foundation-grid{grid-template-columns:minmax(0,1.35fr) minmax(280px,.65fr)}
.foundation-actions{flex-wrap:nowrap}
.foundation-actions .btn{font-size:.82rem;padding:.5rem .8rem;white-space:nowrap}
.footer-bar{flex-wrap:nowrap;white-space:nowrap;gap:.7rem 1.1rem;font-size:.76rem;
padding-top:.75rem;padding-bottom:.85rem}
.footer-bar nav{gap:1rem}.share-row{gap:.9rem;flex-wrap:nowrap}
html[data-theme="light"] .arch-art{opacity:.16}
html[data-theme="light"] .glass-panel{background:rgba(255,253,247,.72)}
@media (max-width:1100px){.foundation-grid{grid-template-columns:minmax(0,1fr)}
.foundation-actions{flex-wrap:wrap}.footer-bar{flex-wrap:wrap;white-space:normal}}

/* Concept finish pass v2.3.1 */
.numbered-grid{grid-template-columns:repeat(6,minmax(0,1fr))}
.numbered-cell{padding:1rem .8rem}.numbered-cell h3{font-size:.98rem}
.numbered-cell p{font-size:.82rem}
.progress-line{margin:.45rem 0 .55rem}
html[data-theme="light"] .arch-art{opacity:.07}
html[data-theme="light"] .glass-panel{background:rgba(255,253,247,.55);
border-color:#c9b384}
html[data-theme="light"] .company-card{border-color:#cdbb92}
@media (max-width:1100px){.numbered-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:640px){.numbered-grid{grid-template-columns:minmax(0,1fr)}}

/* Hub directory v2.4.0 */
.btn-small{min-height:40px;padding:.5rem .95rem;font-size:.85rem}
.directory-list{list-style:none;margin:1.4rem 0 0;padding:0;border-top:1px solid var(--border)}
.directory-row{display:grid;grid-template-columns:minmax(0,1.6fr) auto auto auto;gap:1rem;
align-items:center;padding:.85rem 0;border-bottom:1px solid var(--border)}
.directory-row h3{font-family:var(--serif);font-size:1.08rem;margin:0;font-weight:600}
.directory-row p{color:var(--muted);margin:.15rem 0 0;font-size:.88rem}
.directory-state{color:var(--muted);font-size:.82rem;white-space:nowrap}
.diagram{margin-top:1.4rem;border:1px solid var(--border);border-radius:16px;
padding:1.4rem;background:linear-gradient(160deg,var(--surface2),var(--surface))}
.diagram-top{max-width:420px;margin:0 auto;text-align:center;border:1px solid var(--accent);
border-radius:12px;padding:1rem;font-family:var(--serif);font-size:1.25rem}
.diagram-top span,.diagram-grid span,.diagram-side span{display:block;font-family:var(--sans);
font-size:.82rem;color:var(--muted);margin-top:.35rem}
.diagram-line{width:1px;height:28px;background:var(--accent);margin:0 auto}
.diagram-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.8rem}
.diagram-grid>div,.diagram-side>div{border:1px solid var(--border);border-radius:12px;
padding:.95rem;font-family:var(--serif);font-size:1.02rem}
.diagram-side{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.8rem;margin-top:.8rem}
@media (max-width:760px){.directory-row{grid-template-columns:minmax(0,1fr) auto}
.directory-state{display:none}.diagram-grid,.diagram-side{grid-template-columns:minmax(0,1fr)}}

/* SwiftHaul approved logo v2.4.3 */
.brand-logo{display:inline-block;width:44px;height:44px;border-radius:10px;overflow:hidden;flex:none}
.brand-logo img{width:100%;height:100%;object-fit:cover;display:block}
.brand-logo .logo-light{display:none}
html[data-theme="light"] .brand-logo .logo-dark{display:none}
html[data-theme="light"] .brand-logo .logo-light{display:block}
.directory-name{display:flex;align-items:center;gap:.85rem;min-width:0}
.directory-logo{width:40px;height:40px}

/* Every website logo v2.5.0 */
.company-card .brand-logo{width:46px;height:46px;background:var(--surface2)}
.brand-logo img{object-fit:contain}
.company-card .brand-logo img,.directory-logo img{padding:2px}
::selection{background:#d9a94a;color:#1c1305}
@media print{.site-header,.theme-toggle,.nav-toggle,.skip-link{display:none!important}
body{background:#fff;color:#000}.hero{background:none!important}
a{text-decoration:none}section{break-inside:avoid}}
@media (prefers-reduced-motion:reduce){
html{scroll-behavior:auto}
*,*::before,*::after{transition:none!important;animation:none!important}
.js .reveal{opacity:1;transform:none}
}
"""


JS = r"""
(function(){
"use strict";
document.documentElement.classList.add("js");
var KEY="omor-consortium-theme";
function current(){return document.documentElement.getAttribute("data-theme")||"dark";}
function paint(){
  var t=current();
  document.querySelectorAll("[data-theme-toggle]").forEach(function(b){
    b.setAttribute("aria-pressed",t==="light"?"true":"false");
    b.setAttribute("aria-label",t==="light"?"Switch to dark theme":"Switch to light theme");
    var meta=document.querySelector('meta[name="theme-color"]');
    if(meta){meta.setAttribute("content",t==="light"?"#f7f2e7":"#05080f");}
    var label=b.querySelector("[data-theme-label]");
    if(label){label.textContent=t==="light"?"Light":"Dark";}
  });
}
document.querySelectorAll("[data-theme-toggle]").forEach(function(b){
  b.addEventListener("click",function(){
    var next=current()==="light"?"dark":"light";
    document.documentElement.setAttribute("data-theme",next);
    try{localStorage.setItem(KEY,next);}catch(e){}
    paint();
  });
});
paint();
var navToggle=document.querySelector("[data-nav-toggle]");
var nav=document.getElementById("main-nav");
if(navToggle&&nav){
  navToggle.addEventListener("click",function(){
    var open=nav.classList.toggle("open");
    navToggle.setAttribute("aria-expanded",open?"true":"false");
  });
  nav.addEventListener("click",function(e){
    if(e.target.closest("a")){nav.classList.remove("open");
      navToggle.setAttribute("aria-expanded","false");}
  });
  document.addEventListener("keydown",function(e){
    if(e.key==="Escape"&&nav.classList.contains("open")){
      nav.classList.remove("open");
      navToggle.setAttribute("aria-expanded","false");navToggle.focus();}
  });
}
var reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var items=document.querySelectorAll(".reveal");
if(reduced||!("IntersectionObserver" in window)){
  items.forEach(function(el){el.classList.add("in");});
}else{
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target);}
    });
  },{threshold:.12});
  items.forEach(function(el){io.observe(el);});
}
document.querySelectorAll("[data-year]").forEach(function(el){
  el.textContent=String(new Date().getFullYear());});
var search=document.querySelector("[data-route-search]");
if(search){
  search.addEventListener("input",function(){
    var q=search.value.toLowerCase();
    document.querySelectorAll("[data-route-item]").forEach(function(li){
      li.style.display=li.textContent.toLowerCase().indexOf(q)>-1?"":"none";
    });
  });
}
})();
"""

HEAD_SCRIPT = ("<script>(function(){try{var t=localStorage.getItem('omor-consortium-theme');"
               "if(t!=='light'&&t!=='dark'){t=window.matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';}"
               "document.documentElement.setAttribute('data-theme',t);}catch(e){"
               "document.documentElement.setAttribute('data-theme','dark');}})();</script>")

NAV = [
    ("Companies", "companies/", "companies"),
    ("Foundation", "foundation/", "foundation"),
    ("Events", "foundation/#events", "events"),
    ("Governance", "governance/", "governance"),
    ("Sustainability", "about/#sustainability", "sustainability"),
    ("Careers", "about/#careers", "careers"),
    ("Contact", "contact/", "contact"),
]

ROUTES = ["", "about/", "companies/", "foundation/", "governance/", "news/", "contact/"]


def esc(text):
    return (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def company_url(config, slug):
    return (config.get("companies") or {}).get(slug)


def head(prefix, route, title, description, config):
    base = config["base_url"].rstrip("/") + "/"
    canonical = base + route
    ld = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Omor Consortium",
        "url": base,
        "description": ("Parent investment company in planning stage. Ideas only at this stage. "
                        "Nothing is incorporated yet. Zero capital is committed."),
        "logo": base + "assets/icon-512.png",
        "image": base + "assets/hero-monolith-arch-city-dark.webp",
        "address": {"@type": "PostalAddress", "addressLocality": "Dhaka", "addressCountry": "BD"},
    }
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Omor Consortium">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{base}assets/hero-monolith-arch-city-dark.webp">
<meta property="og:image:width" content="2560">
<meta property="og:image:height" content="1440">
<meta property="og:image:alt" content="Omor Consortium Monolith arch and Dhaka skyline linework">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{base}assets/hero-monolith-arch-city-dark.webp">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="color-scheme" content="dark light">
<meta name="theme-color" content="#05080f">
<link rel="manifest" href="{prefix}manifest.webmanifest">
<link rel="apple-touch-icon" href="{prefix}assets/icon-512.png">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
{HEAD_SCRIPT}
<link rel="stylesheet" href="{prefix}assets/site.css">
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
<a class="skip-link" href="#main" data-component="SkipLink">Skip to main content</a>
"""


def header(prefix, active):
    items = []
    for label, href, key in NAV:
        current = ' aria-current="page"' if key == active else ""
        items.append(f'<li><a href="{prefix}{href}"{current}>{label}</a></li>')
    return f"""<header class="site-header" data-component="SiteHeader">
<div class="wrap header-row">
<a class="brand" href="{prefix if prefix else './'}" aria-label="Omor Consortium home">
{MONOGRAM}
<span class="wordmark"><strong>OMOR</strong><span>CONSORTIUM</span></span>
<span class="brand-divider" aria-hidden="true"></span>
<span class="brand-micro">Parent<br>Investment<br>Company</span>
</a>
<button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="main-nav">Menu</button>
<nav class="main-nav" id="main-nav" aria-label="Main navigation"><ul>{''.join(items)}</ul></nav>
<button class="theme-toggle" type="button" data-theme-toggle data-component="ThemeToggle" aria-pressed="false" aria-label="Switch to light theme"><span aria-hidden="true">◐</span><span data-theme-label>Dark</span></button>
<a class="btn btn-gold" href="{prefix}companies/">Explore companies <span aria-hidden="true">→</span></a>
<span class="oc-badge" aria-hidden="true">OC</span>
</div>
</header>
"""


def share_row(route, config):
    from urllib.parse import quote
    base = config["base_url"].rstrip("/") + "/"
    url = quote(base + route, safe="")
    text = quote("Omor Consortium. Parent investment company in planning stage.", safe="")
    links = [
        ("Share on X", f"https://twitter.com/intent/tweet?url={url}&amp;text={text}"),
        ("Share on Facebook", f"https://www.facebook.com/sharer/sharer.php?u={url}"),
        ("Share on LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={url}"),
    ]
    items = "".join(f'<a href="{href}" rel="noopener" target="_blank">{label}</a>' for label, href in links)
    return f'<nav class="share-row" aria-label="Share this page">{items}</nav>'


def footer(prefix, route, config):
    return f"""<footer class="site-footer" data-component="SlimFooter">
<div class="wrap footer-bar">
<span>© <span data-year>2027</span> Omor Consortium — planning stage. Ideas only.</span>
<nav aria-label="Footer navigation">
<a href="{prefix}governance/">Governance</a>
<a href="{prefix}about/#sustainability">Sustainability</a>
<a href="{prefix}contact/">Contact</a>
</nav>
{share_row(route, config)}
<span class="spacer"></span>
<span>Dhaka Bangladesh</span>
<span>Private consortium · v{VERSION} · Planning stage</span>
</div>
</footer>
<script src="{prefix}assets/site.js" defer></script>
</body>
</html>
"""


def breadcrumbs(prefix, trail):
    items = [f'<li><a href="{prefix if prefix else "./"}">Home</a></li>']
    for label, href in trail[:-1]:
        items.append(f'<li aria-hidden="true">/</li><li><a href="{prefix}{href}">{label}</a></li>')
    items.append(f'<li aria-hidden="true">/</li><li aria-current="page">{trail[-1][0]}</li>')
    return ('<nav class="breadcrumbs" aria-label="Breadcrumb" data-component="Breadcrumbs">'
            f'<ol>{"".join(items)}</ol></nav>')


def page_band(prefix, eyebrow, title, lede, trail):
    return f"""<div class="page-band">{ARCH_SVG}
<div class="wrap page-band-inner">
{breadcrumbs(prefix, trail)}
<p class="eyebrow">{eyebrow}</p>
<h1>{title}</h1>
<p class="lede">{lede}</p>
</div></div>
"""


def swifthaul_logo(prefix, cls="brand-logo"):
    return (f'<span class="{cls}">'
            f'<img class="logo-dark" src="{prefix}assets/swifthaul-logo-dark.webp" '
            f'alt="SwiftHaul logo" width="1090" height="1165" loading="lazy">'
            f'<img class="logo-light" src="{prefix}assets/swifthaul-logo-light.webp" '
            f'alt="SwiftHaul logo" width="1165" height="1165" loading="lazy"></span>')



LOGO_FILES = {
    "technogalaxy": "logos/technogalaxy.svg", "gameverse": "logos/gameverse.webp",
    "unibuddy": "logos/unibuddy.svg", "bijlibondhu": "logos/bijlibondhu.svg",
    "auralyn": "logos/auralyn.svg", "punom": "logos/punom.svg",
    "fawzia-agro": "logos/fawzia-agro.svg", "prianta-boutique": "logos/prianta-boutique.svg",
    "saffron-dine": "logos/saffron-dine.svg", "dailybasket": "logos/dailybasket.svg",
    "lexbridge": "logos/lexbridge.svg", "community-complex": "logos/community-complex.svg",
    "farzana-foundation": "logos/farzana-foundation.svg",
}


def brand_logo(prefix, slug, name, cls="brand-logo"):
    if slug == "swifthaul":
        return swifthaul_logo(prefix, cls)
    f = LOGO_FILES.get(slug)
    if not f:
        return ""
    return (f'<span class="{cls}"><img src="{prefix}assets/{f}" '
            f'alt="{name} logo" loading="lazy"></span>')



def company_cards(prefix, config):
    cards = []
    for i, (slug, name, role, sector, ic, lead, status, _url) in enumerate(COMPANIES, 1):
        url = company_url(config, slug)
        href = url if url else f"{prefix}companies/#{slug}"
        rel = ' rel="noopener" target="_blank"' if url else ""
        mark = brand_logo(prefix, slug, name)
        cards.append(f"""<li><a class="company-card" href="{href}"{rel}>
<span class="idx">{i:02d}</span>{mark}
<h3>{name}</h3><p>{role}</p>
<span class="card-foot"><span class="sector-tag">{sector}</span>
<span class="card-arrow" aria-hidden="true">→</span></span></a></li>""")
    return "".join(cards)


def foundation_panel(prefix, config):
    f_url = config.get("foundation_url")
    donate = (f_url + "donate/") if f_url else f"{prefix}foundation/#donate"
    events = (f_url + "events/") if f_url else f"{prefix}foundation/#events"
    volunteer = (f_url + "volunteer/") if f_url else f"{prefix}foundation/#volunteer"
    transparency = (f_url + "transparency/") if f_url else f"{prefix}foundation/#transparency"
    return f"""<section class="section" aria-labelledby="foundation-title">
<div class="wrap">
<div class="foundation-panel reveal" data-component="FoundationShowcase">
<p class="section-num">02 — Foundation</p>
<div class="foundation-grid">
<div>
<div class="foundation-title">{MONOGRAM}<h2 id="foundation-title">Farzana Foundation</h2></div>
<p class="foundation-sub">Independent charity under founder Hriduan Omor Siam. The Foundation
stands apart from Consortium ownership at every step. Its accounts stay separate. Its audit
stays independent. Its safeguarding plus published transparency stay its own.</p>
<ul class="chips">
<li>{icon('globe')}National relief</li>
<li>{icon('heart')}International relief</li>
<li>{icon('book')}Education</li>
<li>{icon('drop')}Clean water</li>
</ul>
<div class="foundation-actions">
<a class="btn btn-gold" href="{donate}">Donate to Foundation <span aria-hidden="true">→</span></a>
<a class="btn btn-outline" href="{events}">Join event <span aria-hidden="true">→</span></a>
<a class="btn btn-outline" href="{volunteer}">Volunteer <span aria-hidden="true">→</span></a>
<a class="btn btn-outline" href="{transparency}">Transparency reports <span aria-hidden="true">↗</span></a>
</div>
</div>
<div>
<div class="independence-box">{icon('shield')}
<p><strong>Independent by design.</strong> Farzana Foundation operates with separate accounts
plus independent audit. Omor Consortium promotes the Foundation and may donate to it.
The Consortium never owns charity funds.</p></div>
<p class="pledge-line"><strong>10%</strong> of audited yearly consolidated net profit after
tax and lawful reserves is pledged to charity works through board-approved transfer with
published reporting. Loss years carry no forced transfer. Borrowing to donate is never
permitted.</p>
</div>
</div>
</div>
</div>
</section>"""


DIRECTORY_EXTRA = [
    ("community-complex", "Community Complex", "Separate connected community project", "Community"),
    ("farzana-foundation", "Farzana Foundation", "Independent charity with separate accounts", "Charity"),
]


def hub_directory(prefix, config):
    rows = []
    entries = [(slug, name, role, sector) for slug, name, role, sector, _ic, _l, _st, _u in COMPANIES]
    entries += DIRECTORY_EXTRA
    for slug, name, role, sector in entries:
        if slug == "farzana-foundation":
            url = config.get("foundation_url")
        else:
            url = company_url(config, slug)
        if url:
            action = (f'<a class="btn btn-gold btn-small" href="{url}" rel="noopener" '
                      f'target="_blank">Visit website <span aria-hidden="true">\u2197</span></a>')
            state = "Live website"
        else:
            action = (f'<a class="btn btn-outline btn-small" href="{prefix}companies/#{slug}">'
                      f'View profile <span aria-hidden="true">\u2192</span></a>')
            state = "Website Not stated"
        logo = brand_logo(prefix, slug, name, "brand-logo directory-logo")
        rows.append(f"""<li class="directory-row"><div class="directory-name">{logo}<div><h3>{name}</h3><p>{role}</p></div></div>
<span class="sector-tag">{sector}</span><span class="directory-state">{state}</span>{action}</li>""")
    return f"""<section class="section" id="directory" aria-labelledby="directory-title">
<div class="wrap">
<div class="section-head"><div><p class="section-kicker">Central hub</p>
<p class="section-num">Visit every website</p>
<h2 class="title" id="directory-title">Every venture, one doorway.</h2></div>
<p class="section-note">Live links verified. No dead links.</p></div>
<p class="lede">Omor Consortium is the central hub for the whole family of ventures. Each live
website below opens directly from here. Two ventures have no public website yet. Their profiles
stay here until a real address exists. Nothing is invented. Nothing is guessed.</p>
<ul class="directory-list">{''.join(rows)}</ul>
</div></section>"""


def rich_section(num, title, intro, cards, table_rows=None, table_head=None):
    card_html = "".join(
        f'<article class="info-card reveal"><h3>{t}</h3><p>{b}</p></article>' for t, b in cards)
    table = ""
    if table_rows:
        head = "".join(f'<th scope="col">{h}</th>' for h in table_head)
        rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in table_rows)
        table = (f'<div class="table-scroll"><table class="ownership"><thead><tr>{head}</tr>'
                 f'</thead><tbody>{rows}</tbody></table></div>')
    return f"""<section class="section"><div class="wrap">
<p class="section-num">{num}</p><h2 class="title">{title}</h2>
<p class="lede">{intro}</p><div class="card-grid">{card_html}</div>{table}
</div></section>"""


def structure_diagram():
    return """<section class="section" aria-label="Structure diagram"><div class="wrap">
<p class="section-num">Structure</p><h2 class="title">How the family fits together.</h2>
<p class="lede">One parent holds the long horizon. Twelve venture concepts sit beneath it in
six sectors. The Foundation stands independent beside the Consortium. The Community Complex
stands separate as a connected project with its own governance.</p>
<div class="diagram" role="img" aria-label="Diagram. Omor Consortium at the top. Twelve venture concepts below in six sectors. Farzana Foundation independent beside it. Community Complex separate.">
<div class="diagram-top">Omor Consortium<span>Parent investment company. Planning stage.</span></div>
<div class="diagram-line" aria-hidden="true"></div>
<div class="diagram-grid">
<div>Technology<span>TechnoGalaxy. GameVerse. Auralyn.</span></div>
<div>Energy<span>BijliBondhu.</span></div>
<div>Education<span>UniBuddy.</span></div>
<div>Food<span>Fawzia Agro. Saffron Dine. DailyBasket.</span></div>
<div>Transport<span>SwiftHaul.</span></div>
<div>Research<span>Punom. Lexbridge. Prianta Boutique.</span></div>
</div>
<div class="diagram-side">
<div>Farzana Foundation<span>Independent charity. Separate accounts. Separate audit.</span></div>
<div>Community Complex<span>Separate connected project. Own governance.</span></div>
</div></div></div></section>"""



def home_page(config):
    prefix = ""
    sector_rows = "".join(
        f'<li>{icon(ic)}<span>{name}</span><span class="tag">Concepts</span></li>'
        for name, ic in SECTORS)
    numbered = [
        ("03", "Investment principles",
         "Discipline guides every decision. Patience outranks speed. Long-term value outranks "
         "short-term noise at every stage.", "Our principles", "about/#principles"),
        ("04", "Governance and reserved matters",
         "Clear structure comes first. Oversight plus decision rights stay defined before "
         "scale arrives.", "Leadership", "governance/"),
        ("05", "Foundation pledge",
         "Ten percent of audited yearly net profit is pledged to charity works through the "
         "independent Farzana Foundation. Independence stays absolute.", "The pledge", "foundation/#pledge"),
        ("06", "Sustainability and community",
         "Future businesses should serve people plus place across Bangladesh with care "
         "built into daily operations.", "Sustainability", "about/#sustainability"),
        ("07", "Careers",
         "Future teams will be built on merit plus integrity plus shared purpose. "
         "Openings are Not stated at this stage.", "Careers", "about/#careers"),
        ("08", "Contact",
         "Partnership plus long-term collaboration enquiries belong here once contact "
         "routes are published. Details are Not stated today.", "Get in touch", "contact/"),
    ]
    cells = "".join(f"""<div class="numbered-cell reveal"><span class="n">{n}</span>
<h3>{t}</h3><p>{body}</p><a class="text-link" href="{href}">{label} <span aria-hidden="true">→</span></a></div>"""
                    for n, t, body, label, href in numbered)
    body = f"""{header(prefix, "")}
<main id="main">
<section class="hero" data-component="HeroMonolith">{ARCH_SVG}
<div class="wrap hero-grid">
<div>
<p class="eyebrow">Parent investment company</p>
<h1>Building<br>Bangladesh,<br>Company by<br><span class="grad">Company.</span></h1>
<p class="hero-sub">A family-led consortium preparing future companies across six sectors.
Technology. Energy. Education. Food. Transport. Research. One long horizon guides
every venture from first sketch to lasting institution.</p>
<div class="hero-actions">
<a class="btn btn-gold" href="companies/">Explore companies <span aria-hidden="true">→</span></a>
<a class="btn btn-indigo" href="governance/">Governance <span aria-hidden="true">→</span></a>
</div>
<ul class="micro-row">
<li><span class="dot" aria-hidden="true">◆</span>Family-led</li>
<li><span class="dot" aria-hidden="true">◆</span>Long horizon</li>
<li><span class="dot" aria-hidden="true">◆</span>Dhaka Bangladesh</li>
</ul>
</div>
<aside class="glass-panel reveal" aria-label="Planning stage summary">
<div class="panel-top"><p class="panel-eyebrow">Planning stage</p>
<span class="pill">● Ideas only</span></div>
<h2>A consortium<br>in formation.</h2>
<p>Twelve venture concepts are outlined for careful evaluation. Nothing is incorporated
yet. Nothing is funded yet. Nothing is committed yet.</p>
<ul class="sector-rows">{sector_rows}</ul>
<div class="panel-foot">
<div class="panel-counts"><span>Concepts outlined <strong>12</strong></span>
<span>Capital committed <strong>0</strong></span></div>
<div class="progress-line" aria-hidden="true"><span></span></div>
<a class="text-link" href="about/#principles">Our approach <span aria-hidden="true">→</span></a>
</div>
</aside>
</div>
</section>
<section class="stats-strip" aria-label="Consortium at a glance">
<div class="wrap stats-grid">
<div class="stat"><span class="num">12</span><span class="label">Venture concepts</span></div>
<div class="stat"><span class="num">06</span><span class="label">Sectors in scope</span></div>
<div class="stat"><span class="num">01</span><span class="label">Family-led consortium</span></div>
<div class="stat"><span class="num">00</span><span class="label">Companies incorporated</span></div>
<div class="stat-note">{icon('shield')}<p><strong>Planning stage only.</strong> Ideas only at
this stage. No company is incorporated yet. Zero capital is committed.</p></div>
</div>
</section>
<section class="section" aria-labelledby="companies-title" data-component="CompanyGrid">
<div class="wrap">
<div class="section-head">
<div><p class="section-kicker">Companies</p>
<p class="section-num">01 — Companies</p>
<h2 class="title" id="companies-title">Future ventures, by name.</h2></div>
<p class="section-note">Twelve concepts for evaluation — not yet formed
<span aria-hidden="true">→</span></p>
</div>
<ul class="company-grid">{company_cards(prefix, config)}</ul>
</div>
</section>
{foundation_panel(prefix, config)}
{hub_directory(prefix, config)}
<section class="section" aria-label="Principles plus governance plus community">
<div class="wrap"><div class="numbered-grid">{cells}</div></div>
</section>
</main>
{footer(prefix, "", config)}"""
    return (head(prefix, "", "Omor Consortium — Parent Investment Company in Planning Stage",
                 "Omor Consortium is a family-led parent investment company in planning stage. "
                 "Twelve venture concepts across six sectors. Ideas only. Nothing incorporated yet.",
                 config) + body)


OWNERSHIP_ROWS = [
    ("Hriduan Omor Siam", "Founder plus Group Chairman plus CEO. Chairman of every board with "
     "reserved matters plus casting vote where lawful."),
    ("Brother of the founder", "Planned 10 percent of the Consortium. Vice-Chairman plus "
     "Acting Chairman in the absence of the founder."),
    ("Fawzia", "Planned 10 percent of Fawzia Agro plus 51 percent of Prianta Boutique as a "
     "gift from the founder. The Consortium holds a planned 49 percent of the boutique."),
    ("Mother of the founder", "Planned 10 percent of Saffron Dine. Expert professionals "
     "dual-report to the founder."),
    ("Father of the founder", "Planned 10 percent of DailyBasket. Expert professionals "
     "dual-report to the founder."),
    ("Named managing directors", "Planned 2 percent each in their named companies. Earned by "
     "working versus given free on day one remains undecided."),
]


def ownership_table():
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in OWNERSHIP_ROWS)
    return (f'<div class="table-scroll"><table class="ownership"><thead><tr>'
            f'<th scope="col">Person</th><th scope="col">Planned role plus holding</th></tr>'
            f'</thead><tbody>{rows}</tbody></table></div>')


def about_page(config):
    prefix = "../"
    body = f"""{header(prefix, "")}
<main id="main">
{page_band(prefix, "About the consortium", "One parent. Twelve future ventures. One long horizon.",
           "Omor Consortium is designed as the parent investment company for a family-led group "
           "across Bangladesh. The design stays at planning stage today. Ideas only. Nothing "
           "is incorporated yet. Zero capital is committed.",
           [("About", "about/")])}
<section class="section"><div class="wrap prose">
<h2 id="principles">03 — Investment principles</h2>
<p><strong>Discipline before speed.</strong> Every venture concept earns its place through
careful evaluation before any commitment. Patience protects quality. Long-term value
outranks short-term noise.</p>
<p><strong>Truth before promotion.</strong> Status labels stay honest on every page.
Planning estimates stay labelled as planning estimates. Unknown details read Not stated
rather than dressed up as fact.</p>
<p><strong>Separate accounts always.</strong> Each future company keeps its own accounts
with a clear audit trail. Related-party transactions stay at fair value. Conflicts stay
declared in the open.</p>
<h2>Planned ownership</h2>
<p>The structure below records planned holdings from the current design. Nothing is
incorporated yet. Legal plus tax confirmation comes before incorporation.</p>
{ownership_table()}
<h2 id="sustainability">06 — Sustainability and community</h2>
<p>Future businesses should serve people plus place across Bangladesh. Care for land plus
water plus neighbourhoods belongs inside daily operations rather than inside slogans.
Safeguarding applies wherever people plus children plus charity plus health plus food plus
transport plus legal services are involved.</p>
<p>The Community Complex stands as a separate connected project. It is designed to be
self-earned without donations. Its assets are planned under waqf or trust governance with
separate published accounts. It stays independent from Consortium ownership.</p>
<h2 id="careers">07 — Careers</h2>
<p>Future teams will be built on merit plus integrity plus shared purpose. No openings are
published at this stage. Current openings: <strong>Not stated</strong>. Hiring routes will
appear here once ventures move beyond planning.</p>
<div class="notice"><strong>Planning stage reminder.</strong> This page describes design
intent only. No company named here is incorporated yet. No capital is committed yet.</div>
</div></section>
{structure_diagram()}
</main>
{footer(prefix, "about/", config)}"""
    return (head(prefix, "about/", "About — Omor Consortium",
                 "About Omor Consortium. Family-led parent investment company in planning stage "
                 "with twelve venture concepts across six sectors in Bangladesh.", config) + body)


def companies_page(config):
    prefix = "../"
    details = []
    for slug, name, role, sector, ic, lead, status, _url in COMPANIES:
        url = company_url(config, slug)
        site = (f'<a class="text-link" href="{url}" rel="noopener" target="_blank">Visit website '
                f'<span aria-hidden="true">↗</span></a>' if url
                else "<p>Website: <strong>Not stated</strong></p>")
        details.append(f"""<article class="company-detail reveal" id="{slug}">
{icon(ic)}<h3>{name}</h3>
<p>{role}. Sector tag: {sector.title()}.</p>
<p>{lead}</p>
<p><span class="status-pill">{status}</span></p>
{site}</article>""")
    body = f"""{header(prefix, "companies")}
<main id="main">
{page_band(prefix, "01 — Companies", "Future ventures, by name.",
           "Twelve venture concepts are outlined for careful evaluation. Two websites are live "
           "today. Every other venture stays at concept stage with its website Not stated.",
           [("Companies", "companies/")])}
<section class="section" data-component="CompanyGrid"><div class="wrap">
<ul class="company-grid">{company_cards(prefix, config)}</ul>
</div></section>
<section class="section" aria-label="Company profiles"><div class="wrap">
<div class="section-head"><div><p class="section-num">Profiles</p>
<h2 class="title">Every venture in detail.</h2></div>
<p class="section-note">Planned holdings from the current design</p></div>
<div class="detail-grid">{''.join(details)}</div>
<p class="lede" style="margin-top:2rem">Planned 2 percent managing director holdings stay
undecided between earned by working versus given free on day one. Nothing named on this
page is incorporated yet.</p>
</div></section>
{hub_directory(prefix, config)}
{structure_diagram()}
</main>
{footer(prefix, "companies/", config)}"""
    return (head(prefix, "companies/", "Companies — Omor Consortium",
                 "Twelve future ventures of Omor Consortium across technology plus energy plus "
                 "education plus food plus transport plus research. Planning stage. Ideas only.",
                 config) + body)


def foundation_page(config):
    prefix = "../"
    steps = [
        ("1", "Measure yearly", "The pledge is calculated each year from audited consolidated "
         "net profit after tax and lawful reserves."),
        ("2", "Board approval", "Transfer proceeds only through board-approved process with "
         "the decision recorded in full."),
        ("3", "Separate account", "Funds move into the separate account of the independent "
         "Farzana Foundation. Charity money never mixes with business money."),
        ("4", "Published reporting", "The transfer is published in reporting from both sides "
         "so the public record stays clear."),
    ]
    step_html = "".join(f'<li><span class="n">{n}</span><h3>{t}</h3><p>{b}</p></li>'
                        for n, t, b in steps)
    routes = [
        ("donate", "Donate", "Donation routes for the independent Farzana Foundation are "
         "Not stated at this stage. No payment link is published here today."),
        ("events", "Events", "Charity events promoted through the Consortium will appear "
         "here once confirmed. Current events: Not stated."),
        ("volunteer", "Volunteer", "Volunteer routes will open through the independent "
         "Farzana Foundation once operations begin. Current routes: Not stated."),
        ("transparency", "Transparency reports", "Published transparency reports will live "
         "here once the independent Farzana Foundation issues them. Current reports: Not stated."),
    ]
    route_html = "".join(f"""<article class="info-card reveal" id="{rid}">
{icon('shield')}<h3>{t}</h3><p>{b}</p></article>""" for rid, t, b in routes)
    body = f"""{header(prefix, "foundation")}
<main id="main">
{page_band(prefix, "02 — Foundation", "Farzana Foundation. Independent by design.",
           "Farzana Foundation is an independent charity under founder Hriduan Omor Siam. It runs "
           "directly under the founder. It stays independent from Consortium ownership with "
           "separate accounts plus independent audit plus safeguarding plus published transparency.",
           [("Foundation", "foundation/")])}
{foundation_panel(prefix, config)}
<section class="section"><div class="wrap prose">
<h2 id="pledge">05 — The ten percent pledge</h2>
<p>Ten percent of audited yearly consolidated net profit after tax and lawful reserves is
pledged to charity works. The Foundation connects only to Omor Consortium directly. No
subsidiary connects to the Foundation directly. Company support routes through the
Consortium first.</p>
<p>Loss years carry no forced transfer. Borrowing to donate is never permitted. Foundation
money never funds business losses. Foundation money never funds personal expenses.
Companies may support charity work only through recorded fair-value agreements routed via
the Consortium.</p>
</div>
<div class="wrap"><ol class="steps">{step_html}</ol></div>
<div class="wrap">
<div class="section-head"><div><p class="section-num">Routes</p>
<h2 class="title">Give. Join. Serve. Verify.</h2></div>
<p class="section-note">External Foundation website: Not stated</p></div>
<div class="card-grid">{route_html}</div>
</div></section>
{rich_section("Pledge mechanics","How the ten percent pledge works.","The pledge is a design rule for future profit years. It is not a donation today. No profit exists yet. No transfer has happened yet.",[("Audited first","Only audited yearly consolidated net profit counts. Estimates never count. Forecasts never count."),("After tax plus reserves","Tax comes first. Lawful reserves come next. The ten percent applies to what remains."),("Board approved","Every transfer needs board approval with published reporting. Quiet transfers are never permitted."),("Loss years protected","Loss years carry no forced transfer. Borrowing to donate is never permitted.")],[("Profit year","10 percent of audited net profit after tax plus lawful reserves"),("Loss year","No forced transfer"),("Reporting","Published after board approval"),("Ownership of charity funds","Foundation alone. Never the Consortium.")],["Situation","Rule"])}
</main>
{footer(prefix, "foundation/", config)}"""
    return (head(prefix, "foundation/", "Farzana Foundation — Independent Charity",
                 "Farzana Foundation is an independent charity under founder Hriduan Omor Siam with "
                 "separate accounts plus independent audit. Ten percent pledge explained.",
                 config) + body)


def governance_page(config):
    prefix = "../"
    cards = [
        ("shield", "Reserved matters",
         "The founder chairs every board with reserved matters plus casting vote where lawful. "
         "Major decisions stay defined before scale arrives."),
        ("legal", "Fair dealing",
         "Related-party transactions stay at fair value. Procurement quotes stay recorded. "
         "Conflict declarations stay open."),
        ("book", "Audit trail",
         "Separate accounts per company. Clear records for every transfer. Published "
         "reporting wherever charity money is involved."),
        ("heart", "Safeguarding",
         "Safeguarding applies wherever people plus children plus charity plus health plus "
         "food plus transport plus legal services are involved."),
        ("globe", "Foundation boundary",
         "The independent Farzana Foundation connects only to the Consortium directly. No "
         "subsidiary connects directly. Support routes through the Consortium first."),
        ("tech", "Legal gates",
         "Legal plus tax confirmation comes before incorporation plus fundraising plus "
         "registration plus foreign transfer. Nothing is incorporated yet."),
    ]
    card_html = "".join(f'<article class="info-card reveal">{icon(ic)}<h3>{t}</h3><p>{b}</p></article>'
                        for ic, t, b in cards)
    body = f"""{header(prefix, "governance")}
<main id="main">
{page_band(prefix, "04 — Governance", "Governance and reserved matters.",
           "Clear structure comes before scale. Oversight plus decision rights plus audit "
           "discipline are designed now while every venture stays at planning stage.",
           [("Governance", "governance/")])}
<section class="section" data-component="GovernancePanel"><div class="wrap">
<div class="card-grid">{card_html}</div>
<div class="prose" style="margin-top:2.5rem">
<h2>Planned ownership</h2>
<p>Holdings below record the current design only. Nothing is incorporated yet. Zero
capital is committed.</p>
{ownership_table()}
<div class="notice"><strong>Honest status.</strong> Governance on this page describes
planned design. Boards plus registrations plus filings do not exist yet.</div>
</div>
</div></section>
{rich_section("Reserved matters","Decisions that stay at the top.","Reserved matters protect the long horizon. Daily operations belong to each venture team. Direction belongs to the board with the founder as chairman.",[("New ventures","Adding a venture needs board approval. Removing a venture needs board approval."),("Ownership changes","Share changes stay reserved. Outside investment stays at subsidiary level only."),("Borrowing","Debt needs proof of cashflow first. Speculative borrowing is never permitted."),("Foundation transfers","Charity transfers follow the pledge rule with published reporting every time.")],[("Founder","Group Chairman plus CEO. Casting vote where lawful."),("Brother of the founder","Vice-Chairman plus Acting Chairman in absence."),("Managing directors","Named per venture. Planned 2 percent each."),("Expert professionals","Dual-report to the founder under each parent.")],["Role","Planned responsibility"])}
</main>
{footer(prefix, "governance/", config)}"""
    return (head(prefix, "governance/", "Governance — Omor Consortium",
                 "Governance design for Omor Consortium. Reserved matters plus audit trail plus "
                 "fair dealing plus safeguarding. Planning stage. Ideas only.", config) + body)


def news_page(config):
    prefix = "../"
    body = f"""{header(prefix, "")}
<main id="main">
{page_band(prefix, "News", "Verified updates only.",
           "This page stays empty until real milestones exist. Planning stage news is never "
           "dressed up as achievement here.",
           [("News", "news/")])}
<section class="section"><div class="wrap prose">
<div class="notice"><strong>No announcements yet.</strong> Omor Consortium remains at
planning stage with twelve venture concepts under evaluation. Nothing is incorporated
yet. Zero capital is committed. Future verified updates will appear here with dates plus
sources stated plainly.</div>
<h2>What will appear here</h2>
<p>Incorporation milestones once legally complete. Venture launches once real. Foundation
appeals plus events once confirmed by the independent Farzana Foundation. Annual pledge
reporting once audited profit exists.</p>
<p>Until then this page tells the truth by staying quiet.</p>
</div></section>
{rich_section("Planning updates","What is true today.","Updates stay honest at planning stage. Dates are plans. Estimates are labelled. Nothing here promises incorporation timing or revenue.",[("Websites live","Company websites are published as planning showcases. Each one states its stage plainly."),("Nothing incorporated","Zero companies are incorporated today. Zero capital is committed today."),("Grants explored","Free grant routes are studied before any share is ever offered to anyone."),("Next proof points","Pilot evidence comes before scale claims. Bench proof comes before hardware claims.")],[("Incorporation","Not stated"),("First revenue","Not stated"),("Custom domains","Skipped for now by founder direction"),("Contact routes","Not stated")],["Topic","Current state"])}
</main>
{footer(prefix, "news/", config)}"""
    return (head(prefix, "news/", "News — Omor Consortium",
                 "News from Omor Consortium. No announcements yet. Planning stage with twelve "
                 "venture concepts under evaluation. Verified updates only.", config) + body)


def contact_page(config):
    prefix = "../"
    body = f"""{header(prefix, "contact")}
<main id="main">
{page_band(prefix, "08 — Contact", "Get in touch.",
           "Partnership plus long-term collaboration enquiries belong here once contact routes "
           "are published. Honest details come before polished forms.",
           [("Contact", "contact/")])}
<section class="section"><div class="wrap">
<div class="card-grid">
<article class="info-card">{icon('globe')}<h3>Location</h3>
<p>Dhaka Bangladesh. Full address: <strong>Not stated</strong>.</p></article>
<article class="info-card">{icon('book')}<h3>Email</h3>
<p>Public email: <strong>Not stated</strong>. No form collects personal data on this
site today.</p></article>
<article class="info-card">{icon('heart')}<h3>Foundation enquiries</h3>
<p>Farzana Foundation is independent with separate accounts. Donate plus event plus volunteer
routes are Not stated at this stage.</p>
<p><a class="text-link" href="{prefix}foundation/">Foundation page <span aria-hidden="true">→</span></a></p></article>
</div>
<div class="prose" style="margin-top:2.5rem">
<h2>Before you write</h2>
<p>Omor Consortium is at planning stage. Ideas only. Nothing is incorporated yet. Zero
capital is committed. Partnership conversations stay exploratory until ventures move
beyond design.</p>
<p>Explore the twelve venture concepts first. Read the governance design next. Then return
here once published contact routes exist.</p>
<p><a class="btn btn-gold" href="{prefix}companies/">Explore companies <span aria-hidden="true">→</span></a></p>
</div>
</div></section>
{rich_section("Enquiry types","What belongs here later.","Contact routes are Not stated today. This page records the enquiry types the Consortium will accept once real routes are published. No form collects data today.",[("Partnership","Long-term collaboration enquiries for named ventures belong here later."),("Investment","Subsidiary level interest only. The Consortium itself is never sold."),("Careers","Future openings will be published here first. Openings are Not stated today."),("Foundation","Charity enquiries belong to the independent Foundation website directly.")],[("Email","Not stated"),("Phone","Not stated"),("Office","Not stated"),("Response time","Not stated")],["Channel","Current state"])}
</main>
{footer(prefix, "contact/", config)}"""
    return (head(prefix, "contact/", "Contact — Omor Consortium",
                 "Contact Omor Consortium in Dhaka Bangladesh. Public contact details are "
                 "Not stated at planning stage. No form collects personal data.", config) + body)


def not_found_page(config):
    prefix = ""
    route_items = "".join(
        f'<li data-route-item><a class="text-link" data-root="{r}" href="{r if r else "./"}">'
        f'/{r} — {("Home" if not r else r.strip("/").title())}</a></li>' for r in ROUTES)
    body = f"""{header(prefix, "")}
<main id="main">
<section class="hero">{ARCH_SVG}
<div class="wrap hero-grid"><div>
<p class="eyebrow">Page not found</p>
<h1>Lost<br>between<br><span class="grad">ventures.</span></h1>
<p class="hero-sub">This route does not exist yet. Search the real routes below or return
home. Planning stage honesty applies to missing pages too.</p>
<p><a class="btn btn-gold" data-root="" href="./">Return home <span aria-hidden="true">→</span></a></p>
</div>
<aside class="glass-panel">
<div class="panel-top"><p class="panel-eyebrow">Real routes</p><span class="pill">● 404</span></div>
<h2>Find your way.</h2>
<label for="route-search">Search routes</label>
<input id="route-search" type="search" data-route-search aria-label="Type a route name"
style="width:100%;min-height:48px;border-radius:10px;border:1px solid var(--border);
background:var(--surface);color:var(--text);padding:.7rem 1rem;font:inherit;margin:.6rem 0 1rem">
<ul class="sector-rows">{route_items}</ul>
</aside>
</div></section>
</main>
{footer(prefix, "", config)}
<script>
(function(){{
var marker="/omor-consortium/";
var path=window.location.pathname;
var idx=path.indexOf(marker);
if(idx>-1){{
  var root=path.slice(0,idx)+marker;
  document.querySelectorAll("[data-root]").forEach(function(a){{
    a.setAttribute("href",root+a.getAttribute("data-root"));
  }});
  document.querySelectorAll('link[rel="stylesheet"],script[src]').forEach(function(el){{
    var attr=el.tagName==="LINK"?"href":"src";
    var val=el.getAttribute(attr);
    if(val&&val.indexOf("assets/")===0){{el.setAttribute(attr,root+val);}}
  }});
  document.querySelectorAll(".brand,.main-nav a,.footer-bar a,.network-grid a,.btn").forEach(function(a){{
    var href=a.getAttribute("href");
    if(href&&href.indexOf("http")!==0&&href.indexOf("/")!==0&&href.indexOf("#")!==0){{
      a.setAttribute("href",root+href.replace(/^\\.\\//,""));
    }}
  }});
}}
}})();
</script>"""
    html = (head(prefix, "", "Page Not Found — Omor Consortium",
                 "This Omor Consortium route does not exist. Search real routes or return home.",
                 config) + body)
    # 404 must never be indexed
    html = html.replace('content="index, follow, max-image-preview:large"',
                        'content="noindex, nofollow"')
    return html


DEFAULT_CONFIG = {
    "base_url": "https://hriduan-workspace.github.io/omor-consortium",
    "foundation_url": "https://hriduan-workspace.github.io/farzana-foundation/",
    "companies": {
        "technogalaxy": "https://technogalaxy.tech/",
        "gameverse": "https://game-verse.live/",
        "unibuddy": "https://unibuddy-bd.vercel.app/", "bijlibondhu": None, "auralyn": None, "punom": "https://hriduan-workspace.github.io/punom-rd/",
        "fawzia-agro": "https://hriduan-workspace.github.io/fawzia-agro/", "prianta-boutique": "https://hriduan-workspace.github.io/prianta-boutique/", "saffron-dine": "https://hriduan-workspace.github.io/saffron-dine/",
        "dailybasket": "https://hriduan-workspace.github.io/dailybasket/", "swifthaul": "https://hriduan-workspace.github.io/swifthaul/", "lexbridge": "https://hriduan-workspace.github.io/lexbridge/",
        "community-complex": "https://hriduan-workspace.github.io/community-complex/",
    },
}


def load_config(path):
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            config = json.load(fh)
        merged = dict(DEFAULT_CONFIG)
        merged.update(config)
        return merged
    return dict(DEFAULT_CONFIG)


def write_file(root, rel, content):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    return path


def build(out_root, config):
    base = config["base_url"].rstrip("/") + "/"
    pages = {
        "index.html": home_page(config),
        "about/index.html": about_page(config),
        "companies/index.html": companies_page(config),
        "foundation/index.html": foundation_page(config),
        "governance/index.html": governance_page(config),
        "news/index.html": news_page(config),
        "contact/index.html": contact_page(config),
        "404.html": not_found_page(config),
    }
    for rel, content in pages.items():
        write_file(out_root, rel, content)
    write_file(out_root, "assets/site.css", CSS.strip() + "\n")
    write_file(out_root, "assets/site.js", JS.strip() + "\n")
    urls = "".join(f"  <url><loc>{base}{route}</loc><lastmod>2027-01-02</lastmod>"
                   f"<changefreq>weekly</changefreq>"
                   f"<priority>{'1.0' if not route else '0.8'}</priority></url>\n"
                   for route in ROUTES)
    write_file(out_root, "sitemap.xml",
               '<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + urls + "</urlset>\n")
    write_file(out_root, "manifest.webmanifest", json.dumps({
        "name": "Omor Consortium", "short_name": "Omor Consortium",
        "description": "Parent investment company in planning stage. Ideas only at this stage.",
        "start_url": ".", "scope": ".", "display": "standalone",
        "background_color": "#05080f", "theme_color": "#05080f",
        "icons": [{"src": "assets/icon-512.png", "sizes": "512x512",
                   "type": "image/png", "purpose": "any"}],
    }, indent=2) + "\n")
    write_file(out_root, "assets/favicon.svg",
               "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 56'>"
               "<rect width='48' height='56' fill='#05080f'/>"
               "<path d='M24 4l14 7v34l-14 7L10 45V11z' fill='none' "
               "stroke='#d9a94a' stroke-width='3'/></svg>\n")
    write_file(out_root, "robots.txt",
               "User-agent: *\nAllow: /\n\nSitemap: " + base + "sitemap.xml\n")
    return sorted(pages)


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Build the Omor Consortium website.")
    parser.add_argument("--config", default=os.path.join(ROOT, "site.config.json"))
    parser.add_argument("--out", default=ROOT)
    args = parser.parse_args()
    config = load_config(args.config)
    built = build(args.out, config)
    print("Built %d pages into %s with base_url %s" % (len(built), args.out, config["base_url"]))


if __name__ == "__main__":
    main()
