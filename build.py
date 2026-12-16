import json, os, html, re, shutil
from data import *

OUT = 'site'  # config/settings.json -> output_dir (checked in main.py)
D = ORG['domain']
PAGES = []          # (path, title, desc) for sitemap + search
def esc(s): return html.escape(str(s), quote=True)
ARW = '<svg class="arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
PREV = '<svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3M7 4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
NEXT = '<svg width="18" height="18" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2"/></svg>'

class P:
    """Per-page context: knows its depth for relative links."""
    def __init__(s, path): s.path = path; s.depth = path.count('/')
    def u(s, path, anchor=''):
        if '#' in path and not anchor: path, anchor = path.split('#', 1)
        r = '../' * s.depth
        return (r + path + 'index.html' if path else r + 'index.html') + (('#' + anchor) if anchor else '')
    def a(s, path): return '../' * s.depth + 'assets/' + path
    def img(s, name): return '../' * s.depth + 'img/' + name

def pic(p, name, alt, cls='', eager=False, w=None, h=None):
    if not name: return f'<div class="ph {cls}" role="img" aria-label="Photograph to be added">[Photograph to be added]</div>'
    lz = '' if eager else ' loading="lazy" decoding="async"'
    return f'<img src="{p.img(name)}" alt="{esc(alt)}"{lz}{" class=%s" % cls if cls else ""}>'

# ---------------- navigation ----------------
EQ_BY = {e['slug']: e for e in EQUIP}
CASE_BY = {c['slug']: c for c in CASES}
EX_BY = {e['slug']: e for e in EXPERTISE}
import siteconfig as cfg
from siteconfig import fill, tel, ld_phone, listing, flag, NAVIGATION, SEO, SETTINGS, COMPANY

def _nav_links(spec):
    """Expand a column's links from config/navigation.json; '$from' pulls them from the content data."""
    if isinstance(spec, dict):
        spec = [spec]
    out = []
    for l in spec:
        src = l.get('$from') if isinstance(l, dict) else None
        if src == 'expertise':
            out += [(e['name'], 'expertise/'+e['slug']+'/', e['short']) for e in EXPERTISE]
        elif src == 'case_studies':
            out += [(c['title'], 'projects/'+c['slug']+'/', c['place'].split(',')[-1].strip()) for c in CASES[:l.get('limit', 6)]]
        elif src == 'equipment_categories':
            out += [(c, 'equipment-rentals/#cat-' + re.sub(r'[^a-z]+', '-', c.lower()).strip('-'), '') for c in EQ_CATS]
        elif src:
            raise cfg.ConfigError(f'config/navigation.json: unknown $from "{src}"')
        else:
            out.append((fill(l['label']), l['path'], fill(l.get('note', ''))))
    return out

NAV = [(i['label'], i['path'], dict(cols=[(c['heading'], _nav_links(c['links'])) for c in i['columns']],
        feat=tuple(fill(i['feature'][k]) for k in ('image', 'title', 'text', 'button', 'path'))))
       for i in NAVIGATION['header']]

def header(p, section):
    items, mnav = [], []
    for i, (label, path, mega) in enumerate(NAV):
        cur = ' aria-current="page"' if section == path or (path == '' and section == 'company/') else ''
        if not mega:
            items.append(f'<li class="nav__item"><a class="nav__link" href="{p.u(path)}"{cur}>{label}</a></li>')
            mnav.append(f'<a href="{p.u(path)}">{label}</a>')
            continue
        def lk(t, pth):
            if '#' in pth: base, an = pth.split('#'); return p.u(base, an)
            return p.u(pth)
        cols = ''.join(f'<div><h3>{esc(h)}</h3><ul>' + ''.join(f'<li><a href="{lk(t, pth)}">{esc(t)}{"<span>"+esc(d)+"</span>" if d else ""}</a></li>' for t, pth, d in links) + '</ul></div>' for h, links in mega['cols'])
        fi, ft, fd, fb, fu = mega['feat']
        feat = f'<div class="mega__feat">{pic(p, fi, "")}<div><h4>{esc(ft)}</h4><p>{esc(fd)}</p><a class="btn btn--line btn--sm" href="{lk(fb, fu)}">{esc(fb)}</a></div></div>'
        items.append(f'<li class="nav__item"><button class="nav__link" type="button" aria-expanded="false" aria-controls="mega-{i}" data-mega{cur}>{label}{CHEV}</button>'
                     f'<div class="mega" id="mega-{i}"><div class="wrap mega__in"><div><p style="margin-bottom:18px"><a class="tlink" href="{p.u(path)}">{label} overview {ARW}</a></p><div class="mega__cols{" mega__cols--one" if len(mega["cols"]) == 1 else ""}">{cols}</div></div>{feat}</div></div></li>')
        sub = ''.join(f'<li><a href="{lk(t, pth)}">{esc(t)}</a></li>' for h, links in mega['cols'] for t, pth, d in links)
        mnav.append(f'<details><summary>{label}</summary><ul><li><a href="{p.u(path)}">{label} overview</a></li>{sub}</ul></details>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="strip" aria-hidden="true"></div>
<header class="top"><div class="wrap bar">
<a class="logo" href="{p.u('')}"><img class="logo__std" src="{p.img('logo.png')}" alt="{ORG['legal']}, home" width="234" height="52"><img class="logo__rev" src="{p.img('logo-reversed.png')}" alt="" width="234" height="52"></a>
<nav class="nav" aria-label="Main"><ul>{''.join(items)}</ul></nav>
<div class="bar__end"><a class="iconbtn sq" href="{p.u('search/')}" aria-label="Search the site"><svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M13 13l5 5" stroke="currentColor" stroke-width="2"/></svg></a>
<a class="hq" href="{p.u('request-a-quote/')}">Request a quote</a>
<button class="iconbtn mbtn" type="button" aria-expanded="false" aria-controls="mnav" data-mnav><svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M2 5h16M2 10h16M2 15h16" stroke="currentColor" stroke-width="2"/></svg>Menu</button></div>
</div>
<div class="mnav" id="mnav"><div class="wrap">{''.join(mnav)}<a href="{p.u('company/contact/')}">Contact us</a><a href="{tel(ORG['phone2'])}">Call {ORG['phone2']}</a><a class="btn btn--primary" href="{p.u('request-a-quote/')}">Request a Quote</a></div></div>
</header>'''

SOC_ICON = {
 'LinkedIn': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.75h4V21H3zM9.5 9.75h3.8v1.6h.06c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.77 2.65 4.77 6.1V21h-4v-4.9c0-1.17-.02-2.68-1.63-2.68-1.64 0-1.89 1.28-1.89 2.6V21h-4z"/></svg>',
 'YouTube': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12 31 31 0 0 0 1 16.8a3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>',
 'Instagram': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.2c3.2 0 3.6 0 4.8.1 3.3.1 4.8 1.7 4.9 4.9.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-3.3-.1-4.8-1.7-4.9-4.9C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8C2.4 3.9 3.9 2.4 7.2 2.3 8.4 2.2 8.8 2.2 12 2.2zm0 4.7a5.1 5.1 0 1 0 0 10.2 5.1 5.1 0 0 0 0-10.2zm0 8.4a3.3 3.3 0 1 1 0-6.6 3.3 3.3 0 0 1 0 6.6zm5.3-9.8a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg>'}

def social_row():
    out = ''
    for name, url in SOCIAL:
        if url:
            out += f'<a class="soc" href="{url}" target="_blank" rel="noopener" aria-label="Suntech Infra on {name} (opens in a new tab)">{SOC_ICON[name]}<span>{name}</span></a>'
        else:
            out += f'<span class="soc soc--todo" title="{name} URL to be added">{SOC_ICON[name]}<span>{name} <em>[link to add]</em></span></span>'
    return f'<div class="follow"><p>Follow Suntech Infra</p><div class="follow__links">{out}</div></div>'

def logo_marquee(p, names, rows=2):
    """Animated client-logo strip. Drop a logo at img/clients/<slug>.png (or .svg) and it replaces the name tile."""
    import html as _h
    def tile(n):
        plain = _h.unescape(n)
        slug = re.sub(r'[^a-z0-9]+', '-', plain.lower()).strip('-')
        for ext in ('svg', 'png', 'webp', 'jpg'):
            if os.path.exists(os.path.join(OUT, 'img', 'clients', f'{slug}.{ext}')):
                return f'<li class="clogo"><img src="{p.img("clients/"+slug+"."+ext)}" alt="{esc(plain)}" loading="lazy"></li>'
        return f'<li class="clogo clogo--word"><span>{n}</span></li>'
    per = -(-len(names) // rows)
    out = ''
    for r in range(rows):
        part = names[r*per:(r+1)*per]
        tiles = ''.join(tile(n) for n in part)
        out += (f'<div class="marquee__row{" marquee__row--rev" if r % 2 else ""}" style="--dur:{max(24, len(part)*5)}s">'
                f'<ul class="marquee__track">{tiles}</ul><ul class="marquee__track" aria-hidden="true">{tiles}</ul></div>')
    return (f'<div class="marquee" data-marquee><p class="sr">Clients: {esc(", ".join(_h.unescape(n) for n in names))}.</p><div class="marquee__rows">{out}</div>'
            '</div>')

def footer(p):
    F = NAVIGATION['footer']
    col = lambda h, l: f'<div><h2>{h}</h2><ul>' + ''.join(f'<li><a href="{p.u(u)}">{t}</a></li>' for t, u, *_ in l) + '</ul></div>'
    cols = '\n'.join(col(c['heading'], _nav_links(c['links'])) for c in F['columns'])
    base = ' · '.join(f'<a href="{p.u(l["path"])}">{l["label"]}</a>' for l in F['base_links'])
    cin = f" CIN {esc(COMPANY['listing']['cin'])}." if COMPANY['listing']['cin'] else ''  # shown only when set in config/company.json
    return f'''<footer class="foot"><div class="wrap"><div class="foot__grid">
<div><a class="logo" href="{p.u('')}"><img src="{p.img('logo-reversed.png')}" alt="{ORG['legal']}, home" width="234" height="52"></a>
<p style="margin-top:16px;max-width:30ch">{fill(F['tagline'])}</p>
<p style="margin-top:12px">{ORG['street']}<br>{ORG['city']} {ORG['pin']}<br><a href="{tel(ORG['phone1'])}">{ORG['phone1']}</a><br><a href="mailto:{ORG['email']}">{ORG['email']}</a></p></div>
{cols}
</div>
{social_row()}
<div class="foot__base"><span>© {SETTINGS['copyright_year']} {ORG['legal']}. ISIN {ORG['isin']}.{cin}</span><span>{base}</span></div>
</div></footer>'''

def crumbs(p, trail):
    if not trail: return ''
    li = [f'<li><a href="{p.u("")}">Home</a></li>'] + [f'<li><a href="{p.u(u)}">{esc(t)}</a></li>' if u is not None else f'<li aria-current="page">{esc(t)}</li>' for t, u in trail]
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(li)}</ol></nav>'

def ld_crumbs(path, trail):
    items = [{'@type':'ListItem','position':1,'name':'Home','item':D+'/'}]
    for i, (t, u) in enumerate(trail, 2):
        items.append({'@type':'ListItem','position':i,'name':t,'item':D+'/'+(u if u is not None else path)})
    return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':items}

ORG_LD = {'@context':'https://schema.org','@type':'Organization','@id':D+'/#org','name':ORG['legal'],'alternateName':ORG['short'],'url':D+'/','logo':D+'/img/logo.png',
  'foundingDate':ORG['founded'],'telephone':ld_phone(ORG['phone1']),'email':ORG['email'],
  'address':{'@type':'PostalAddress','streetAddress':ORG['street'],'addressLocality':ORG['city'],'postalCode':ORG['pin'],'addressCountry':COMPANY['address']['country']},
  'tickerSymbol':listing(),'sameAs':[COMPANY['listing']['quote_url']]}

IMMERSIVE_HOME = flag('immersive_home')  # config/settings.json -> feature_flags.immersive_home

def backbtn(p, path, trail=None):
    """Edge-docked Back tab. Goes to the previous page on this site; when the page was opened directly,
    it goes up to the parent section named in the breadcrumb (or Home)."""
    if not path: return ''
    linked = [(t, u) for t, u in (trail or []) if u is not None]
    name, url = linked[-1] if linked else ('Home', '')
    return (f'<a class="backtab" href="{p.u(url)}" data-back data-up="{esc(name)}">'
            f'<span class="backtab__arrow" aria-hidden="true"><svg viewBox="0 0 20 20" width="16" height="16"><path d="M16 10H4.5M9.5 4.5 4 10l5.5 5.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
            f'<span class="backtab__txt"><small>Up to</small><b>{esc(name)}</b></span></a>')

# Headings must not skip a level (W3C checker). Pages whose cards start at h3 straight after the h1
# get a visually hidden h2 at the top of that card section, named after the page.
_H2_LABELS = {'Equipment': 'Equipment sections', 'Engineering expertise': 'Our services', 'Quality': 'How we manage quality',
              'Sustainability': 'Our commitments', 'Corporate governance': 'Governance documents', 'Investor contacts': 'Contacts',
              'News and stories': 'All news', 'Press releases': 'All press releases'}
def fix_heading_levels(html, title):
    h1 = html.find('</h1>')
    if h1 < 0:
        return html
    m = re.search(r'<h([2-6])\b', html[h1:])
    if not m or m.group(1) != '3':
        return html
    pos = h1 + m.start()
    sec = html.rfind('<section', h1, pos)
    if sec < 0:
        return html
    at = html.index('>', sec) + 1
    wrap = html.find('<div class="wrap', at, pos)
    if wrap >= 0:
        at = html.index('>', wrap) + 1
    name = title.split(' | ')[0].strip()
    label = next((v for k, v in _H2_LABELS.items() if name.startswith(k)), name)
    return html[:at] + f'<h2 class="sr">{esc(label)}</h2>' + html[at:]

def page(path, title, desc, body, section, trail=None, ld=None, og='fleet-wide.jpg', head_extra=''):
    p = P(path)
    lds = [ld_crumbs(path, trail)] if trail else []
    lds += ld or []
    ldtxt = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    full = title if 'Suntech' in title else f'{title} | Suntech Infra'
    doc = f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{D}/{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Suntech Infra"><meta property="og:title" content="{esc(full)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{D}/{path}"><meta property="og:image" content="{D}/img/{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{p.img('favicon-32.png')}"><link rel="apple-touch-icon" href="{p.img('favicon-180.png')}">
<link rel="preload" href="{p.a('fonts/manrope-latin-wght-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p.a('tokens.css')}"><link rel="stylesheet" href="{p.a('site.css')}">{ldtxt}{head_extra}</head>
<body data-root="{'../' * p.depth}"{' class="home-immersive"' if (path == '' and IMMERSIVE_HOME) else ''}>
{header(p, section)}
<main id="main">{fix_heading_levels(body(p) if callable(body) else body, title)}</main>
{backbtn(p, path, trail)}{footer(p)}
<script src="{p.a('search-index.js')}"></script><script src="{p.a('site.js')}"></script></body></html>'''
    os.makedirs(os.path.join(OUT, path), exist_ok=True)
    open(os.path.join(OUT, path, 'index.html'), 'w').write(doc)
    PAGES.append((path, full, desc))

def band(p, title, text, b2=None):
    b2 = b2 or f'<a class="btn btn--line" href="{p.u("equipment-rentals/")}">Explore equipment</a>'
    return f'<section class="band" aria-label="Get in touch"><div class="wrap"><div><h2>{title}</h2><p>{text}</p></div><div class="btns"><a class="btn btn--primary" href="{p.u("request-a-quote/")}">Request a Quote</a>{b2}</div></div></section>'

def pagehead(p, trail, h1, sub, img=None, btns=''):
    if img:
        return f'<section class="pagehead">{pic(p, img, "", eager=True)}<div class="wrap">{crumbs(p, trail)}<h1>{h1}</h1><p class="sub">{sub}</p>{btns}</div></section>'
    return f'<div class="diffuse"><div class="wrap">{crumbs(p, trail)}<div class="plainhead"><h1>{h1}</h1><p class="sub">{sub}</p>{btns}</div></div></div>'

def tile(p, title, text, href, img):
    inner = pic(p, img, '') if img else '<div class="ph">[Photograph to be added]</div>'
    return f'<a class="tile{"" if img else " tile--ph"}" href="{href}">{inner}<div class="tile__t"><div><h3>{title}</h3><p>{text}</p></div><span class="circle">{ARW}</span></div></a>'

PIN = '<svg class="pin" viewBox="0 0 12 16" aria-hidden="true"><path d="M6 0a6 6 0 0 0-6 6c0 4.5 6 10 6 10s6-5.5 6-10a6 6 0 0 0-6-6zm0 8.3A2.3 2.3 0 1 1 6 3.7a2.3 2.3 0 0 1 0 4.6z" fill="currentColor"/></svg>'

def case_tags(c):
    a = ARTICLES.get(c['slug'], {})
    sol = a.get('solutions') or [c['work']]
    tech = [t for t, u in a.get('techniques', [])] or [c['tech']]
    return sol, [c['sector']], tech

def case_card(p, c):
    first = c['img'][0] if c['img'] else None
    a = ARTICLES.get(c['slug'], {})
    title = a.get('headline', c['title'])
    sol, mk, te = case_tags(c)
    panel = ''.join(f'<div><b>{h}</b><span>{" / ".join(esc(x) for x in v)}</span></div>' for h, v in (('Solutions', sol), ('Markets', mk), ('Techniques', te)))
    st = 'is-done' if 'ompleted' in c['status'] else ''
    return (f'<a class="card pcard" href="{p.u("projects/"+c["slug"]+"/")}"><div class="pcard__img">{pic(p, first, "")}'
            f'<div class="pcard__panel" aria-hidden="true">{panel}</div><span class="pcard__st {st}">{esc(c["status"])}</span></div>'
            f'<h3>{esc(title)}</h3><p class="pcard__loc">{PIN}{esc(c["place"])}</p></a>')

def eq_card(p, e, model=None):
    name = model[0] if model else e['name']
    href = p.u('equipment-rentals/'+e['slug']+'/', re.sub(r'[^a-z0-9]+','-',model[0].lower()).strip('-') if model else '')
    cap = (f'{model[1]} {e["unit"]}' if model and model[1] else ('[to confirm]' if model else ''))
    capv = model[1] if model and model[1] else ''
    first = e['img'][0] if e['img'] else None
    rows = (f'<dt>Type</dt><dd>{esc(e["name"])}</dd>' if model else '') + (f'<dt>{e["capname"]}</dt><dd>{cap}</dd>' if model else '') + (f'<dt>Owned</dt><dd>{e["owned"]}</dd>' if e['owned'] and not model else '')
    if not rows: rows = f'<dt>Use</dt><dd>{esc(e["apps"][0])}</dd>'
    data = f'data-cat="{esc(e["cat"])}" data-name="{esc(name.lower()+" "+e["name"].lower())}" data-cap="{capv}" data-unit="{esc(e["unit"])}" data-id="{esc(re.sub(r"[^a-z0-9]+","-",name.lower()))}" data-title="{esc(name)}" data-type="{esc(e["name"])}" data-capname="{esc(e["capname"])}" data-href="{href}" data-owned="{esc(e["owned"] or "")}"'
    return f'''<article class="eq" {data}><div class="eq__top"><p class="eq__cat">{esc(e['cat'])}</p><h3><a href="{href}">{esc(name)}</a></h3></div>
<div class="eq__img">{pic(p, first, name)}</div><div class="eq__b"><dl>{rows}</dl>
<div class="eq__act"><label class="cmp"><input type="checkbox" data-compare> Compare</label><a class="btn btn--line btn--sm" href="{href}">View details</a></div></div></article>'''

def doc_card(c, fy, t, d, u):
    from datetime import date
    y, m, dd = map(int, d.split('-'))
    return f'<a class="doc" href="{u}" data-cat="{esc(c)}" data-fy="{esc(fy)}"><span class="doc__ic" aria-hidden="true">PDF</span><span><b>{esc(t)}</b><span>{esc(fy)} · Filed {date(y,m,dd).strftime("%-d %b %Y")} · NSE</span></span></a>'

def form(kind, p, eqopts=''):
    F = lambda i, l, t='text', req=True, full=False, ac='': f'<div class="field{" full" if full else ""}"><label for="{i}">{l}{"" if req else " <small>(optional)</small>"}</label><input id="{i}" name="{i}" type="{t}"{" required" if req else ""}{f" autocomplete=%s" % ac if ac else ""}><span class="err" id="{i}-err" hidden></span></div>'
    S = lambda i, l, opts, ph, req=True: f'<div class="field"><label for="{i}">{l}</label><select id="{i}" name="{i}"{" required" if req else ""}><option value="">{ph}</option>{opts}</select><span class="err" id="{i}-err" hidden></span></div>'
    base = F('name','Your name',ac='name') + F('company','Company',ac='organization') + F('phone','Phone','tel',ac='tel') + F('email','Work email','email',ac='email')
    if kind == 'hire':
        body = base + S('equipment','Equipment',eqopts,'Choose equipment') + F('quantity','Quantity','number') + F('location','Site location') + F('start','Start date','date') + \
          '<div class="field full"><label for="duration">Hire period</label><select id="duration" name="duration"><option>Under 1 month</option><option>1 to 3 months</option><option>3 to 6 months</option><option>Over 6 months</option></select></div>'
        btn, done = 'Check availability', 'Request received. Our plant team replies with availability and a rate.'
    elif kind == 'contact':
        body = base + S('topic','Topic','<option>Project enquiry</option><option>Equipment hire</option><option>Investor relations</option><option>Careers</option><option>Vendor registration</option><option>Other</option>','Choose a topic') + \
          '<div class="field full"><label for="message">Message</label><textarea id="message" name="message" required></textarea><span class="err" id="message-err" hidden></span></div>'
        btn, done = 'Send message', 'Message received. The right team will reply to you.'
    elif kind == 'vendor':
        cats = ['Reinforcement steel and fabrication','Ready-mix concrete and cement','Bentonite, polymer and admixtures','Rig and crane spares, hydraulics and tooling','Equipment hire and transport','Civil and labour subcontracting','PPE and safety equipment','Testing, inspection and survey services','Fuel, lubricants and consumables','Other']
        body = F('name','Contact person',ac='name') + F('company','Company name',ac='organization') + F('phone','Phone','tel',ac='tel') + F('email','Work email','email',ac='email') + \
          S('category','Category',''.join(f'<option>{c}</option>' for c in cats),'Choose a category') + F('city','City and state') + \
          F('website','Website','url',req=False) + \
          '<div class="field full"><label for="supply">Products or services you offer</label><textarea id="supply" name="supply" required placeholder="For example: TMT bars Fe 500D, cut and bent to schedule, supply across Gujarat and Rajasthan"></textarea><span class="err" id="supply-err" hidden></span></div>' + \
          F('profile','Company profile or catalogue','file',req=False,full=True)
        btn, done = 'Register as a vendor', 'Registration received. Our procurement team reviews it and contacts you for documents.'
    else:
        opts = ''.join(f'<option>{e["name"]}</option>' for e in EXPERTISE) + '<option>Equipment rental</option>'
        body = base + S('service','What do you need?',opts,'Choose a service') + F('location','Site location') + \
          '<div class="field full"><label for="scope">Scope <small>(optional)</small></label><textarea id="scope" name="scope" placeholder="For example: 1,200 bored piles, 600 mm, 25 m deep, start in March"></textarea></div>' + \
          F('files','Drawings, soil report or BOQ','file',req=False,full=True)
        btn, done = 'Request a quote', 'Request received. An engineer reviews it and replies.'
    fcfg = SETTINGS['forms']
    target = f' data-form-name="{fcfg["names"][kind]}" data-fallback="{ORG["email"]}"' + (f' data-endpoint="{esc(fcfg["endpoint"].rstrip("/"))}/{fcfg["names"][kind]}"' if fcfg.get('endpoint') else '')
    return f'<form class="form" data-form{target} novalidate data-done="{esc(done)}" aria-label="{esc(btn)}">{body}<div class="full btns"><button class="btn btn--primary" type="submit">{btn}</button></div><p class="status full" role="status" hidden></p></form>'
