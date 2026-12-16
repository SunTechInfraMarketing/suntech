from build import *

def quote_rotator(p):
    """Home page: the client testimonials fade one to the next; dots pick one. Pauses on hover and focus,
    and does not move at all for visitors who ask for reduced motion."""
    figs = ''.join(f'<figure class="qrot__item{" is-on" if i == 0 else ""}"{"" if i == 0 else " aria-hidden=\"true\""}>'
                   f'<blockquote>“{esc(t["quote"])}”</blockquote><figcaption>{esc(t["who"])}, {esc(t["project"])}.</figcaption></figure>'
                   for i, t in enumerate(TESTIMONIALS))
    dots = ''.join(f'<button type="button" data-qi="{i}" aria-label="Testimonial {i+1} of {len(TESTIMONIALS)}"{" aria-current=\"true\"" if i == 0 else ""}></button>'
                   for i in range(len(TESTIMONIALS)))
    return (f'<div class="qrot" data-qrot role="region" aria-roledescription="carousel" aria-label="Client testimonials" style="margin-top:28px">'
            f'<div class="qrot__stage" aria-live="polite">{figs}</div><div class="qrot__dots">{dots}</div></div>')
from siteconfig import metric, metric_text, METRICS
from techniques import tech_href, TECHNIQUES, technique_page, techniques_index
from datetime import date
REG = load_register()
FEATURED = ['mundra-green-pvc','indiabulls-pharmacare-sector-104','hrrl-pachpadra-barmer','tkil-dahej-diaphragm-wall','iocl-barauni-refinery','experion-sector-151-noida']
def fdate(d):
    y, m, dd = map(int, d.split('-')); return date(y, m, dd).strftime('%-d %b %Y')
def slugify(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

# ======================= ABOUT US (home) =======================
def home(p):
    slides = [
     ('engineers-pointing.jpg', 'Suntech site engineers planning the next pile beside a crawler crane and piling rig at Dahej', 'h1', 'The foundation should never be the reason a project slips.',
      '',
      [('Explore our expertise', 'expertise/', 'primary'), ('Discuss your project', 'request-a-quote/', 'light')]),
     ('rig-sr185-sky.jpg', 'Sany SR185 rotary piling rig drilling on a Suntech site in Dahej', 'h2', 'Our own piling rigs, kept in our own yard',
      '', [('Explore equipment', 'equipment-rentals/', 'primary'), ('Check availability', 'equipment-rentals/', 'light')]),
     ('team-walking.jpg', 'Suntech site crew in coveralls, helmets and safety glasses walking across a project site', 'h2', f"{metric('piles_installed')['number']} piles and counting",
      f"{metric_text('projects_completed')} completed projects and {metric_text('concrete_m3')} m³ of concrete placed since {ORG['founded']}: on average more than {metric('piles_per_year')['number']} piles a year.", [('See our projects', 'projects/', 'primary'), ('Foundation engineering', 'expertise/foundation-engineering/', 'light')]),
     ('toolbox-talk-2.jpg', 'Site crew in PPE at a toolbox talk before the shift', 'h2', 'Safety is planned before we mobilise',
      '', [('How we manage safety', 'how-we-work/safety/', 'primary'), ('How we work', 'how-we-work/', 'light')]),
    ]
    s_html = ''
    for i, (img, alt, tag, h, sub, btns) in enumerate(slides):
        b = ''.join(f'<a class="btn btn--{k}" href="{p.u(u)}">{t}</a>' for t, u, k in btns)
        s_html += f'<div class="slide{" is-on" if i == 0 else ""}" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(slides)}"{"" if i == 0 else " aria-hidden=\"true\""}>{pic(p, img, alt, eager=i == 0)}<div class="wrap"><{tag}>{h}</{tag}>{f'<p>{sub}</p>' if sub else ''}<div class="btns">{b}</div></div></div>'
    dots = ''.join(f'<button type="button" aria-label="Show slide {i+1}"{" aria-current=\"true\"" if i == 0 else ""}></button>' for i in range(len(slides)))
    counters = ''.join(f'<li><b data-tr="{n}" data-suffix="{s}">{int(n):,}{s}</b><span>{l}</span></li>' for n, s, l, src in SCALE)
    tiles = (tile(p, 'Foundation engineering', 'Bored, driven, precast and micro piles, D-walls, anchors and load tests.', p.u('expertise/foundation-engineering/'), 'rig-sr185-full.jpg') +
             tile(p, 'Civil works', 'Pile caps, pedestals, sub-structure and turnkey civil packages.', p.u('expertise/civil-works/'), 'civil-dahej.jpg') +
             tile(p, 'Ground improvement', 'Stone columns, vibro compaction and soil nailing.', p.u('expertise/ground-improvement/'), 'eq-stone-column.jpg') +
             tile(p, 'Equipment', 'Rental with skilled operators, and the fleet behind our own projects.', p.u('equipment-rentals/'), 'site-wide-dahej.jpg'))
    news = ''.join(f'<article><time datetime="{n["date"]}">{fdate(n["date"])} · {n["type"]}</time><h3><a href="{p.u("company/news/"+n["slug"]+"/")}">{esc(n["title"])}</a></h3></article>' for n in NEWS[:3])
    hero = f'''<section class="hero" aria-roledescription="carousel" aria-label="Suntech Infra highlights" data-carousel>
<div class="slides">{s_html}</div>
<div class="hero__ctrl"><div class="wrap"><button type="button" data-prev aria-label="Previous slide">{PREV}</button><div class="dots">{dots}</div><button type="button" data-next aria-label="Next slide">{NEXT}</button><button type="button" data-pause aria-label="Pause slideshow"><svg width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path d="M3 2h3v10H3zM8 2h3v10H8z" fill="currentColor"/></svg></button></div></div>
</section>'''
    if IMMERSIVE_HOME:
        names = ['Foundations', 'Fleet', 'Track record', 'Safety']
        media = ''.join(f'<div class="shero__img{" is-on" if i == 0 else ""}">{pic(p, img, alt, eager=i == 0)}</div>' for i, (img, alt, *_r) in enumerate(slides))
        texts = ''
        for i, (img, alt, tag, h, sub, btns) in enumerate(slides):
            (t1, u1, _), (t2, u2, _) = btns
            if names[i] == 'Track record':
                TR = METRICS['track_record']
                def stat(mid, lab):
                    m = metric(mid)
                    return f'<div class="tr__stat"><dt>{lab}</dt><dd><b data-tr="{m["value"]}">{m["number"]}</b><i>{m["suffix"]}</i></dd></div>'
                hm = metric(TR['hero'])
                head = (f'<{tag} class="tr__hero"><b data-tr="{hm["value"]}">{hm["number"]}</b><span>{TR["hero_label"]}</span></{tag}>'
                        f'<dl class="tr__stats tr__stats--big">{"".join(stat(st["metric"], st["label"]) for st in TR["stats"])}</dl>')
            else:
                head = f'<{tag} class="shero__h">{h}</{tag}>' + (f'<p class="shero__sub">{sub}</p>' if sub else '')
            texts += (f'<div class="shero__slide{" is-on" if i == 0 else ""}"{"" if i == 0 else " inert"} data-i="{i}">{head}'
                      f'<div class="shero__btns"><a class="shero__btn" href="{p.u(u1)}">{t1}</a><a class="shero__link" href="{p.u(u2)}">{t2} {ARW}</a></div></div>')
        steps = ''.join(f'<li><button type="button" data-go="{i}"{" aria-current=\"true\"" if i == 0 else ""}><span>{i+1:02d}</span> {n}</button></li>' for i, n in enumerate(names))
        hero = f'''<section class="shero" aria-label="Suntech Infra highlights" data-shero style="--n:{len(slides)}">
<div class="shero__stick">
<div class="shero__media">{media}</div><div class="shero__shade" aria-hidden="true"></div>
<div class="wrap shero__in">{texts}</div>
<div class="wrap shero__foot">
<ul class="shero__facts" aria-label="Company at a glance"><li>Since {ORG['founded']}</li><li>{metric_text('professionals')} professionals</li><li>{metric_text('equipment_units')} equipment</li><li>{listing()}</li></ul>
<ol class="shero__steps" aria-label="Highlights">{steps}</ol>
<p class="shero__hint" aria-hidden="true">Scroll</p>
</div></div></section>'''
    return f'''
{hero}
<section class="sec" aria-labelledby="who"><div class="wrap split">
<div><h2 id="who">Building beneath India's landmarks since {ORG['founded']}</h2>
<div class="prose" style="margin-top:16px"><p class="lede">Suntech Infra is a foundation engineering, civil works and heavy equipment company. We started in 2009 renting cranes in Delhi; today we design and install foundations, build the structures above them and run our own fleet.</p>
<p>Our clients are EPC contractors, developers, industrial owners and public bodies with difficult ground and tight programmes. We work across India, from refineries in Bihar and Gujarat to high-rises in Delhi NCR, and we are listed on the National Stock Exchange ({listing()}).</p></div>
<div class="btns" style="margin-top:24px"><a class="btn btn--line" href="{p.u('company/history/')}">Our history</a><a class="tlink" href="{p.u('company/leadership/')}">Leadership {ARW}</a></div></div>
<div class="split__img split__img--cage">{pic(p, 'cage-crew.jpg', 'Suntech crew in orange coveralls and helmets tying the base of a pile reinforcement cage')}</div>
</div></section>

<section aria-label="Company at a glance"><div class="wrap"><dl class="facts">
<div><dt>Founded</dt><dd>{ORG['founded']}</dd></div><div><dt>Professionals</dt><dd>{metric_text('professionals')}</dd></div><div><dt>Equipment</dt><dd>{metric_text('equipment_units')} units, own fleet</dd></div>
<div><dt>Listed on NSE Emerge</dt><dd>2 Jul 2025 · SUNTECH</dd></div><div><dt>Management systems</dt><dd>ISO certified</dd></div></dl></div></section>

<section class="sec sec--grey" aria-labelledby="solutions"><div class="wrap">
<div class="head"><div><h2 id="solutions">From foundations to complete engineering solutions</h2><p class="lede">One team from the first pile to the structure above it.</p></div><a class="btn btn--line" href="{p.u('expertise/')}">All expertise {ARW}</a></div>
<div class="tiles tiles--4">{tiles}</div></div></section>

<section class="sec--pmap" aria-label="Projects and where we have worked"><div class="wrap wrap--wide">{project_map(p, show=FEATURED)}</div></section>

<section class="sec scale" aria-labelledby="scale"><div class="wrap">
<h2 id="scale">Our work at scale</h2><p class="lede" style="margin-top:12px">What we have delivered since {ORG['founded']}, and the people and fleet behind it.</p>
<ul class="counters">{counters}</ul>

</div></section>


<section class="sec sec--grey" aria-labelledby="exp"><div class="wrap split">
<div><h2 id="exp">Start from the problem on your site</h2>
<ul class="ticks"><li><b>Weak or loose soil</b><span>Stone columns or vibro compaction strengthen the ground so foundations settle less.</span></li>
<li><b>Heavy loads and deep strata</b><span>Bored cast-in-situ piles from 400 to 2,000 mm, tested for vertical, lateral and pull-out load.</span></li>
<li><b>Deep excavation beside existing buildings</b><span>Diaphragm walls, secant piles and ground anchors hold the sides.</span></li>
<li><b>A tight programme</b><span>Our own rigs mobilise without waiting on hire markets, and pile caps start in parallel.</span></li></ul>
<p style="margin-top:20px"><a class="btn btn--line" href="{p.u('expertise/')}">Engineering expertise {ARW}</a></p></div>
<div class="split__img">{pic(p, 'dwall-cage-tkil.jpg', 'Reinforcement cage for a diaphragm wall panel being lifted at night, Dahej')}</div>
</div></section>

<section class="sec" aria-labelledby="fleet"><div class="wrap split">
<div class="split__img">{pic(p, 'rigs-crew.jpg', 'Crew in helmets and high-visibility vests beside a line of Suntech rotary piling rigs')}</div>
<div><h2 id="fleet">Our own fleet, available for hire</h2><p class="lede" style="margin-top:12px">Hire machines with skilled operators, or mobilise a complete piling spread with our crew.</p>
<ul class="ticks" style="margin-top:20px"><li><b>Rotary piling rigs</b><span>Sany SR 155 to SR 360 and MAIT HR 180.</span></li><li><b>Cranes and lifting</b><span>Crawler cranes, mobile cranes and man lifts.</span></li><li><b>Concreting</b><span>Boom placers, concrete pumps and transit mixers.</span></li><li><b>Retention and ground</b><span>D-wall grab, vibro hammers and shotcrete machines.</span></li></ul>
<div class="btns" style="margin-top:24px"><a class="btn btn--primary" href="{p.u('equipment-rentals/', 'availability')}">Check availability</a><a class="btn btn--line" href="{p.u('equipment-rentals/')}">Explore equipment</a></div></div>
</div></section>

<section class="sec sec--grey" aria-labelledby="hseq"><div class="wrap">
<div class="head"><div><h2 id="hseq">Safety, quality and sustainability</h2><p class="lede">Planned before mobilisation, checked on site, recorded for handover.</p></div></div>
<div class="tiles tiles--3">{tile(p, 'Safety', 'Safety plans for every task, inductions, toolbox talks and medical facilities.', p.u('how-we-work/safety/'), 'training-assembly-2.jpg')}{tile(p, 'Quality', 'Site laboratories, pile integrity tests and load tests.', p.u('how-we-work/quality/'), 'lab-interior.jpg')}{tile(p, 'Sustainability', 'Owned, maintained equipment and statutory compliance on every site.', p.u('how-we-work/sustainability/'), 'hse-park.jpg')}</div>
</div></section>

<section class="sec sec--grey" aria-labelledby="purpose"><div class="wrap">
<h2 id="purpose">What we stand for</h2>
<div class="purpose">
<div><h3>Vision</h3><p>India's most dependable and honest infrastructure company, defined by safety, quality and timelines.</p></div>
<div><h3>Mission</h3><p>We strive for the second job, built on trust and delivered with integrity.</p></div>
<div><h3>Promise</h3><p>We provide advice when your business needs it, not just when you ask for it.</p></div></div>
<h3 class="purpose__vh">Our values</h3><ul class="values"><li>Safety</li><li>Quality</li><li>Timeliness</li><li>Integrity</li><li>Engineering judgement</li></ul>
</div></section>
<section class="sec" aria-labelledby="clients"><div class="wrap">
<div class="head"><div><h2 id="clients">Clients and partners</h2><p class="lede">EPC contractors and owners we have worked with.</p></div><a class="btn btn--line" href="{p.u('company/clients/')}">Clients and testimonials {ARW}</a></div>
{logo_marquee(p, ['Larsen &amp; Toubro','Maire Tecnimont','Air Products','McDermott','Technip Energies','Tata Projects','Shapoorji Pallonji','Megha Engineering','ISGEC','Adani','IndianOil','NTPC','HRRL','Delhi Metro Rail Corporation','Delhi International Airport','Afcons','Ahluwalia Contracts','ITD Cementation','SAM India Builtwell','Arabtec','DLF','Jaypee Group','Paras Buildtech','World Trade Center Noida','Samsung','UltraTech','NBCC','HCC','Unity Group','HURL','NCRTC','Leighton','Mace','J. Kumar','NCC','NKG Infrastructure','Central Park','Triveni Engineering','Viridian RED','Bhilai Engineering Corporation','Power Mech','JMC Projects','Raheja Developers','Supertech','UP Rajkiya Nirman Nigam','Indiabulls','Experion Developers'])}
{quote_rotator(p)}
</div></section>

<section class="sec sec--grey" aria-labelledby="news"><div class="wrap">
<div class="head"><div><h2 id="news">Latest news and announcements</h2></div><a class="btn btn--line" href="{p.u('company/news/')}">All news {ARW}</a></div>
<div class="news news--row">{news}</div></div></section>
<section class="sec" aria-labelledby="more"><div class="wrap">
<h2 id="more" style="margin-bottom:20px">More about Suntech Infra</h2><div class="irnav">
<a href="{p.u('company/history/')}">History and milestones<span>From an equipment yard to a listed company</span></a><a href="{p.u('company/leadership/')}">Leadership and management<span>The team running Suntech</span></a>
<a href="{p.u('company/our-people/')}">Our people<span>{metric_text('professionals')} professionals</span></a><a href="{p.u('company/clients/')}">Clients and partners<span>Who we work with</span></a>
<a href="{p.u('company/news/')}">News and stories<span>Orders, results, site stories</span></a><a href="{p.u('company/careers/')}">Careers<span>Work with us</span></a>
<a href="{p.u('company/governance/')}">Corporate governance<span>Board and committees</span></a><a href="{p.u('company/policies/')}">Policies and compliance<span>Codes and policies</span></a><a href="{p.u('company/contact/')}">Contact us<span>Head office, New Delhi</span></a></div></div></section>
{band(p, 'Planning a foundation package?', 'Send us the site location and drawings. An engineer reviews the ground data and replies with a method and programme.')}'''

# ======================= EXPERTISE =======================
def expertise_index(p):
    tiles = ''.join(tile(p, e['name'], e['short'], p.u('expertise/'+e['slug']+'/'), e['img']) for e in EXPERTISE)
    return pagehead(p, [('Expertise', None)], 'Engineering expertise', 'Foundation, ground and civil engineering for industrial and infrastructure projects, delivered with our own fleet.', 'rig-panorama.jpg',
                    f'<div class="btns"><a class="btn btn--primary" href="{p.u("request-a-quote/")}">Discuss a project</a></div>') + f'''
<section class="sec"><div class="wrap"><div class="tiles tiles--4">{tiles}</div></div></section>
<section class="sec sec--grey"><div class="wrap">
<div class="head"><div><h2>Which method fits your site?</h2><p class="lede">A starting point. We confirm the method from your soil investigation and loads.</p></div></div>
<div class="scroll"><table class="reg"><thead><tr><th scope="col">Situation on site</th><th scope="col">Usual method</th><th scope="col">Where to read more</th></tr></thead><tbody>
<tr><td>Heavy structural loads, deep competent strata</td><td>Bored cast-in-situ piles</td><td><a href="{p.u('expertise/foundation-engineering/')}">Foundation engineering</a></td></tr>
<tr><td>Restricted headroom or access, underpinning</td><td>Micro piles</td><td><a href="{p.u('expertise/foundation-engineering/')}">Foundation engineering</a></td></tr>
<tr><td>Deep basement next to existing buildings</td><td>Diaphragm walls, secant piles, ground anchors</td><td><a href="{p.u('expertise/foundation-engineering/')}">Foundation engineering</a></td></tr>
<tr><td>Soft clay or loose fill under moderate loads</td><td>Stone columns, vibro compaction</td><td><a href="{p.u('expertise/ground-improvement/')}">Ground improvement</a></td></tr>
<tr><td>Piling plus caps and pedestals on a tight programme</td><td>Piling and civil as one package</td><td><a href="{p.u('expertise/civil-works/')}">Civil works</a></td></tr>
</tbody></table></div></div></section>
{band(p, 'Talk to an engineer', 'Share your soil report, loads and programme. We reply with a method, equipment and timeline.')}'''

DIAG_PILE = '''<figure style="margin:28px 0 0"><svg viewBox="0 0 760 300" role="img" aria-label="Bored cast-in-situ pile sequence: drill the bore, clean the base, lower the cage, concrete by tremie, finished pile" style="width:100%;height:auto;background:#F2F4F7;border-radius:8px">
<rect x="0" y="120" width="760" height="180" fill="#DCE0E6"/><line x1="0" y1="120" x2="760" y2="120" stroke="#03326E" stroke-width="3"/>
<g font-family="Montserrat,Arial" font-size="13" fill="#14213A" text-anchor="middle">
<rect x="58" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="74" y="40" width="12" height="160" fill="#5A6472"/><text x="80" y="290">1. Drill the bore</text>
<rect x="208" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="214" y="246" width="32" height="12" fill="#5A6472"/><text x="230" y="290">2. Clean the base</text>
<rect x="358" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="366" y="70" width="28" height="186" fill="none" stroke="#03326E" stroke-width="2" stroke-dasharray="6 4"/><text x="380" y="290">3. Lower the cage</text>
<rect x="508" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="508" y="190" width="44" height="70" fill="#9AA3AF"/><rect x="526" y="60" width="8" height="190" fill="#F5801D"/><text x="530" y="290">4. Tremie concrete</text>
<rect x="658" y="120" width="44" height="140" fill="#9AA3AF"/><rect x="644" y="104" width="72" height="20" fill="#03326E"/><text x="680" y="290">5. Pile and cap</text></g>
<text x="16" y="112" font-family="Open Sans,Arial" font-size="12" fill="#5A6472">Ground level</text></svg>
<figcaption class="fine" style="margin-top:8px">Standard sequence for a bored cast-in-situ pile. Diagram, not to scale.</figcaption></figure>'''
DIAG_SC = '''<figure style="margin:28px 0 0"><svg viewBox="0 0 760 260" role="img" aria-label="Vibro stone column sequence: penetrate with the vibrator, feed stone, compact in lifts, finished column" style="width:100%;height:auto;background:#F2F4F7;border-radius:8px">
<rect x="0" y="80" width="760" height="180" fill="#DCE0E6"/><rect x="0" y="80" width="760" height="110" fill="#E9ECF0"/><line x1="0" y1="80" x2="760" y2="80" stroke="#03326E" stroke-width="3"/>
<g font-family="Montserrat,Arial" font-size="13" fill="#14213A" text-anchor="middle">
<rect x="116" y="20" width="18" height="190" fill="#5A6472"/><text x="125" y="248">1. Penetrate</text>
<rect x="306" y="20" width="18" height="170" fill="#5A6472"/><circle cx="315" cy="200" r="10" fill="#9AA3AF"/><text x="315" y="248">2. Feed stone</text>
<rect x="496" y="20" width="18" height="110" fill="#5A6472"/><rect x="488" y="130" width="34" height="80" rx="10" fill="#9AA3AF"/><text x="505" y="248">3. Compact in lifts</text>
<rect x="666" y="80" width="38" height="130" rx="10" fill="#9AA3AF"/><text x="685" y="248">4. Finished column</text></g>
<text x="16" y="110" font-family="Open Sans,Arial" font-size="12" fill="#5A6472">Soft layer</text></svg>
<figcaption class="fine" style="margin-top:8px">Vibro stone column sequence. Diagram, not to scale.</figcaption></figure>'''

def expertise_page(e):
    def body(p):
        tech = ''.join(f'<li><b>' + (f'<a href="{p.u(tech_href(t))}">{esc(t)}</a>' if tech_href(t) else esc(t)) + f'</b><span>{esc(d)}</span></li>' for t, d in e['techniques'])
        eqs = ''.join(eq_card(p, EQ_BY[s]) for s in e['equip'])
        cs = ''.join(case_card(p, CASE_BY[s]) for s in e['projects'])
        faq = ''.join(f'<details><summary>{esc(q)}</summary><div class="in"><p>{esc(a)}</p></div></details>' for q, a in e['faq'])
        diag = DIAG_PILE if e['slug'] == 'foundation-engineering' else DIAG_SC if e['slug'] == 'ground-improvement' else ''
        others = ''.join(f'<li><a href="{p.u("expertise/"+o["slug"]+"/")}">{o["name"]}</a></li>' for o in EXPERTISE if o is not e)
        return pagehead(p, [('Expertise', 'expertise/'), (e['name'], None)], e['name'], e['lead'], e['img'],
                        f'<div class="btns"><a class="btn btn--primary" href="{p.u("request-a-quote/")}">Discuss a project</a><a class="btn btn--light" href="{p.u("projects/")}">See projects</a></div>') + f'''
<section class="sec"><div class="wrap case"><div>
<section aria-labelledby="m"><h2 id="m">Methods and how they work</h2><ul class="ticks">{tech}</ul>{diag}</section>
<section aria-labelledby="ap"><h2 id="ap">Applications and industries</h2><ul class="ticks">{''.join(f'<li><b>{esc(a)}</b></li>' for a in e['apps'])}</ul></section>
<section aria-labelledby="lim"><h2 id="lim">Capabilities and limits</h2><p class="prose">{esc(e['limits'])}</p></section>
{f'<section aria-labelledby="faq"><h2 id="faq">Common questions</h2><div class="acc">{faq}</div></section>' if faq else ''}
</div><aside><div class="toc"><h2 style="font-size:1rem">On this page</h2><ol><li><a href="#m">Methods</a></li><li><a href="#ap">Applications</a></li><li><a href="#lim">Capabilities and limits</a></li><li><a href="#eq">Equipment</a></li><li><a href="#pr">Projects</a></li></ol>
<h2 style="font-size:1rem;margin-top:18px">Other expertise</h2><ul style="padding-left:18px;line-height:1.9">{others}</ul>
<a class="btn btn--primary" style="width:100%;margin-top:16px" href="{p.u('request-a-quote/')}">Request a Quote</a></div></aside></div></section>
<section id="eq" class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Equipment we use</h2></div><a class="btn btn--line" href="{p.u('equipment-rentals/')}">Full catalogue {ARW}</a></div><div class="eqgrid">{eqs}</div></div></section>
<section id="pr" class="sec"><div class="wrap"><div class="head"><div><h2>Related projects</h2></div><a class="btn btn--line" href="{p.u('projects/')}">All projects {ARW}</a></div>
{f'<div class="cards">{cs}</div>' if cs else '<p class="empty">Case studies for this service are being prepared. <a href="' + p.u('projects/') + '">Browse the full project register</a>.</p>'}</div></section>
{band(p, 'Discuss your ' + e['name'].lower() + ' package', 'Send us the soil report, loads and programme. An engineer replies with a method.')}'''
    ld = [{'@context':'https://schema.org','@type':'Service','name':e['name'],'serviceType':e['name'],'description':e['lead'],'provider':{'@id':D+'/#org'},'areaServed':'IN'}]
    if e['faq']: ld.append({'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q, a in e['faq']]})
    page(f'expertise/{e["slug"]}/', e['name'] + ' services in India', e['lead'][:155], body, 'expertise/', [('Expertise', 'expertise/'), (e['name'], None)], ld, og=e['img'] or 'fleet-wide.jpg')

# ======================= PROJECTS =======================
def lonlat(lon, lat):
    import math
    x0, x1, y0, y1 = 68, 97.5, 6.5, 37.2
    return ( (lon - x0) / (x1 - x0) * 620 + 10, (y1 - lat) / (y1 - y0) * 700 + 10 )
def india_svg():
    out = json.load(open('INDIA_OUTLINE.json')); st = json.load(open('INDIA_STATES.json'))
    def path(coords, step):
        d = ''
        for poly in coords:
            for ring in poly:
                pts = ring[::step] if len(ring) > 40 else ring
                if len(pts) < 3: continue
                d += 'M' + 'L'.join('%.1f,%.1f' % lonlat(x, y) for x, y in pts) + 'Z'
        return d
    land = path(out['geometry']['coordinates'], 6)
    states = ''.join(f'<path class="st" d="{path(f["geometry"]["coordinates"] if f["geometry"]["type"]=="MultiPolygon" else [f["geometry"]["coordinates"]], 8)}"/>' for f in st['features'])
    return land, states

def state_paths(names):
    """Filled outlines of the named states (for the featured-project glow)."""
    st = json.load(open('INDIA_STATES.json')); out = {}
    for f in st['features']:
        n = f['properties'].get('name')
        if n not in names: continue
        g = f['geometry']; coords = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        d = ''
        for poly in coords:
            for ring in poly:
                pts = ring[::4] if len(ring) > 40 else ring
                if len(pts) >= 3: d += 'M' + 'L'.join('%.1f,%.1f' % lonlat(x, y) for x, y in pts) + 'Z'
        out[n] = d
    return out

def project_map(p, hid='pm', show=None):
    """Interactive project map: clustered markers; each project links to its case study or its register row."""
    land, states = india_svg()
    items = []
    for r in REG:
        if r['lat'] is None: continue
        c = CASE_BY.get(r['case'])
        name = c['title'] if c else r['name']; place = c['place'] if c else r['place']
        status = ('Completed' if 'ompleted' in c['status'] else 'In progress') if c else r['status']
        href = p.u('projects/' + c['slug'] + '/') if c else p.u('projects/', 'p-' + str(r['id']))
        x, y = lonlat(r['lon'], r['lat'])
        items.append(dict(id=r['id'], n=name, pl=place, st=status, sec=c['sector'] if c else r['sector'], h=href, cs=bool(c), x=round(x, 1), y=round(y, 1)))
    # greedy clustering in map units
    clusters = []
    for it in sorted(items, key=lambda i: (-i['cs'], i['id'])):
        for cl in clusters:
            if (cl['x'] - it['x']) ** 2 + (cl['y'] - it['y']) ** 2 < 13 ** 2:
                cl['m'].append(it); n = len(cl['m'])
                cl['x'] = (cl['x'] * (n - 1) + it['x']) / n; cl['y'] = (cl['y'] * (n - 1) + it['y']) / n
                break
        else:
            clusters.append(dict(x=it['x'], y=it['y'], m=[it]))
    # coarser clusters for the phone overview (bigger tap targets)
    coarse = []
    for it in sorted(items, key=lambda i: (-i['cs'], i['id'])):
        for cl in coarse:
            if (cl['x'] - it['x']) ** 2 + (cl['y'] - it['y']) ** 2 < 42 ** 2:
                cl['m'].append(it); n = len(cl['m'])
                cl['x'] = (cl['x'] * (n - 1) + it['x']) / n; cl['y'] = (cl['y'] * (n - 1) + it['y']) / n
                break
        else:
            coarse.append(dict(x=it['x'], y=it['y'], m=[it]))
    mkc = ''
    for cl in coarse:
        m = cl['m']; ids = ','.join(str(i['id']) for i in m); ong = any(i['st'] == 'In progress' for i in m)
        if len(m) == 1:
            i = m[0]
            mkc += (f'<a class="mkc mk--{"ong" if ong else "com"}" href="{i["h"]}" data-ids="{ids}" aria-label="{esc(i["n"])}, {esc(i["pl"])}, {esc(i["st"])}">'
                    f'<circle class="hit" cx="{cl["x"]:.1f}" cy="{cl["y"]:.1f}" r="30"/><circle class="v" cx="{cl["x"]:.1f}" cy="{cl["y"]:.1f}" r="13"/></a>')
        else:
            mkc += (f'<a class="mkc mk--cl{" mk--hasong" if ong else ""}" href="{p.u("projects/")}" role="button" data-ids="{ids}" aria-label="{len(m)} projects near {esc(m[0]["pl"])}. Zoom in.">'
                    f'<circle class="hit" cx="{cl["x"]:.1f}" cy="{cl["y"]:.1f}" r="32"/><circle class="v" cx="{cl["x"]:.1f}" cy="{cl["y"]:.1f}" r="{min(17 + 2.4 * (len(m) - 1) ** 0.5, 27):.1f}"/>'
                    f'<text x="{cl["x"]:.1f}" y="{cl["y"] + 7:.1f}" text-anchor="middle">{len(m)}</text></a>')
    mk = ''
    for k, cl in enumerate(clusters):
        m = cl['m']; ids = ','.join(str(i['id']) for i in m)
        if len(m) == 1:
            i = m[0]; cls = 'mk mk--' + ('ong' if i['st'] == 'In progress' else 'com') + (' mk--case' if i['cs'] else '')
            mk += (f'<a class="{cls}" href="{i["h"]}" data-ids="{ids}" aria-label="{esc(i["n"])}, {esc(i["pl"])}, {esc(i["st"])}">'
                   f'<circle cx="{cl["x"]:.1f}" cy="{cl["y"]:.1f}" r="{7 if i["cs"] else 5.5}"/></a>')
        else:
            r_ = min(9 + 2.2 * (len(m) - 1) ** 0.5, 19)
            ong = any(i['st'] == 'In progress' for i in m)
            mk += (f'<a class="mk mk--cl{" mk--hasong" if ong else ""}" href="{p.u("projects/")}" role="button" data-ids="{ids}" '
                   f'aria-label="{len(m)} projects near {esc(m[0]["pl"])}. Open the list.">'
                   f'<circle cx="{cl["x"]:.1f}" cy="{cl["y"]:.1f}" r="{r_:.1f}"/><text x="{cl["x"]:.1f}" y="{cl["y"] + 4:.1f}" text-anchor="middle">{len(m)}</text></a>')
    data = json.dumps({str(i['id']): {k: i[k] for k in ('n', 'pl', 'st', 'sec', 'h', 'cs')} for i in items}, ensure_ascii=False).replace('</', '<\\/')
    n_com = sum(1 for i in items if i['st'] != 'In progress'); n_ong = len(items) - n_com
    n_states = len({r['state'] for r in REG if r['state']})
    bg = glow = feat = ''; cls = ''
    if show:
        cls = ' pmap--show'
        cs = [CASE_BY[s_] for s_ in show]
        sp = state_paths({c['state'] for c in cs})
        glow = (f'<defs><filter id="{hid}-blur" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="16"/></filter></defs>'
                f'<g class="pmap__glow" aria-hidden="true" filter="url(#{hid}-blur)">' + ''.join(f'<path data-state="{esc(n)}" d="{d}"/>' for n, d in sp.items()) + '</g>'
                f'<g class="pmap__tint" aria-hidden="true">' + ''.join(f'<path data-state="{esc(n)}" d="{d}"/>' for n, d in sp.items()) + '</g>')
        bg = '<div class="pmap__bg" aria-hidden="true">' + ''.join(f'<div class="pmap__bgi{" is-on" if i == 0 else ""}">{pic(p, c["img"][0], "", eager=i == 0)}</div>' for i, c in enumerate(cs)) + '</div>'
        slides = ''
        for i, c in enumerate(cs):
            done = 'ompleted' in c['status']; title = ARTICLES.get(c['slug'], {}).get('headline', c['title'])
            rid = ','.join(str(r['id']) for r in REG if r['case'] == c['slug'])
            slides += (f'<article class="pmap__fs{" is-on" if i == 0 else ""}" data-state="{esc(c["state"])}" data-tone="{"com" if done else "ong"}" data-ids="{rid}"{"" if i == 0 else " hidden"}>'
                       f'<span class="pchip pchip--{"com" if done else "ong"}">{esc(c["status"])}</span>'
                       f'<h3><a href="{p.u("projects/"+c["slug"]+"/")}">{esc(title)}</a></h3><p class="pcard__loc">{PIN}{esc(c["place"])}</p></article>')
        feat = (f'<div class="pmap__feat" role="group" aria-label="Featured project">'
                f'<div class="pmap__fhd"><b>Featured project</b><span class="pmap__fn" aria-live="polite">1 / {len(cs)}</span></div>'
                f'<div class="pmap__fbody" aria-live="off">{slides}</div>'
                '</div>')
    return f'''<div class="pmap{cls}" id="{hid}" data-pmap>{bg}
<div class="pmap__side">
<h2 id="{hid}-h">Where we have worked</h2>
<p class="lede" style="margin-top:10px">{len(items)} mapped project sites across {n_states} states. Select a dot to open the project; numbered circles group sites that sit close together.</p>
<div class="pmap__legend" role="group" aria-label="Show projects by status">
<button type="button" aria-pressed="true" data-st="In progress"><i class="dot dot--ong"></i>In progress <b>{n_ong}</b></button>
<button type="button" aria-pressed="true" data-st="Completed"><i class="dot dot--com"></i>Completed <b>{n_com}</b></button>
<span class="pmap__key"><i class="dot dot--case"></i>Larger dot: case study available</span></div>
<p style="margin-top:20px"><a class="btn btn--line" href="{p.u('projects/')}">{'See all '+str(len(REG))+' projects' if show else 'Browse all projects'} {ARW}</a></p>
<p class="fine" style="margin-top:14px">{'Photos and the glowing state follow the featured project. Orange: in progress. Blue: completed. ' if show else ''}Locations are city-level where the exact site is not recorded. Client names are hidden until approved.</p></div>
<div class="pmap__stage"><div class="pmap__bar"><div class="pmap__chips" role="group" aria-label="Show projects by status">
<button type="button" aria-pressed="true" data-st="In progress"><i class="dot dot--ong"></i>In progress <b>{n_ong}</b></button>
<button type="button" aria-pressed="true" data-st="Completed"><i class="dot dot--com"></i>Completed <b>{n_com}</b></button></div>
<button type="button" class="pmap__reset" hidden>All India</button></div>
<svg viewBox="0 0 640 720" role="group" aria-labelledby="{hid}-h"><path class="land" d="{land}"/>{glow}{states}<g class="pmap__mk">{mk}</g><g class="pmap__mkc">{mkc}</g></svg>
<div class="pmap__sheet" aria-live="polite"><div class="pmap__sheetin"><p class="pmap__hint"><b>{len(items)} project sites</b> Tap a circle to zoom in, then tap a dot to see the project.</p>
<a class="btn btn--line btn--sm" href="{p.u('projects/')}">Browse all projects {ARW}</a></div></div>
<div class="pmap__tip" role="tooltip" hidden></div>
<div class="pmap__pop" role="dialog" aria-modal="false" aria-label="Projects at this location" hidden></div>{feat}</div>
<script type="application/json" class="pmap__data">{data}</script></div>'''

def projects_index(p):
    land, states = india_svg()
    dots = ''
    for r in REG:
        if r['lat'] is None: continue
        x, y = lonlat(r['lon'], r['lat'])
        dots += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" data-ref="{r["id"]}"><title>{esc(r["name"])}, {esc(r["place"])}</title></circle>'
    opts = lambda key: ''.join(f'<option>{esc(v)}</option>' for v in sorted({r[key] for r in REG} | ({c[key] for c in CASES} if key in ('sector','state','status','tech','work') else set())) if v)
    rows = ''
    for r in REG:
        c = CASE_BY.get(r['case'])
        if c:
            r = dict(r, name=c['title'], place=c['place'], sector=c['sector'], tech=c['tech'], work=c['work'], state=c['state'], status='Completed' if 'ompleted' in c['status'] else 'In progress')
        name = f'<a href="{p.u("projects/"+c["slug"]+"/")}">{esc(r["name"])}</a> <span class="tag tag--case">Case study</span>' if c else esc(r['name'])
        rows += f'<tr id="p-{r["id"]}" data-ref="{r["id"]}" data-sector="{esc(r["sector"])}" data-state="{esc(r["state"])}" data-work="{esc(r["work"])}" data-tech="{esc(r["tech"])}" data-status="{esc(r["status"])}" data-text="{esc((r["name"]+" "+r["place"]).lower())}"><td>{name}</td><td>{esc(r["place"])}</td><td>{esc(r["sector"])}</td><td>{esc(r["tech"])}</td><td>{r["status"]}</td></tr>'
    cards = ''.join(case_card(p, c).replace('<a class="card pcard"', f'<a class="card pcard" data-sector="{esc(c["sector"])}" data-state="{esc(c["state"])}" data-work="{esc(c["work"])}" data-tech="{esc(c["tech"])}" data-status="{esc("Completed" if "ompleted" in c["status"] else "In progress")}" data-text="{esc((c["title"]+" "+c["place"]+" "+c["owner"]).lower())}"', 1) for c in CASES)
    sel = lambda i, l, key, extra='': f'<div><label for="f-{i}">{l}</label><select id="f-{i}" data-filter="{key}"><option value="">All</option>{extra or opts(key)}</select></div>'
    return pagehead(p, [('Projects', None)], 'Projects', f'{len(REG)} projects across 14 states: refineries, power plants, metros, high-rises and industrial plants. Filter by sector, location, type of work, technique and status.') + f'''
<section class="sec" style="padding-top:32px"><div class="wrap">
<div class="filters" role="search" aria-label="Filter projects">
<div class="filters__row">{sel('sector','Sector','sector')}{sel('state','Location','state')}{sel('work','Type of work','work')}{sel('tech','Technique','tech')}{sel('status','Status','status','<option>Completed</option><option>In progress</option>')}</div>
<div><label for="f-q">Search projects</label><input type="search" id="f-q" data-filter="q" placeholder="Project, city or client"></div>
<div class="filters__foot"><p class="count" aria-live="polite" data-count-out></p><button type="button" class="clear" data-clear>Clear filters</button></div></div>

<h2 style="margin:48px 0 20px">Case studies</h2>
<div class="cards" data-cases>{cards}</div>
<p class="empty" data-cases-empty hidden>No case studies match these filters. The project register below may still list matches.</p>

<div class="mapwrap" style="margin-top:56px">
<div><h2>Where we have worked</h2><p class="lede" style="margin-top:10px">Each dot is a project location. Dots fade when a filter excludes them. Locations are city-level where the exact site is not recorded.</p>
<div class="legend"><span><i style="background:var(--navy)"></i>Project</span><span><i style="background:var(--orange)"></i>Highlighted</span></div>
<p class="fine" style="margin-top:12px">Three records have no mapped location (salt handling system packages, Amreli and Odisha bridge).</p></div>
<div class="map"><svg viewBox="0 0 640 720" role="img" aria-label="Map of India with project locations"><path class="land" d="{land}"/>{states}<g data-dots>{dots}</g></svg></div></div>

<h2 style="margin:56px 0 16px">Project register</h2>
<div class="scroll"><table class="reg" data-register><caption class="sr">All projects</caption><thead><tr><th scope="col">Project</th><th scope="col">Location</th><th scope="col">Sector</th><th scope="col">Technique</th><th scope="col">Status</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="fine" style="margin-top:14px">Source: Suntech project map (99 work-order records, combined into one row per site) and ongoing job register, 1 Oct 2026. Client names are hidden until approved for publication. Duplicate work orders for one site are shown once.</p>
</div></section>
{band(p, 'Have a project like these?', 'Tell us the site, scope and programme.')}'''

def case_page(c):
    a = ARTICLES.get(c['slug'], {})
    title = a.get('headline', c['title'])
    def body(p):
        from urllib.parse import quote
        imgs = c['img']
        todo = lambda s: re.sub(r'\[([^\]]+)\]', r'<span class="todo">[\1]</span>', esc(s))
        ex = next((e for e in EXPERTISE if c['slug'] in e['projects']), EXPERTISE[0])
        sol, mk, te = case_tags(c)
        tlinks = [(n, tech_href(n) or u) for n, u in (a.get('techniques') or [(c['tech'], 'expertise/'+ex['slug']+'/')])]
        sec_slug = {'Building':'sector-building','Refinery':'sector-refinery','Power':'sector-power','Industrial':'sector-industrial'}.get(c['sector'])
        mk_href = p.u('projects/', sec_slug) if sec_slug else p.u('projects/')
        tl = ' / '.join(f'<a href="{p.u(u)}">{esc(t)}</a>' for t, u in tlinks)
        tags = (f'<div><h2>Solutions</h2><p>{" / ".join(esc(x) for x in sol)}</p></div>'
                f'<div><h2>Markets</h2><p><a href="{mk_href}">{esc(mk[0])}</a></p></div>'
                f'<div><h2>Techniques</h2><p>{tl}</p></div>')
        def quote_fig(q, who):
            return f'<figure class="pquote"><blockquote>“{todo(q)}”</blockquote><figcaption>{todo(who)}</figcaption></figure>'
        if a:
            qs = a.get('quotes', [])
            parts = []
            for i, (h, paras) in enumerate(a['sections']):
                parts.append(f'<h3>{esc(h)}</h3>' + ''.join(f'<p>{todo(x)}</p>' for x in paras))
                if i in (1, 2) and len(qs) > i - 1:
                    parts.append(quote_fig(*qs[i - 1]))
            story = ''.join(parts)
            facts = a['facts']
            lead = a['standfirst']
        else:
            story = (f'<h3>Overview</h3><p>{todo(c["overview"])}</p><h3>The challenge</h3><p>{todo(c["challenge"])}</p>'
                     f'<h3>Scope of work</h3><p>{todo(c["scope"])}</p><h3>Our solution</h3><p>{todo(c["solution"])}</p>'
                     f'<h3>Quality and safety</h3><p>{todo(c["quality"])}</p><p>{todo(c["safety"])}</p>'
                     + (quote_fig(TESTIMONIAL[c['testimonial']]['quote'], TESTIMONIAL[c['testimonial']]['who']) if c.get('testimonial') else ''))
            facts = [('Owner', c['owner']), ('Suntech business', c['work'])] + [f for f in c['facts'] if f[0] not in ('Owner', 'Suntech business', 'Equipment', 'Period', 'Status')] + [('Equipment', c['equip']), ('Period', c['year']), ('Status', c['status'])]
            lead = c['overview']
        fbox = ''.join(f'<div><dt>{esc(k)}</dt><dd>{todo(v)}</dd></div>' for k, v in facts)
        gal = ''.join(f'<img src="{p.img(i)}" alt="{esc(c["title"])}, site photograph" loading="lazy">' for i in imgs[1:])
        gal = f'<div class="gallery" style="margin-top:32px">{gal}</div>' if gal else ''
        rel = ''.join(case_card(p, CASE_BY[s]) for s in c['related'] if s in CASE_BY)
        url = f'{D}/projects/{c["slug"]}/'
        share = (f'<a href="https://www.linkedin.com/sharing/share-offsite/?url={quote(url, safe="")}" target="_blank" rel="noopener">LinkedIn</a>'
                 f'<a href="https://wa.me/?text={quote(title + " " + url, safe="")}" target="_blank" rel="noopener">WhatsApp</a>'
                 f'<a href="mailto:?subject={quote(title)}&amp;body={quote(url, safe="")}">Email</a>'
                 f'<button type="button" data-copy="{url}">Copy link</button>')
        draft = ('<p class="draftnote"><span class="todo">Draft: awaiting client approval of name, text and photos, and the project '
                 'manager\'s check of every figure. Not for publication.</span></p>') if a.get('draft') else ''
        hero = pic(p, imgs[0] if imgs else None, title, eager=True)
        return (f'<div class="diffuse diffuse--soft"><div class="wrap">{crumbs(p, [("Projects","projects/"),(title,None)])}{draft}'
                f'<header class="phead"><div class="phead__t"><h1>{esc(title)}</h1><p class="pcard__loc phead__loc">{PIN}{esc(c["place"])}</p>'
                f'<p class="phead__lead">{todo(lead)}</p></div><div class="phead__tags">{tags}</div></header>'
                f'<div class="stage phead__img">{hero}</div></div></div>'
                f'<section class="sec"><div class="wrap story"><article class="story__body"><h2>The project</h2>{story}{gal}'
                f'<div class="share"><span>Share</span>{share}</div></article>'
                f'<aside class="story__side"><div class="pfacts"><h2>Project facts</h2><dl>{fbox}</dl>'
                f'<p class="pfacts__dl"><span class="todo">[Download project sheet (PDF): added after approval]</span></p>'
                f'<a class="btn btn--primary" href="{p.u("request-a-quote/")}">Request a quote</a>'
                f'<a class="btn btn--line" href="{p.u("company/contact/")}">Get assistance</a></div></aside></div></section>'
                f'<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Related projects</h2></div>'
                f'<a class="btn btn--line" href="{p.u("projects/")}">View more projects {ARW}</a></div><div class="cards">{rel}</div>'
                f'<p style="margin-top:20px"><a class="tlink" href="{p.u("expertise/"+ex["slug"]+"/")}">{ex["name"]} {ARW}</a></p></div></section>'
                + band(p, 'Plan a similar project', 'Send the site location, drawings and programme.'))
    ld = [{'@context':'https://schema.org','@type':'Article','headline':title,'description':a.get('meta', c['overview']),'about':c['tech'],
           'locationCreated':{'@type':'Place','name':c['place']},'author':{'@id':D+'/#org'},'publisher':{'@id':D+'/#org'},
           'image':[D+'/img/'+i for i in c['img']] or None, 'datePublished':a.get('published')}]
    ld[0] = {k: v for k, v in ld[0].items() if v}
    page(f'projects/{c["slug"]}/', a.get('headline', f'{c["title"]}, {c["place"].split(",")[-1].strip()}'), a.get('meta', f'{c["overview"]} {c["place"]}.')[:158], body, 'projects/', [('Projects','projects/'),(title,None)], ld, og=c['img'][0] if c['img'] else 'fleet-wide.jpg')

# ======================= EQUIPMENT =======================
def eq_items(p):
    out = ''
    for e in EQUIP:
        if e['models']: out += ''.join(eq_card(p, e, m) for m in e['models'])
        else: out += eq_card(p, e)
    return out

def eq_options():
    return ''.join(f'<option>{esc(m[0])}</option>' for e in EQUIP for m in (e['models'] or [(e['name'],)]))

def equipment_index(p):
    tabs = '<button type="button" role="tab" aria-controls="eq-list" class="tab" aria-selected="true" data-tab="">All equipment</button>' + ''.join(f'<button type="button" role="tab" aria-controls="eq-list" class="tab" aria-selected="false" data-tab="{esc(c)}" id="cat-{slugify(c)}">{esc(c)}</button>' for c in EQ_CATS)
    faq = [('Do you hire equipment with operators?', 'Yes. Every machine is hired with a trained operator, and our plant team supports maintenance through the hire.'),
           ('Where can you mobilise to?', 'We work across India. Mobilisation time depends on the machine and site; we confirm it with availability.'),
           ('Can I hire a complete piling spread?', 'Yes: rigs, service cranes, boom placers and a batching plant, with our crew. Ask for a quote.')]
    faqh = ''.join(f'<details><summary>{q}</summary><div class="in"><p>{a}</p></div></details>' for q, a in faq)
    return pagehead(p, [('Equipment', None)], 'Equipment', 'Machines we own, kept in our own yard by our own plant team. Hire them with a skilled operator, or see the fleet that runs our own projects.', 'rig-panorama.jpg',
                    f'<div class="btns"><a class="btn btn--primary" href="#availability">Check availability</a><a class="btn btn--light" href="#catalogue">Browse the catalogue</a></div>') + f'''
<section class="sec sec--tight" aria-label="Equipment sections"><div class="wrap"><div class="tiles tiles--2">{tile(p, 'Equipment rental', 'Piling rigs, D-wall grabs, cranes, boom placers and more, on hire with a skilled operator.', '#catalogue', 'site-wide-dahej.jpg')}{tile(p, 'Work job fleet', 'The cranes, excavators, mixers, generators and trucks that support our own projects.', p.u('equipment-rentals/work-job-fleet/'), 'operator-excavator.jpg')}</div></div></section>
<section class="sec sec--grey" id="download" aria-labelledby="dl-h"><div class="wrap catdl">
<a class="catdl__cover" href="{'../'*p.depth}docs/Suntech-Equipment-Catalogue-2026.pdf" target="_blank" rel="noopener"><img src="{p.img('catalogue-cover.jpg')}" alt="Cover of the Suntech Infra equipment catalogue 2026: Equipment for deep foundations" loading="lazy" decoding="async"></a>
<div><h2 id="dl-h">Equipment catalogue 2026</h2><p class="lede" style="margin-top:13px">Rotary piling rigs, cranes, concrete placing and earthmoving equipment in one document: models, capacities and the fleet capability envelope.</p>
<div class="btns" style="margin-top:21px"><a class="btn btn--primary" href="{'../'*p.depth}docs/Suntech-Equipment-Catalogue-2026.pdf" download>Download the catalogue (PDF, 2.3 MB)</a><a class="btn btn--line" href="{'../'*p.depth}docs/Suntech-Equipment-Catalogue-2026.pdf" target="_blank" rel="noopener">View online</a></div>
<p class="fine" style="margin-top:13px">14 pages, A4. December 2026 edition.</p></div>
</div></section>
<section id="catalogue" class="sec"><div class="wrap">
<div class="head"><div><h2>Equipment rental</h2><p class="lede">Search by name, filter by category and capacity, and compare up to three machines. Every hire comes with a skilled operator.</p></div></div>
<div class="tabs" role="tablist" aria-label="Equipment categories">{tabs}</div>
<div class="filters filters--eq" role="search" aria-label="Filter equipment"><div class="filters__row">
<div><label for="eq-q">Search equipment</label><input type="search" id="eq-q" placeholder="For example: SR 285, crane, boom"></div>
<div><label for="eq-cap">Minimum capacity</label><select id="eq-cap" disabled><option value="">Choose a category first</option></select></div>
<div><label for="eq-sort">Sort</label><select id="eq-sort"><option value="">Catalogue order</option><option value="cap-desc">Capacity, high to low</option><option value="cap-asc">Capacity, low to high</option><option value="name">Name</option></select></div></div>
<div class="filters__foot"><p class="count" aria-live="polite" data-eq-count></p><button type="button" class="clear" data-eq-clear>Clear filters</button></div></div>
<div class="eqgrid" id="eq-list" role="tabpanel" aria-label="Equipment" style="margin-top:24px" data-eqgrid>{eq_items(p)}</div>
<p class="empty" data-eq-empty hidden>No equipment matches. Try another category, or <a href="#availability">ask us directly</a>.</p>
<p class="fine" style="margin-top:16px">Models and capacities from our fleet list. Some photos show a machine type, not our exact unit. <span class="todo">Replace with photos of our own machines.</span></p>
</div></section>
<div class="tray" data-tray aria-live="polite"><div class="wrap"><b>Compare</b><div class="tray__list" data-tray-list></div><button type="button" class="btn btn--primary btn--sm" data-cmp-open>Compare now</button><button type="button" class="clear" data-cmp-clear>Clear</button></div></div>
<dialog data-cmp-dlg aria-labelledby="cmp-h"><div class="dlg__h"><h2 id="cmp-h" style="font-size:1.25rem">Compare equipment</h2><button type="button" class="iconbtn" data-cmp-close aria-label="Close comparison">✕</button></div><div class="dlg__b" data-cmp-body></div></dialog>

<section class="sec sec--grey"><div class="wrap">
<div class="head"><div><h2>Rental services</h2></div></div>
<div class="pillars"><div><h3>Machine with operator</h3><p>Every hire includes a trained operator, so the machine is productive from day one.</p></div>
<div><h3>Complete piling spread</h3><p>Rigs, service cranes, boom placers and a batching plant mobilised together with our crew.</p></div>
<div><h3>Maintenance support on site</h3><p>Our plant and machinery team maintains machines in our yard and supports them on site.</p></div></div>
<h2 style="margin:56px 0 20px">How hiring works</h2>
<ol class="flow"><li><b>Tell us what you need</b><span>Machine, quantity, site and start date.</span></li><li><b>We confirm availability</b><span>With a rate, operator details and mobilisation time.</span></li><li><b>We mobilise</b><span>Inspected and ready to work.</span></li><li><b>We support you on site</b><span>Maintenance through the hire.</span></li></ol>
<h2 style="margin:56px 0 12px">Equipment brochure</h2><p class="lede">A downloadable catalogue is being prepared. <a href="mailto:{ORG['email']}?subject=Equipment%20fleet%20list">Email us for the current fleet list</a>.</p>
</div></section>
<section id="availability" class="sec"><div class="wrap contact">
<div class="formcard"><h2 style="margin-bottom:8px">Request availability</h2><p class="lede" style="margin-bottom:24px">We reply with availability and a rate.</p>{form('hire', p, eq_options())}</div>
<aside class="side"><div><h2>Talk to our plant team</h2><p><a href="{tel(ORG['phone2'])}">{ORG['phone2']}</a><br><a href="{tel(ORG['phone1'])}">{ORG['phone1']}</a><br><a href="mailto:{ORG['email']}">{ORG['email']}</a></p></div>
<div><h2>Common questions</h2><div class="acc">{faqh}</div></div></aside></div></section>'''

def equipment_page(e):
    def body(p):
        imgs = e['img'] or [None]
        thumbs = ''.join(f'<button type="button" aria-label="Show photo {i+1}"{" aria-current=\"true\"" if i == 0 else ""} data-img="{p.img(im)}">{pic(p, im, "")}</button>' for i, im in enumerate(e['img'])) if len(e['img']) > 1 else ''
        models = e['models']
        var = ''.join(f'<button type="button" class="variant" aria-pressed="{"true" if i == 0 else "false"}" data-model="{esc(m)}" data-cap="{c if c else ""}" id="{slugify(m)}"><b>{esc(m)}</b><span>{(str(c)+" "+e["unit"]) if c else "Capacity to confirm"}</span></button>' for i, (m, c) in enumerate(models))
        m0 = models[0] if models else (e['name'], None)
        spec_rows = ''.join(f'<tr><th scope="row">{esc(m)}</th><td>{(str(c)+" "+e["unit"]) if c else "[to confirm]"}</td></tr>' for m, c in models)
        rel = ''.join(eq_card(p, o) for o in EQUIP if o['cat'] == e['cat'] and o is not e)[:4000] or ''.join(eq_card(p, o) for o in EQUIP[:3] if o is not e)
        acc = [('Specifications', f'<div class="scroll"><table class="cmpt"><thead><tr><th scope="col">Model</th><th scope="col">{esc(e["capname"] or "Capacity")}</th></tr></thead><tbody>{spec_rows}</tbody></table></div><p class="fine" style="margin-top:8px">Detailed manufacturer data (weights, dimensions, maximum depth and diameter) <span class="todo">[to be added from OEM sheets]</span>.</p>' if models else '<p>Make, model and capacity <span class="todo">[to be added from company records]</span>.</p>'),
               ('Capacity and operating range', f'<p>{esc(e["note"])}</p>'),
               ('Applications', '<ul>' + ''.join(f'<li>{esc(a)}</li>' for a in e['apps']) + '</ul>'),
               ('Attachments', ('<ul>' + ''.join(f'<li>{esc(a)}</li>' for a in e['attach']) + '</ul>') if e['attach'] else '<p>None listed.</p>'),
               ('Operating requirements', f'<p>{esc(e["ops"])}</p>'),
               ('Safety information', f'<p>{esc(e["safety"])}</p>')]
        acch = ''.join(f'<details{" open" if i == 0 else ""}><summary>{t}</summary><div class="in">{c}</div></details>' for i, (t, c) in enumerate(acc)).replace('[to confirm]', '<span class="todo">[to confirm]</span>')
        cap3 = f'<div><b data-cap-out>{m0[1] if m0[1] else "–"}</b><span>{esc(e["unit"] or "capacity")}</span></div>' if models else f'<div><b>–</b><span>Capacity [to confirm]</span></div>'
        return f'''<div class="wrap">{crumbs(p, [('Equipment','equipment-rentals/'),(e['name'],None)])}</div>
<section class="sec" style="padding-top:12px"><div class="wrap cfg" data-cfg>
<div class="cfg__media"><div class="stage" data-stage>{pic(p, imgs[0], e['name'], eager=True)}{'<div class="stage__nav"><button type="button" data-g-prev aria-label="Previous photo">'+PREV+'</button><span data-g-count>1 / '+str(len(e['img']))+'</span><button type="button" data-g-next aria-label="Next photo">'+NEXT+'</button></div>' if len(e['img']) > 1 else ''}</div>
{f'<div class="thumbs" data-thumbs>{thumbs}</div>' if thumbs else ''}
{'<p class="fine" style="margin-top:8px">More photos of our own units <span class="todo">[to be added]</span>.</p>'}</div>
<div class="cfg__panel"><p class="eq__cat">{esc(e['cat'])}</p><h1>{esc(e['name'])}</h1><p class="lede" style="margin-top:10px">{esc(e['summary'])}</p>
<div class="stats3"><div><b>Yes</b><span>operator included</span></div>{cap3}<div><b>{len(models) or '–'}</b><span>models</span></div></div>
{f'<h2 style="font-size:1.0625rem">Choose a model</h2><div class="variants" role="group" aria-label="Models">{var}</div>' if models else ''}
<div class="acc" style="margin-top:24px">{acch}</div>
<div class="btns" style="margin-top:24px"><a class="btn btn--primary" href="#availability">Check availability</a><a class="btn btn--line" href="{p.u('equipment-rentals/', 'catalogue')}">Compare in catalogue</a></div>
</div></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Related equipment</h2></div><a class="btn btn--line" href="{p.u('equipment-rentals/')}">Full catalogue {ARW}</a></div><div class="eqgrid">{rel}</div></div></section>
<section id="availability" class="sec"><div class="wrap contact"><div class="formcard"><h2 style="margin-bottom:8px">Request availability</h2><p class="lede" style="margin-bottom:24px">We reply with availability and a rate.</p>{form('hire', p, eq_options())}</div>
<aside class="side"><div><h2>Talk to our plant team</h2><p><a href="{tel(ORG['phone2'])}">{ORG['phone2']}</a><br><a href="mailto:{ORG['email']}">{ORG['email']}</a></p></div><div><h2>Used in</h2><p>{', '.join(f'<a href="{p.u("expertise/"+x["slug"]+"/")}">{x["name"]}</a>' for x in EXPERTISE if e['slug'] in x['equip'])}</p></div></aside></div></section>
<div class="sticky" data-sticky><div class="wrap"><div><b data-sticky-model>{esc(m0[0])}</b><span>{esc(e['name'])}{(" · " + str(m0[1]) + " " + e["unit"]) if m0[1] else ""}</span></div><a class="btn btn--primary" href="#availability" data-sticky-cta>Check availability</a></div></div>'''
    ld = [{'@context':'https://schema.org','@type':'Product','name':e['name'],'category':e['cat'],'description':e['summary'],
           'brand':{'@type':'Brand','name':(e['models'][0][0].split()[0] if e['models'] else 'Suntech Infra fleet')},
           'model':[m for m, c in e['models']] or None,'image':[D+'/img/'+i for i in e['img']] or None}]
    ld[0] = {k: v for k, v in ld[0].items() if v}
    page(f'equipment-rentals/{e["slug"]}/', f'{e["name"]} on hire with operator', f'{e["summary"]} Hire with a skilled operator from Suntech Infra.', body, 'equipment-rentals/', [('Equipment','equipment-rentals/'),(e['name'],None)], ld, og=e['img'][0] if e['img'] else 'fleet-wide.jpg')


# ======================= WORK JOB FLEET =======================
FLEET = [
 ('lifting','Lifting',[('Crawler cranes','45-tonne class crawler cranes for rig support, cage lifting and general site lifting, plus heavier crawler units.'),
   ('Mobile cranes','ACE 40-tonne, XCMG 50-tonne and Zoomlion 50-tonne cranes for quick moves between work fronts.'),
   ('Pick-and-carry cranes','Hydra F-14, F-15 and K-10 cranes for loading, unloading and moving reinforcement and casings.')]),
 ('earthmoving','Earthmoving',[('Excavators','Sany SY120 and SY140, XCMG 140 and smaller 70 to 110 class machines for spoil handling, trenching and pile-head work.'),
   ('Backhoe loaders','JCB backhoe loaders for muck clearing, levelling and access roads.'),
   ('Tipper and roller','A Hyva tipper for spoil removal and a baby roller for working platforms and access roads.')]),
 ('concreting','Concreting',[('Transit mixers','Standard and compact (Handi) transit mixers to keep tremie pours continuous.'),
   ('Concrete pumps','A concrete pump and a pump paver for pours away from the boom placers.')]),
 ('power','Power and water',[('Diesel generator sets','62.5 kVA and 125 kVA DG sets for rigs, lighting and site offices; diesel is delivered by bowser, not stored on site.'),
   ('Pumps','Dewatering and diesel pumps for excavations, bores and slurry pits.')]),
 ('transport','Transport',[('Low-bed trailers','Our own low-bed trailers to move rigs and cranes between projects.'),
   ('Site vehicles','Crew and utility vehicles and a site camper.')]),
]

def fleet(p):
    groups=''
    for gid, gname, items in FLEET:
        cards=''.join(f'<div class="card"><div class="card__b"><h3>{esc(t)}</h3><p>{esc(d)}</p></div></div>' for t, d in items)
        groups += f'<h2 id="{gid}" style="margin:{"0" if gid=="lifting" else "55px"} 0 21px">{esc(gname)}</h2><div class="cards">{cards}</div>'
    return pagehead(p, [('Equipment','equipment-rentals/'),('Work job fleet',None)], 'Work job fleet', 'The machines that support our own projects: lifting, earthmoving, concreting, power and transport. Run and maintained by our own plant and machinery team.', 'site-rigs-cranes.jpg',
                    f'<div class="btns"><a class="btn btn--primary" href="{p.u("equipment-rentals/","catalogue")}">Equipment rental</a><a class="btn btn--light" href="{p.u("request-a-quote/")}">Discuss a project</a></div>') + f'''
<section class="sec"><div class="wrap">{groups}
<div class="split split--top" style="margin-top:55px"><div><h2>Our core machines work our jobs too</h2><p class="lede" style="margin-top:13px">Our piling rigs, D-wall grab, boom placers, vibro hammers, shotcrete machines and man lift are deployed on our own projects and are also available for hire with an operator.</p>
<div class="btns" style="margin-top:21px"><a class="btn btn--line" href="{p.u("equipment-rentals/","catalogue")}">See equipment for rent</a><a class="btn btn--line" href="{"../"*p.depth}docs/Suntech-Equipment-Catalogue-2026.pdf" download>Download the catalogue (PDF)</a></div></div>
<div><h2>How we run the fleet</h2><ul class="ticks"><li><b>Own plant team</b><span>Machines are inspected and maintained by our plant and machinery team, with daily pre-start checks on site.</span></li><li><b>Certified lifting</b><span>Cranes and lifting tackle are third-party certified before use.</span></li><li><b>Hired-in support</b><span>Where a project needs more, we hire in from approved vendors under the same checks.</span></li></ul></div></div>
<p class="fine" style="margin-top:34px">Machine types from our plant register, December 2026. Hired-in machines are not listed.</p>
</div></section>
{band(p, 'Planning a project?', 'Tell us the scope and programme; we plan the fleet around it.')}'''
