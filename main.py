from pages2 import *
import shutil
if OUT != SETTINGS['output_dir']: raise cfg.ConfigError('build.OUT and config/settings.json output_dir disagree')
cfg.write_tokens_css(OUT)
for d in os.listdir(OUT):
    if d not in SETTINGS['preserved_dirs']: shutil.rmtree(os.path.join(OUT, d)) if os.path.isdir(os.path.join(OUT, d)) else os.remove(os.path.join(OUT, d))

page('', SEO['home_title'],
     fill(SEO['home_description']),
     home, '', None, [ORG_LD, {'@context':'https://schema.org','@type':'WebSite','url':D+'/','name':'Suntech Infra','potentialAction':{'@type':'SearchAction','target':D+'/search/?q={query}','query-input':'required name=query'}}])

page('expertise/', 'Engineering expertise: piling, ground improvement, civil and industrial works', 'Foundation engineering, ground improvement, civil works and industrial engineering from Suntech Infra, with our own fleet.', expertise_index, 'expertise/', [('Expertise', None)])
for e in EXPERTISE: expertise_page(e)

page('projects/', 'Projects: piling and civil works across India', f'{len(REG)} piling, ground improvement and civil projects across 14 states, filterable by sector, location, technique and status, with case studies.', projects_index, 'projects/', [('Projects', None)])
for c in CASES: case_page(c)

page('equipment-rentals/', 'Equipment: rental with operators and our work job fleet', 'Hire piling rigs, D-wall grabs, crawler cranes, boom placers and more with skilled operators, and see the fleet behind our own projects, maintained in our own yard.', equipment_index, 'equipment-rentals/', [('Equipment', None)],
     [{'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':'Do you hire equipment with operators?','acceptedAnswer':{'@type':'Answer','text':'Yes. Every machine is hired with a trained operator, and our plant team supports maintenance through the hire.'}}]}], og='rig-panorama.jpg')
for e in EQUIP: equipment_page(e)
page('equipment-rentals/work-job-fleet/', 'Work job fleet: the machines behind our projects', 'Cranes, excavators, transit mixers, generator sets, pumps and trailers that Suntech Infra runs on its own piling and civil projects, maintained by our plant team.', fleet, 'equipment-rentals/', [('Equipment','equipment-rentals/'),('Work job fleet',None)], og='site-rigs-cranes.jpg')

techniques_index()
for t in TECHNIQUES: technique_page(t)
page('how-we-work/', 'How we work: project lifecycle', 'From consultation and soil data to execution, testing and handover: how Suntech Infra runs a foundation project.', hww_index, 'how-we-work/', [('How We Work', None)])
page('how-we-work/safety/', 'Safety and training on our sites', 'HSE policy, safety plans for every task, training, inductions, toolbox talks, PPE, inspections and emergency response at Suntech Infra sites.', safety, 'how-we-work/', [('How We Work','how-we-work/'),('Safety and training',None)], og='hse-park-dahej.jpg')
for _s in EXTRA:
    page('how-we-work/safety/'+_s['slug']+'/', _s['name']+' | Safety and training', (_s['lede'] if len(_s['lede'])<=158 else _s['lede'][:155].rsplit(' ',1)[0]+'…'), (lambda p, _s=_s: training_element(p, _s)), 'how-we-work/', [('How We Work','how-we-work/'),('Safety and training','how-we-work/safety/'),(_s['name'],None)], og='motivational-programme.jpg')
for _s in SAFETY:
    page('how-we-work/safety/'+_s['slug']+'/', _s['name']+' | Safety and training', (_s['lede'] if len(_s['lede'])<=158 else _s['lede'][:155].rsplit(' ',1)[0]+'…'), (lambda p, _s=_s: safety_element(p, _s)), 'how-we-work/', [('How We Work','how-we-work/'),('Safety and training','how-we-work/safety/'),(_s['name'],None)], og='hse-park-dahej.jpg')
page('how-we-work/quality/', 'Quality management, testing and site labs', 'Quality assurance, site laboratories, pile integrity tests and load tests at Suntech Infra.', quality, 'how-we-work/', [('How We Work','how-we-work/'),('Quality',None)], og='lab-interior.jpg')
page('how-we-work/sustainability/', 'Sustainability', 'How Suntech Infra manages equipment, resources and environmental compliance on its sites.', sustainability, 'how-we-work/', [('How We Work','how-we-work/'),('Sustainability',None)])

page('company/history/', 'History and milestones', 'From an equipment rental yard in Delhi in 2009 to a company listed on NSE in 2025.', history, 'company/', [('History and milestones',None)])
page('company/leadership/', 'Leadership and management', 'The management team and board of Suntech Infra Solutions Limited.', leadership, 'company/', [('Leadership',None)])
page('company/our-people/', 'Our people', metric_text('professionals') + ' professionals at ' + ORG['short'] + ': culture, training and growth.', our_people, 'company/', [('Our people',None)])
page('company/clients/', 'Clients and partners', 'EPC contractors and project owners Suntech Infra has worked with, and what they say.', clients, 'company/', [('Clients and partners',None)])
page('company/news/', 'News and stories', 'Order wins, results and updates from Suntech Infra.', news_index, 'company/', [('News',None)])
page('company/press-releases/', 'Press releases', 'Results announcements and business updates from Suntech Infra.', lambda p: news_index(p, 'Press release'), 'company/', [('Press releases',None)])
for n in NEWS: article(n)
page('company/vendor-registration/', 'Register as a vendor', 'Register to supply materials, equipment or services to Suntech Infra piling, foundation and civil sites.', vendor_registration, 'company/', [('Register as a vendor',None)])
page('company/careers/', 'Careers', 'Work at Suntech Infra on major piling and civil projects across India.', careers, 'company/', [('Careers',None)])
page('company/contact/', 'Contact us', f"Contact {ORG['legal']}, Netaji Subhash Place, {ORG['city']}. Phone {ORG['phone1']}.", contact, 'company/', [('Contact us',None)],
     [{'@context':'https://schema.org','@type':'GeneralContractor','name':ORG['legal'],'url':D+'/','telephone':ld_phone(ORG['phone1']),'email':ORG['email'],'image':D+'/'+SEO['default_og_image'],
       'address':{'@type':'PostalAddress','streetAddress':ORG['street'],'addressLocality':'New Delhi','postalCode':ORG['pin'],'addressRegion':'Delhi','addressCountry':'IN'}}])
page('company/governance/', 'Corporate governance', 'Board, committees and compliance at Suntech Infra Solutions Limited.', governance, 'company/', [('Corporate governance',None)])
page('company/policies/', 'Policies and compliance', 'Board-approved policies of Suntech Infra Solutions Limited.', policies, 'company/', [('Policies and compliance',None)])

page('investors/', 'Investor relations', 'Annual reports, financial results, NSE disclosures and shareholder information for ' + ORG['legal'] + ' (' + listing() + ').', investors_index, 'investors/', [('Annual Reports', None)], og='lab-interior.jpg')
page('investors/annual-reports/', 'Annual reports', 'Annual reports of Suntech Infra Solutions Limited, filed with NSE.', ir_list('Annual reports','Annual reports','Annual reports filed with NSE, latest first.'), 'investors/', [('Annual Reports','investors/'),('Annual reports',None)])
page('investors/financial-results/', 'Financial results', 'Half-yearly and annual financial results of Suntech Infra Solutions Limited, filed with NSE.', ir_list('Financial results','Financial results','Half-yearly and annual results filed with NSE.'), 'investors/', [('Annual Reports','investors/'),('Financial results',None)])
page('investors/presentations/', 'Investor presentations and earnings calls', 'Investor presentations, earnings call transcripts and audio of Suntech Infra.', ir_list('Presentations and calls','Presentations and calls','Investor decks, transcripts and audio links.'), 'investors/', [('Annual Reports','investors/'),('Presentations and calls',None)])
page('investors/announcements/', 'Announcements and disclosures', 'Regulation 30 disclosures and announcements by Suntech Infra to NSE.', ir_list('Announcements','Announcements and disclosures','Disclosures under SEBI LODR filed with NSE.'), 'investors/', [('Annual Reports','investors/'),('Announcements',None)])
page('investors/governance/', 'AGM and governance filings', 'AGM notices, voting results and board meeting outcomes of Suntech Infra.', ir_list('Governance','AGM and governance filings','AGM notices, voting results and board outcomes.'), 'investors/', [('Annual Reports','investors/'),('AGM and governance',None)])
page('investors/shareholding/', 'Shareholding', 'Share information and shareholding pattern of Suntech Infra Solutions Limited.', shareholding, 'investors/', [('Annual Reports','investors/'),('Shareholding',None)])
page('investors/contacts/', 'Investor contacts', 'Company Secretary and registrar contacts for Suntech Infra shareholders.', ir_contacts, 'investors/', [('Annual Reports','investors/'),('Investor contacts',None)])

page('request-a-quote/', 'Request a quote', 'Request a quote for piling, ground improvement, civil works or equipment rental from Suntech Infra.', quote_page, 'none', [('Request a Quote', None)])
page('search/', 'Search', 'Search the Suntech Infra website.', search_page, 'none', [('Search', None)])
page('sitemap/', 'Sitemap', 'All pages on the Suntech Infra website.', html_sitemap, 'none', [('Sitemap', None)])

# 404
p404 = P('')
nf = open(os.path.join(OUT, 'index.html')).read()
body404 = f'<div class="wrap" style="padding:80px 0"><h1>Page not found</h1><p class="lede" style="margin-top:14px">The page may have moved. Try the search, or start from one of these.</p><div class="btns" style="margin-top:24px"><a class="btn btn--primary" href="index.html">About Us</a><a class="btn btn--line" href="search/index.html">Search</a><a class="btn btn--line" href="projects/index.html">Projects</a></div></div>'
nf = re.sub(r'<main id="main">.*</main>', '<main id="main">' + body404.replace('\\', '\\\\') + '</main>', nf, flags=re.S)
nf = re.sub(r'<title>.*?</title>', '<title>Page not found | Suntech Infra</title><meta name="robots" content="noindex">', nf, flags=re.S)
open(os.path.join(OUT, '404.html'), 'w').write(nf)

# /company/ was merged into the home page: keep the old URL working with a redirect
os.makedirs(os.path.join(OUT, 'company'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'how-we-work', 'safety-training'), exist_ok=True)
open(os.path.join(OUT, 'how-we-work', 'safety-training', 'index.html'), 'w').write(f'<!DOCTYPE html><html lang="en-IN"><head><meta charset="utf-8"><title>Safety and training | Suntech Infra</title><link rel="canonical" href="{D}/how-we-work/safety/"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=../safety/index.html#training"></head><body><p>Safety training is now part of <a href="../safety/index.html#training">Safety and training</a>.</p></body></html>')
open(os.path.join(OUT, 'company', 'index.html'), 'w').write(f'<!DOCTYPE html><html lang="en-IN"><head><meta charset="utf-8"><title>About us | Suntech Infra</title><link rel="canonical" href="{D}/"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=../index.html"></head><body><p>About us is now on the <a href="../index.html">home page</a>.</p></body></html>')

# sitemap.xml, robots.txt
from datetime import date as _d
sm = ''.join(f'<url><loc>{D}/{p}</loc><lastmod>2026-12-07</lastmod></url>' for p, t, d in PAGES if p not in ('search/',))
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /search/\n\nSitemap: {D}/sitemap.xml\n')

# search index (paths relative to root)
idx = [{'t': t.replace(' | Suntech Infra', ''), 'u': p + 'index.html', 'd': d} for p, t, d in PAGES if p not in ('search/', 'sitemap/')]
idx += [{'t': f'{m} ({e["name"]})', 'u': f'equipment-rentals/{e["slug"]}/index.html#' + re.sub(r'[^a-z0-9]+','-',m.lower()).strip('-'), 'd': f'{e["capname"]}: {c} {e["unit"]}' if c else e['summary']} for e in EQUIP for m, c in e['models']]
idx += [{'t': r['name'], 'u': 'projects/index.html', 'd': f'{r["place"]}. {r["sector"]}. {r["status"]}.'} for r in REG if not r['case']]
idx += [{'t': d[2], 'u': d[4], 'd': f'{d[0]}, {d[1]}. PDF on NSE.'} for d in DOCS]
open(os.path.join(OUT, 'assets', 'search-index.js'), 'w').write('window.SEARCH=' + json.dumps(idx, ensure_ascii=False) + ';')
print(len(PAGES), 'pages')
