"""Builds the static portfolio site from content.py.
Run from the repository root:  python3 _build/build.py
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import CERTS, SITE, PILLARS, STATS, SKILLS, EXPERIENCE, EDUCATION, PROJECTS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

def page(title, desc, body, depth=0, active=''):
    up = '../' * depth
    nav = [('Home', f'{up}index.html', 'home'), ('Projects', f'{up}index.html#projects', 'projects'),
           ('Experience', f'{up}index.html#experience', 'exp'), ('Contact', f'{up}index.html#contact', 'contact')]
    links = ''.join(f'<a href="{h}"{" aria-current=page" if k == active else ""}>{t}</a>' for t, h, k in nav)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Personal portfolio website of a business and systems analyst, with project case studies, dashboards, internal systems, experience and contact details. Navy and gold design with screenshot galleries.">
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{up}assets/img/home_02.webp">
<link rel="icon" href="{up}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<header class="top"><div class="wrap bar">
<a class="brand" href="{up}index.html">{E(SITE["name"])}</a>
<nav>{links}<a class="btn sm" href="{up}{SITE["cv"]}" target="_blank" rel="noopener">Download CV</a></nav>
</div></header>
{body}
<footer id="contact" class="foot"><div class="wrap">
<h2>Let's work together</h2>
<p>Open to business analysis, systems analysis and operations roles in Saudi Arabia.</p>
<div class="contacts">
<a href="mailto:{SITE["email"]}"><span>Email</span>{E(SITE["email"])}</a>
<a href="tel:{SITE["phone_link"]}"><span>Phone / WhatsApp</span>{E(SITE["phone"])}</a>
<a href="{SITE["linkedin"]}" target="_blank" rel="noopener"><span>LinkedIn</span>linkedin.com/in/ehab-ayad</a>
<a href="{up}{SITE["cv"]}" target="_blank" rel="noopener"><span>Resume</span>Download CV (PDF)</a>
</div>
<p class="small">© {E(SITE["name"])} · {E(SITE["location"])}</p>
</div></footer>
</body>
</html>
'''

def chips(items): return '<ul class="chips">' + ''.join(f'<li>{E(t)}</li>' for t in items) + '</ul>'
def bullets(items): return '<ul class="ticks">' + ''.join(f'<li>{E(t)}</li>' for t in items) + '</ul>'

def card(p, up=''):
    return f'''<a class="card" href="{up}projects/{p["slug"]}.html">
<img src="{up}assets/img/{p["thumb"]}.webp" alt="{E(p["title"])} screenshot" loading="lazy">
<div class="cbody"><p class="kind">Project {p["n"]} · {E(p["kind"])}</p>
<h3>{E(p["title"])}</h3><p>{E(p["card"])}</p>
<p class="org">{E(p["company"].split(",")[0])} · {E(" · ".join(p["tools"][:3]))}</p>
<span class="more">View case study →</span></div></a>'''

def home():
    stats = ''.join(f'<div><b>{E(n)}</b><span>{E(t)}</span></div>' for n, t in STATS)
    cards = ''.join(card(p) for p in PROJECTS)
    skills = ''.join(f'<div><h3>{E(h)}</h3>{bullets(items)}</div>' for h, items in SKILLS)
    exp = ''.join(f'''<li><div class="when">{E(d)}</div><div><h3>{E(t)}</h3><p class="org">{E(c)} · {E(l)}</p>{bullets(b)}</div></li>'''
                  for t, c, l, d, b in EXPERIENCE)
    edu = bullets(EDUCATION)
    certs = '<ul class="ticks">' + ''.join(f'<li>{E(c)} <span class="muted">· Almentor, {E(d)}</span></li>' for c, d in CERTS) + '</ul>'
    pillars = ''.join(f'<div class="pillar"><p class="kind">{E(a)}</p><h3>{E(h)}</h3><p>{E(t)}</p>{chips(c)}</div>' for a, h, t, c in PILLARS)
    body = f'''<main>
<section class="hero"><div class="wrap grid2">
<div>
<p class="kicker">{E(SITE["location"])}</p>
<h1>{E(SITE["name"])}</h1>
<p class="role">{E(SITE["title"])}</p>
<p class="lead">{E(SITE["lead"])}</p>
{''.join(f'<p>{E(t)}</p>' for t in SITE["intro"])}
<div class="ctas"><a class="btn" href="#projects">View projects</a><a class="btn ghost" href="{SITE["cv"]}" target="_blank" rel="noopener">Download CV</a><a class="btn ghost" href="{SITE["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a></div>
</div>
<figure class="photo"><img src="assets/img/home_01.webp" alt="Portrait of {E(SITE["name"])}"></figure>
</div>
<div class="wrap stats">{stats}</div>
</section>
<section class="band alt"><div class="wrap">
<h2>What I do</h2>
<div class="knowhow"><p class="kind">Know-how</p><p>I spot what can work better, propose the improvement, and work out exactly how to deliver it: the steps, rules, roles, data, and tool. Then I build it and put it into practice. That is what connects the three areas below.</p></div>
<div class="cols3 pillars">{pillars}</div>
</div></section>
<section id="projects" class="band"><div class="wrap">
<h2>Projects that replaced manual work with systems</h2>
<p class="sub">Five case studies, from a full-stack web portal to Excel VBA systems and Power BI dashboards. Each one shows the problem, what I built, and the result.</p>
<div class="cards">{cards}</div>
</div></section>
<section class="band alt"><div class="wrap">
<h2>Skills</h2>
<div class="cols3">{skills}</div>
</div></section>
<section id="experience" class="band"><div class="wrap">
<h2>Experience</h2>
<ol class="timeline">{exp}</ol>
<h2 class="mt">Education</h2>
{edu}
<h3 class="mt">Certifications</h3>
{certs}
</div></section>
</main>'''
    return page(f'{SITE["name"]} — {SITE["title"]}', f'{SITE["name"]}: {SITE["title"]} with {SITE["years"]} years of experience. Portfolio of dashboards, automation and internal systems.', body, 0, 'home')

def project(i, p):
    meta = [('Company', p['company'])]
    if p.get('year'): meta.append(('Year', p['year']))
    if p.get('role'): meta.append(('Role', p['role']))
    metah = ''.join(f'<div><dt>{k}</dt><dd>{E(v)}</dd></div>' for k, v in meta)
    gal = ''.join(f'''<figure class="shot"><figcaption><h3>{E(t)}</h3><p>{E(c)}</p></figcaption>
<a href="../assets/img/{img}.webp" target="_blank" rel="noopener"><img src="../assets/img/{img}.webp" alt="{E(t)}" loading="lazy"></a></figure>'''
                  for img, t, c in p['gallery'])
    prev = PROJECTS[i - 1] if i > 0 else None
    nxt = PROJECTS[i + 1] if i < len(PROJECTS) - 1 else None
    pn = ''
    if prev: pn += f'<a href="{prev["slug"]}.html"><span>← Previous</span>{E(prev["title"])} · {E(prev["kind"])}</a>'
    else: pn += '<span></span>'
    if nxt: pn += f'<a class="r" href="{nxt["slug"]}.html"><span>Next →</span>{E(nxt["title"])} · {E(nxt["kind"])}</a>'
    note = f'<p class="note">{E(p["note"])}</p>' if p.get('note') else ''
    body = f'''<main>
<section class="phead"><div class="wrap">
<p class="crumbs"><a href="../index.html#projects">Projects</a> / Project {p["n"]}</p>
<h1>{E(p["title"])} <span>— {E(p["kind"])}</span></h1>
<dl class="meta">{metah}</dl>
<div class="tools"><span>Tools</span>{chips(p["tools"])}</div>
</div></section>
<section class="band"><div class="wrap case">
<div class="main">
<h2>Overview</h2>{''.join(f'<p>{E(t)}</p>' for t in p["overview"])}
<h2>Objective</h2><p>{E(p["objective"])}</p>
<h2>Key contributions</h2>{bullets(p["contributions"])}
<h2>Results & impact</h2>{bullets(p["results"])}
</div>
<aside><h2>Highlights</h2>{bullets(p["highlights"])}</aside>
</div></section>
<section class="band alt"><div class="wrap">
<h2>Screens</h2>{note}
<div class="gallery">{gal}</div>
<nav class="pn">{pn}</nav>
</div></section>
</main>'''
    return page(f'{p["title"]} – {p["kind"]} | {SITE["name"]}', p['card'], body, 1, 'projects')

def main():
    os.makedirs(os.path.join(ROOT, 'projects'), exist_ok=True)
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf8').write(home())
    for i, p in enumerate(PROJECTS):
        open(os.path.join(ROOT, 'projects', p['slug'] + '.html'), 'w', encoding='utf8').write(project(i, p))
    print('built', 1 + len(PROJECTS), 'pages')

main()
