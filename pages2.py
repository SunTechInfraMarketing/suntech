from pages import *
TODO = lambda s: f'<span class="todo">[{s}]</span>'
from safety import SAFETY, SBY, ORDER, sms_grid, safety_element, EXTRA, training_grid, training_element

def photos(p, items):
    return '<div class="photos">' + ''.join(f'<figure>{pic(p, i, c)}<figcaption>{esc(c)}</figcaption></figure>' for i, c in items) + '</div>'

# ======================= HOW WE WORK =======================
def hww_index(p):
    steps = [('Initial consultation','We review your drawings, loads, programme and site constraints.'),('Site investigation and soil data','We study the soil report and recommend further tests such as CPT where needed.'),
             ('Engineering and method selection','Our design desk selects the method and optimises pile layouts and lengths.'),('Planning and mobilisation','Rig-wise schedules, safety plans for every task and equipment from our own yard.'),
             ('Execution','Micro-planning, productivity tracking and parallel pile-cap work on multiple fronts.'),('Quality testing and monitoring','Integrity tests, load tests and checklists recorded as we go.'),
             ('Handover','Test records, as-built data and quality documents handed to the client.')]
    flow = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in steps)
    return pagehead(p, [('How We Work', None)], 'How we work', 'We are an engineering and execution partner, not only an equipment supplier. This is how a project runs with us.', 'site-office-meeting.jpg') + f'''
<section class="sec"><div class="wrap"><div class="head"><div><h2>Our project lifecycle</h2><p class="lede">Seven stages, one accountable team.</p></div></div><ol class="flow flow--7">{flow}</ol></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>What runs through every stage</h2></div></div>
<div class="pillars"><div><h3>Systems and processes</h3><p>Structured monitoring with 30+ checklist points, ERP and MIS dashboards (company profile).</p></div>
<div><h3>Design desk</h3><p>An in-house engineering team for design optimisation and value engineering.</p></div>
<div><h3>Owned fleet</h3><p>Company-owned machines and a dedicated plant and machinery team.</p></div></div></div></section>
<section class="sec"><div class="wrap"><div class="tiles tiles--3">{tile(p,'Safety and training','HSE systems, inductions, toolbox talks and campaigns.',p.u('how-we-work/safety/'),'hse-park-dahej.jpg')}{tile(p,'Quality','Labs, testing and records.',p.u('how-we-work/quality/'),'lab-interior.jpg')}{tile(p,'Sustainability','Environment and resources.',p.u('how-we-work/sustainability/'),'hse-park.jpg')}</div><div class="head" style="margin-top:56px"><div><h2>Techniques</h2><p class="lede">How each method works, where it fits, and where we have used it.</p></div><a class="btn btn--line" href="{p.u('how-we-work/techniques/')}">All techniques {ARW}</a></div><div class="tiles tiles--4">{tile(p,'Bored cast-in-situ piles','Our standard method for heavy structures.',p.u('how-we-work/techniques/bored-cast-in-situ-piles/'),'rig-panorama.jpg')}{tile(p,'Diaphragm walls','Retain soil and water beside excavations.',p.u('how-we-work/techniques/diaphragm-walls/'),'dwall-rig-tkil.jpg')}{tile(p,'Pile load testing','Prove the design before production piling.',p.u('how-we-work/techniques/pile-load-testing/'),'load-test-kentledge.jpg')}{tile(p,'Stone and sand columns','Stiffen soft and loose ground.',p.u('how-we-work/techniques/stone-and-sand-columns/'),'eq-stone-column.jpg')}</div></div></section>
{band(p, 'Work with an engineering partner', 'Tell us about your site. We reply with a method, equipment and programme.')}'''

def safety(p):
    grid = sms_grid(p)
    return pagehead(p, [('How We Work','how-we-work/'),('Safety and training',None)], 'Safety and training on every site', 'We prepare a safety plan for every task before work starts, train crews to follow it, and check it daily on site.', 'safety-school-team.jpg',
                    '<div class="btns"><a class="btn btn--primary" href="#training">Training and practices</a></div>') + f'''
<section class="sec"><div class="wrap split"><div><h2>Our commitment</h2><div class="prose" style="margin-top:14px"><p class="lede">Safety is a fundamental part of how we operate, for employees, clients, visitors and the public.</p>
<p>Our safety team works with site crews to identify hazards and agree preventive measures before work starts, and monitors them through execution.</p></div></div>
<div class="split__img">{pic(p,'safety-display.jpg','Safety display boards in Hindi and English at a Suntech site')}</div></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Safety management system</h2><p class="lede">Fifteen elements, applied on every project. Open any element for what it involves and the standards behind it.</p></div></div><div class="pillars">{grid}</div></div></section>
<section class="sec" id="training"><div class="wrap"><div class="head"><div><h2>Training and practices</h2><p class="lede">Training, toolbox talks and campaigns that keep safety visible every day.</p></div></div><div class="pillars">{training_grid(p)}</div></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Training on our sites</h2></div></div>
{photos(p,[('fire-training.jpg','Fire safety training on site'),('toolbox-talk-2.jpg','Toolbox talk before the shift'),('toolbox-talk.jpg','Monthly HSE motivation programme with the full site team, Dahej'),('training-assembly.jpg','Training and development session'),('training-assembly-2.jpg','Crew briefing in PPE'),('motivational-programme.jpg','Motivational programme'),('safety-week-indiabulls.jpg','Safety week, Indiabulls'),('award-presentation.jpg','Appreciation for the ground team'),('piling-inauguration.jpg','Piling project inauguration')])}
<p class="fine" style="margin-top:16px">In-house training runs one hour every week, with 15 to 20 minutes of on-the-job training every day.</p></div></section>
<section class="sec"><div class="wrap"><div class="head"><div><h2>Safety infrastructure on site</h2></div></div>
{photos(p,[('hse-park-dahej.jpg','HSE park at the DCTL package, Dahej'),('hse-park.jpg','HSE park with display boards'),('site-office-ambulance.jpg','Site office, Safety Park and ambulance at the DCTL package, Dahej'),('medical-check.jpg','Medical check-ups at a project')])}</div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Recognition from clients</h2></div></div>
{photos(p,[('hse-excellence-award.jpg','HSE Excellence Award, L&T Hydrocarbon, HRRL Barmer'),('best-safety-award.jpg','Best Safety Conscious Person, IOCL Barauni AVU project'),('hse-award-event.jpg','Award event at L&T Barmer'),('adani-management-visit.jpg','Adani senior management visit and appreciation')])}
<p class="fine" style="margin-top:16px">We publish lost-time injury and other safety statistics only once verified.</p></div></section>
{band(p, 'Ask for our HSE documents', 'We share our HSE manual and site safety plan with tender submissions.')}'''

def quality(p):
    return pagehead(p, [('How We Work','how-we-work/'),('Quality',None)], 'Quality management', 'Tested where we build, recorded for handover.', 'lab-interior.jpg') + f'''
<section class="sec"><div class="wrap"><div class="pillars">
<div><h3>Quality assurance</h3><p>Quality policy, structured monitoring with 30+ checklist points and standardised practices across projects.</p></div>
<div><h3>Quality control on site</h3><p>Checks on reinforcement, concrete and pile installation, recorded through ERP and MIS dashboards.</p></div>
<div><h3>Site quality laboratories</h3><p>Field labs for cube and material testing at major sites.</p></div>
<div><h3>Pile integrity testing</h3><p>PIT on every pile where specified: 2,777 at Mundra, 1,107 at Noida Sector 151.</p></div>
<div><h3>Load testing</h3><p>Initial and routine vertical, lateral, pull-out, dynamic and plate load tests.</p></div>
<div><h3>ISO certification</h3><p>ISO-certified management systems. {TODO('List standards, certificate numbers and certifying body')}</p></div></div></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Labs and field testing</h2></div></div>
{photos(p,[('site-lab-building.jpg','Site quality laboratory building'),('lab-interior.jpg','Testing equipment in the site lab'),('quality-lab.jpg','Compression testing machine'),('field-testing.jpg','Field testing'),('field-inspection.jpg','Inspection of a pedestal'),('site-review.jpg','Engineers checking reinforcement against the drawings'),('site-office-meeting.jpg','Daily planning meeting in the site office')])}</div></section>
{band(p, 'Need test records for a tender?', 'We share sample QA/QC documentation on request.')}'''

def sustainability(p):
    rows = [('Environmental Policy','Approved by our Managing Director on 2 March 2026 and applied to all our projects and operations: comply with environmental law, client specifications and relevant ISO 14001 standards, prevent pollution and improve continually. ' + TODO('ISO 14001 certificate, if held')),
            ('Controlling site impacts','Dust suppressed with water spraying; equipment maintained to limit noise; fuel and lubricants kept in designated areas with secondary containment and spill kits at the work front.'),
            ('Responsible equipment utilisation','We own and maintain our fleet in our own yard, which keeps machines in good condition and utilisation planned across sites.'),
            ('Fuel and energy efficiency', TODO('Add fuel monitoring practice; publish figures only with evidence')),
            ('Waste and slurry','Waste is segregated and disposed of under our waste management procedure. Drilling slurry is collected and disposed of only at approved locations, and kept out of drains, watercourses and surrounding land.'),
            ('Conserving resources','Our policy commits us to reduce, reuse and recycle materials, and to use water, energy, fuel and materials efficiently. ' + TODO('Describe bentonite slurry recycling')),
            ('Emissions reduction', TODO('Add initiatives, e.g. newer engine standards in the fleet')),
            ('Statutory compliance','100% statutory compliance in labour, safety and environmental norms (company profile).'),
            ('Sustainable construction practices','Ground improvement can replace piling where loads allow, reducing concrete and steel. ' + TODO('Add a project example'))]
    return pagehead(p, [('How We Work','how-we-work/'),('Sustainability',None)], 'Sustainability', 'How we manage our impact on the environment and the communities around our sites.', 'hse-park.jpg') + f'''
<section class="sec"><div class="wrap"><div class="pillars">{''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in rows)}</div>
<p class="fine" style="margin-top:20px">Sources: our Environmental Policy (2 March 2026) and SOP SISL/HSEM/46 Piling operation. We do not publish environmental achievements without evidence; figures will be added once verified.</p></div></section>
{band(p, 'Questions about our ESG practices?', 'Contact our team for documentation.', f'<a class="btn btn--line" href="{p.u("company/contact/")}">Contact our team</a>')}'''

# ======================= COMPANY =======================
def company_index(p):
    vals = ''.join(f'<li>{v}</li>' for v in ['Safety','Quality','Timeliness','Integrity','Engineering judgement'])
    return pagehead(p, [('Company', None)], 'Who we are', 'A foundation engineering, civil works and heavy equipment company that has built beneath India\'s landmarks since ' + ORG['founded'] + '.', 'team-cranes-wide.jpg') + f'''
<section class="sec"><div class="wrap split"><div><h2>Building foundations to structure</h2><div class="prose" style="margin-top:14px">
<p class="lede">For EPC firms, developers, corporates and government bodies facing complex ground and tight schedules, we combine engineering judgement, an owned fleet and a safety record, so the foundation is never the reason a project slips.</p>
<p>Our business lines are foundation engineering, civil works and rental services.</p></div></div>
<dl class="spec" style="grid-template-columns:1fr"><div><dt>Legal name</dt><dd>{ORG['legal']}</dd></div><div><dt>Founded</dt><dd>{ORG['founded']}, {COMPANY['founded_place']}</dd></div><div><dt>Listing</dt><dd>{COMPANY['listing']['board']}, {COMPANY['listing']['listed_on']} (symbol {COMPANY['listing']['symbol']})</dd></div><div><dt>People</dt><dd>{metric_text('professionals')} professionals</dd></div><div><dt>Fleet</dt><dd>Own fleet of {metric_text('equipment_units')} units: piling rigs, cranes and concreting equipment</dd></div></dl></div></section>
<section class="sec sec--grey"><div class="wrap"><dl class="spec" style="grid-template-columns:1fr">
<div class="big"><dt>Vision</dt><dd style="font-size:1.375rem;color:var(--navy)">India's most dependable and honest infrastructure company, defined by safety, quality and timelines.</dd></div>
<div class="big"><dt>Mission</dt><dd style="font-size:1.375rem;color:var(--navy)">We strive for the second job, built on trust and delivered with integrity.</dd></div>
<div class="big"><dt>Promise</dt><dd style="font-size:1.375rem;color:var(--navy)">We provide advice when your business needs it, not just when you ask for it.</dd></div></dl>
<h2 style="margin-top:40px;font-size:1.25rem">Our values</h2><ul class="clientlist" style="margin-top:12px">{vals}</ul></div></section>
<section class="sec"><div class="wrap"><div class="irnav">
<a href="{p.u('company/history/')}">History and milestones<span>From an equipment yard to a listed company</span></a><a href="{p.u('company/leadership/')}">Leadership and management<span>The team running Suntech</span></a>
<a href="{p.u('company/our-people/')}">Our people<span>{metric_text('professionals')} professionals</span></a><a href="{p.u('company/clients/')}">Clients and partners<span>Who we work with</span></a>
<a href="{p.u('company/news/')}">News and stories<span>Orders, results, site stories</span></a><a href="{p.u('company/careers/')}">Careers<span>Work with us</span></a>
<a href="{p.u('company/governance/')}">Corporate governance<span>Board and committees</span></a><a href="{p.u('company/policies/')}">Policies and compliance<span>Codes and policies</span></a><a href="{p.u('company/contact/')}">Contact us<span>Head office, New Delhi</span></a></div></div></section>'''

def history(p):
    ms = [('2009','Founded in Delhi as a construction equipment rental company.'),('2019–20','463 piles for the Versace Tower, Karol Bagh, New Delhi.'),
          ('2021','6,212 piles in under a year for L&T at the HRRL refinery, Pachpadra, Barmer; HSE Excellence Award.'),('2021–23','Five piling packages at the IOCL Barauni refinery expansion.'),
          ('May 2025','Completed our largest single order: 8,941 piles at Mundra in 8 months.'),('Jul 2025','Listed on NSE Emerge on 2 July 2025.'),
          ('Nov 2025','First contract from Tata Projects.'),('May 2026','Completed 450 piles up to 40 m deep at Sector 104, Gurugram.'),('Jul 2026','Annual Report 2025–26 published.')]
    tl = ''.join(f'<li><b>{y}</b><span>{esc(t)}</span></li>' for y, t in ms)
    return pagehead(p, [('History and milestones',None)], 'History and milestones', 'We started in 2009 renting cranes. This is how we grew.', 'rig-panorama.jpg') + f'''
<section class="sec"><div class="wrap split" style="align-items:start"><div><h2>From an equipment yard to a listed company</h2><div class="prose" style="margin-top:14px"><p class="lede">Owning the machines taught us what delays a foundation: rigs that are not ready, ground that was not studied, and interfaces nobody owned.</p><p>So we built the rest around the fleet: a design desk, a plant team, site execution and quality labs.</p></div></div>
<ol class="timeline">{tl}</ol></div></section>'''

def leadership(p):
    pl = ''.join(f'<li{" class=\"people__lead\"" if n=="Gaurav Gupta" else ""}><i aria-hidden="true">{"".join(w[0] for w in n.split()[:2])}</i><div><b>{n}</b><span>{r}{(" · "+x) if x else ""}</span></div></li>' for n, r, x in LEADERS)
    return pagehead(p, [('Leadership',None)], 'Leadership and management', 'Engineers and managers who have run sites themselves.', None) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap"><h2 style="margin-bottom:16px">Management team</h2><ul class="people">{pl}</ul>
<p class="fine" style="margin-top:14px">Portrait photographs {TODO('to be added')}.</p>
<h2 style="margin:48px 0 12px">Board of directors</h2><p class="prose">Mr. Gaurav Gupta, Chairman and Managing Director (DIN 00548898). {TODO('Add independent and non-executive directors with DINs from the Annual Report 2025–26')}</p>
<p style="margin-top:16px"><a class="tlink" href="{p.u('company/governance/')}">Corporate governance {ARW}</a></p></div></section>'''

def our_people(p):
    return pagehead(p, [('Our people',None)], 'Our people', metric_text('professionals') + ' professionals: engineers, operators, mechanics and site teams.', 'team-four.jpg') + f'''
<section class="sec"><div class="wrap split"><div><h2>Strong culture, strong people, strong projects</h2><div class="prose" style="margin-top:14px">
<p class="lede">We aim for a safe, respectful and growth-oriented workplace with clear roles, structured processes and continuous learning.</p>
<p>Our culture rests on safety first, quality execution, teamwork, discipline and ownership. We recognise performance and develop leaders from within.</p></div>
<p style="margin-top:20px"><a class="btn btn--primary" href="{p.u('company/careers/')}">See careers</a></p></div>
<div class="split__img">{pic(p,'operator-excavator.jpg','Excavator operator at a Suntech site')}</div></div></section>
<section class="sec sec--grey"><div class="wrap">{photos(p,[('crew-break.jpg','Crew break between shifts at Dahej'),('site-office-meeting.jpg','Planning meeting in the site office'),('team-cranes-wide.jpg','Engineers, supervisors and crew at the Dahej site'),('team.jpg','Management team'),('award-presentation.jpg','Recognising the ground team'),('training-assembly.jpg','Training on site')])}</div></section>'''

def clients(p):
    q = ''.join(f'<figure class="quote"><blockquote>“{esc(t["quote"])}”</blockquote><figcaption>{esc(t["who"])}. {esc(t["project"])}.</figcaption></figure>' for t in TESTIMONIALS)
    names = ['Larsen &amp; Toubro','Maire Tecnimont','Air Products','McDermott','Technip Energies','Tata Projects','Shapoorji Pallonji','Megha Engineering','ISGEC','Adani','IndianOil','NTPC','HRRL','Delhi Metro Rail Corporation','Delhi International Airport','Afcons','Ahluwalia Contracts','ITD Cementation','SAM India Builtwell','Arabtec','DLF','Jaypee Group','Paras Buildtech','World Trade Center Noida','Samsung','UltraTech','NBCC','HCC','Unity Group','HURL','NCRTC','Leighton','Mace','J. Kumar','NCC','NKG Infrastructure','Central Park','Triveni Engineering','Viridian RED','Bhilai Engineering Corporation','Power Mech','JMC Projects','Raheja Developers','Supertech','UP Rajkiya Nirman Nigam','Indiabulls','Experion Developers','GMR Infrastructure','Toyo Engineering']
    return pagehead(p, [('Clients and partners',None)], 'Clients and partners', 'Most of our work comes back from the same EPC contractors and owners.', None) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap">{logo_marquee(p, names)}
<h2 style="margin:48px 0 20px">From completion certificates</h2><div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">{q}</div></div></section>'''

def news_index(p, only=None):
    items = [n for n in NEWS if not only or n['type'] == only]
    types = sorted({n['type'] for n in NEWS})
    tabs = '' if only else '<div class="tabs" role="tablist" aria-label="News types"><button type="button" class="tab" role="tab" aria-controls="news-list" aria-selected="true" data-ntab="">All</button>' + ''.join(f'<button type="button" class="tab" role="tab" aria-controls="news-list" aria-selected="false" data-ntab="{t}">{t}</button>' for t in types) + '</div>'
    li = ''.join(f'<article data-type="{n["type"]}"><time datetime="{n["date"]}">{fdate(n["date"])} · {n["type"]}</time><h3><a href="{p.u("company/news/"+n["slug"]+"/")}">{esc(n["title"])}</a></h3><p class="fine">{esc(n["body"][:150])}</p></article>' for n in items)
    t = 'Press releases' if only else 'News and stories'
    return pagehead(p, [(t,None)], t, 'Orders, results and stories from our sites.' if not only else 'Results and business updates.', None) + f'<section class="sec" style="padding-top:32px"><div class="wrap">{tabs}<div class="news" id="news-list" role="tabpanel" aria-label="News" data-news>{li}</div><p class="fine" style="margin-top:16px">Site stories {TODO("to be added from the photo library and project teams")}.</p></div></section>'

def article(n):
    def body(p):
        rel = ''.join(f'<article><time datetime="{o["date"]}">{fdate(o["date"])}</time><h3><a href="{p.u("company/news/"+o["slug"]+"/")}">{esc(o["title"])}</a></h3></article>' for o in NEWS if o is not n)[:3000]
        return f'''<div class="wrap">{crumbs(p,[('News','company/news/'),(n['title'],None)])}</div>
<article class="sec" style="padding-top:16px"><div class="wrap" style="max-width:820px"><p class="meta"><time datetime="{n['date']}">{fdate(n['date'])}</time> · {n['type']}</p>
<h1 style="font-size:clamp(1.8rem,4vw,2.75rem);margin-top:10px">{esc(n['title'])}</h1>
<div class="prose" style="margin-top:20px"><p class="lede">{esc(n['body'])}</p><p>Source: <a href="{n['src']}">{esc(n['srcname'])}</a>.</p></div>
<div class="btns" style="margin-top:28px"><a class="btn btn--line" href="{p.u('company/news/')}">All news</a><a class="btn btn--line" href="{p.u('investors/')}">Investor information</a></div></div></article>
<section class="sec sec--grey"><div class="wrap"><h2 style="margin-bottom:16px">More news</h2><div class="news">{rel}</div></div></section>'''
    ld = [{'@context':'https://schema.org','@type':'NewsArticle','headline':n['title'],'datePublished':n['date'],'author':{'@id':D+'/#org'},'publisher':{'@id':D+'/#org'},'isBasedOn':n['src']}]
    page(f'company/news/{n["slug"]}/', n['title'], n['body'][:155], body, 'company/', [('News','company/news/'),(n['title'],None)], ld)

def careers(p):
    return pagehead(p, [('Careers',None)], 'Careers', 'Join a team that builds the foundations under India\'s refineries, power plants and high-rises.', 'engineer-portrait.jpg') + f'''
<section class="sec"><div class="wrap split" style="align-items:start"><div><h2>Why work with us</h2><ul class="ticks">
<li><b>Real responsibility early</b><span>Run rigs, fronts and sites on major industrial projects.</span></li><li><b>Safety first</b><span>Training and PPE on every site.</span></li><li><b>Growth</b><span>Structured processes, continuous learning and leadership development.</span></li></ul></div>
<div><h2>Current openings</h2><p class="empty" style="margin-top:14px">No openings are listed yet. {TODO('Connect the HR job feed')}<br>Send your CV to <a href="mailto:{ORG['email']}?subject=Careers">{ORG['email']}</a> {TODO('replace with careers@ once confirmed')}.</p>
<p class="fine" style="margin-top:12px">Suntech Infra never asks for money in its recruitment process.</p></div></div></section>'''

def vendor_registration(p):
    steps = [('Register','Tell us who you are and what you supply.'),('Review','Our procurement team checks fit with current and upcoming projects.'),
             ('Documents','If there is a fit, we ask for statutory and quality documents through a secure channel.'),('Onboarding','Approved vendors are added to our vendor list and invited to quote.')]
    flow = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in steps)
    return pagehead(p, [('Register as a vendor',None)], 'Register as a vendor', 'Supply materials, equipment or services to our piling, foundation and civil sites across India.', None) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap contact"><div class="formcard"><h2 style="margin-bottom:24px">Vendor details</h2>{form('vendor', p)}</div>
<aside class="side"><div><h2>How it works</h2><ul class="ticks">{flow}</ul></div>
<div><h2>Before you register</h2><p>Do not send bank details, PAN or GSTIN through this form. We request statutory documents only after review, through a secure channel.</p><p class="fine">Registration does not guarantee an order. Suntech Infra never asks vendors for money to register. {TODO('Confirm procurement contact and documents required')}</p></div>
<div><h2>Procurement team</h2><p><a href="mailto:{ORG['email']}?subject=Vendor%20registration">{ORG['email']}</a></p><p class="fine">{TODO('Replace with a procurement@ address once confirmed')}</p></div></aside></div></section>'''

def contact(p):
    return pagehead(p, [('Contact us',None)], 'Contact us', 'Talk to our engineering, equipment or investor teams.', None) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap contact"><div class="formcard"><h2 style="margin-bottom:24px">Send us a message</h2>{form('contact', p)}</div>
<aside class="side"><div><h2>Head office</h2><address>{ORG['legal']}<br>{ORG['street']}<br>{ORG['city']} {ORG['pin']}</address><a class="tlink" href="https://www.google.com/maps/search/?api=1&amp;query=NDM-2+Netaji+Subhash+Place+Pitampura+New+Delhi">Open in Google Maps {ARW}</a></div>
<div><h2>Phone</h2><p><a href="{tel(ORG['phone1'])}">{ORG['phone1']}</a><br><a href="{tel(ORG['phone2'])}">{ORG['phone2']}</a></p></div>
<div><h2>Email</h2><p><a href="mailto:{ORG['email']}">{ORG['email']}</a></p><p class="fine">Shared inboxes for enquiries, RFQs, careers and investors {TODO('to confirm')}.</p></div>
<div><h2>Quick routes</h2><p><a href="{p.u('request-a-quote/')}">Request a quote</a><br><a href="{p.u('equipment-rentals/','availability')}">Check equipment availability</a><br><a href="{p.u('investors/contacts/')}">Investor contacts</a></p></div></aside></div></section>'''

def governance(p):
    return pagehead(p, [('Corporate governance',None)], 'Corporate governance', 'Board, committees and codes of a company listed on NSE Emerge.', None) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap"><div class="pillars">
<div><h3>Board of directors</h3><p>Chairman and Managing Director: Mr. Gaurav Gupta. {TODO('Full board from the Annual Report')}</p></div>
<div><h3>Board committees</h3><p>{TODO('Audit, Nomination and Remuneration, Stakeholders Relationship and CSR committees, with members')}</p></div>
<div><h3>Compliance officer</h3><p>Ms. Bhawna Kapoor, Company Secretary and Compliance Officer.</p></div>
<div><h3>Statutory auditors</h3><p>Appointment approved by the Board on 15 July 2026 (NSE filing). {TODO('Auditor name')}</p></div>
<div><h3>Codes and policies</h3><p><a href="{p.u('company/policies/')}">Policies and compliance</a></p></div>
<div><h3>AGM and filings</h3><p><a href="{p.u('investors/governance/')}">AGM notices and voting results</a></p></div></div></div></section>'''

def policies(p):
    pol = ['Code of conduct for directors and senior management','Whistle-blower (vigil mechanism) policy','Policy on related party transactions','Policy for determination of materiality of events',
           'Archival policy','Nomination and remuneration policy','Corporate social responsibility policy','Prevention of sexual harassment (POSH) policy','HSE policy','Quality policy','Privacy policy']
    return pagehead(p, [('Policies and compliance',None)], 'Policies and compliance', 'Our policies, published as approved by the Board.', None) + \
      '<section class="sec" style="padding-top:32px"><div class="wrap"><div class="docs">' + ''.join(f'<div class="doc"><span class="doc__ic" aria-hidden="true">PDF</span><span><b>{t}</b><span>{TODO("PDF to be uploaded")}</span></span></div>' for t in pol) + \
      '</div><p class="fine" style="margin-top:16px">Only Board-approved versions will be linked. None are published here yet.</p></div></section>'

# ======================= INVESTORS =======================
def docs_for(cat): return ''.join(doc_card(*d) for d in DOCS if d[0] == cat)
def ir_head(p, t, sub, trail):
    return pagehead(p, trail, t, sub, None)

def investors_index(p):
    latest = ''.join(doc_card(*d) for d in sorted(DOCS, key=lambda d: d[3], reverse=True)[:6])
    return pagehead(p, [('Annual Reports',None)], 'Investor relations', 'Annual reports, results, disclosures and shareholder information for Suntech Infra Solutions Limited.', 'lab-interior.jpg') + f'''
<section aria-label="Share facts"><div class="wrap"><dl class="facts"><div><dt>Exchange</dt><dd>NSE Emerge</dd></div><div><dt>Symbol</dt><dd>SUNTECH</dd></div><div><dt>ISIN</dt><dd style="font-size:1.125rem">{ORG['isin']}</dd></div><div><dt>Listed</dt><dd>2 Jul 2025</dd></div><div><dt>IPO price</dt><dd>₹86</dd></div></dl></div></section>
<section class="sec"><div class="wrap"><div class="docfeat"><div><p style="color:#C9D3E0">Latest annual report</p><h2 style="margin-top:6px">Annual Report 2025–26</h2><p style="margin-top:10px">Filed with NSE on 20 July 2026, with the notice of the 17th AGM.</p></div>
<div class="btns"><a class="btn btn--primary" href="{DOCS[0][4]}">Download PDF</a><a class="btn btn--light" href="{p.u('investors/annual-reports/')}">All annual reports</a></div></div>
<div class="irnav" style="margin-top:28px">
<a href="{p.u('investors/annual-reports/')}">Annual reports<span>FY 2024–25 onwards</span></a><a href="{p.u('investors/financial-results/')}">Financial results<span>Half-yearly and annual</span></a><a href="{p.u('investors/presentations/')}">Presentations and calls<span>Decks, transcripts, audio</span></a>
<a href="{p.u('investors/shareholding/')}">Shareholding<span>Pattern and share data</span></a><a href="{p.u('investors/announcements/')}">Announcements<span>Orders and disclosures to NSE</span></a><a href="{p.u('investors/governance/')}">AGM and governance<span>Notices and voting results</span></a>
<a href="{p.u('investors/contacts/')}">Investor contacts<span>Company Secretary</span></a><a href="{p.u('company/governance/')}">Corporate governance<span>Board and committees</span></a><a href="https://www.nseindia.com/get-quotes/equity?symbol=SUNTECH">Share price on NSE<span>Opens nseindia.com</span></a></div></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Latest filings</h2></div><a class="btn btn--line" href="{p.u('investors/announcements/')}">All announcements {ARW}</a></div><div class="docs">{latest}</div>
<p class="fine" style="margin-top:16px">All documents open from the NSE archive. Integrated reports: not yet published.</p></div></section>'''

def ir_list(cat, title, sub, extra=''):
    def body(p):
        fys = sorted({d[1] for d in DOCS if d[0] == cat}, reverse=True)
        tabs = '<div class="tabs" role="tablist" aria-label="Financial year"><button type="button" class="tab" role="tab" aria-controls="docs-list" aria-selected="true" data-fy="">All years</button>' + ''.join(f'<button type="button" class="tab" role="tab" aria-controls="docs-list" aria-selected="false" data-fy="{f}">{f}</button>' for f in fys) + '</div>' if len(fys) > 1 else ''
        return ir_head(p, title, sub, [('Annual Reports','investors/'),(title,None)]) + f'<section class="sec" style="padding-top:32px"><div class="wrap">{tabs}<div class="docs" id="docs-list" role="tabpanel" aria-label="Documents" data-docs>{docs_for(cat)}</div>{extra}</div></section>'
    return body

def shareholding(p):
    return ir_head(p, 'Shareholding', 'Shareholding pattern and share information.', [('Annual Reports','investors/'),('Shareholding',None)]) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap"><dl class="spec"><div><dt>Exchange</dt><dd>NSE Emerge (SME platform)</dd></div><div><dt>Symbol</dt><dd>SUNTECH</dd></div><div><dt>ISIN</dt><dd>{ORG['isin']}</dd></div><div><dt>Face value</dt><dd>₹10 per share</dd></div><div><dt>Listing date</dt><dd>2 July 2025</dd></div><div><dt>Issue price</dt><dd>₹86 per share</dd></div></dl>
<div class="btns" style="margin-top:24px"><a class="btn btn--primary" href="https://www.nseindia.com/get-quotes/equity?symbol=SUNTECH">View shareholding pattern on NSE</a></div>
<p class="fine" style="margin-top:16px">Half-yearly shareholding pattern PDFs {TODO('to be linked from NSE filings')}. Registrar and transfer agent {TODO('name and contact')}.</p></div></section>'''

def ir_contacts(p):
    return ir_head(p, 'Investor contacts', 'For shareholder queries, transfers and grievances.', [('Annual Reports','investors/'),('Investor contacts',None)]) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap contact"><div><div class="pillars" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">
<div><h3>Company Secretary and Compliance Officer</h3><p>Ms. Bhawna Kapoor<br>{ORG['legal']}<br>{ORG['street']}, {ORG['city']} {ORG['pin']}<br>Email {TODO('investors@ to confirm')}<br>Phone <a href="{tel(ORG['phone1'])}">{ORG['phone1']}</a></p></div>
<div><h3>Registrar and transfer agent</h3><p>{TODO('Name, address and email of the RTA')}</p></div>
<div><h3>Investor relations advisor</h3><p>{TODO('Confirm whether to list the IR advisor')}</p></div></div></div>
<aside class="side"><div><h2>Send a query</h2><p>Use the contact form and choose "Investor relations".</p><a class="btn btn--line" href="{p.u('company/contact/')}">Contact form</a></div></aside></div></section>'''

# ======================= UTILITY =======================
def quote_page(p):
    return pagehead(p, [('Request a Quote',None)], 'Request a quote', 'Share the location and scope. Attach drawings, a soil report or a BOQ if you have them. An engineer reads every request.', None) + f'''
<section class="sec" style="padding-top:32px"><div class="wrap contact"><div class="formcard">{form('quote', p)}</div>
<aside class="side"><div><h2>What happens next</h2><ol class="steps" style="padding-left:20px;line-height:1.7;color:var(--steel)"><li><b style="color:var(--ink)">We read your scope</b> and ask for anything missing.</li><li><b style="color:var(--ink)">An engineer reviews</b> the ground data and access.</li><li><b style="color:var(--ink)">You get a proposal</b> with method, equipment and programme.</li></ol></div>
<div><h2>Only need equipment?</h2><p><a href="{p.u('equipment-rentals/','availability')}">Check equipment availability</a></p></div>
<div><h2>Call us</h2><p><a href="{tel(ORG['phone2'])}">{ORG['phone2']}</a><br><a href="{tel(ORG['phone1'])}">{ORG['phone1']}</a></p></div></aside></div></section>'''

def search_page(p):
    return pagehead(p, [('Search',None)], 'Search', 'Find pages, projects, equipment and documents.', None) + '''
<section class="sec" style="padding-top:32px"><div class="wrap"><form class="searchbox" role="search" data-search><label class="sr" for="sq">Search the site</label><input type="search" id="sq" placeholder="For example: diaphragm wall, SR 285, annual report"><button class="btn btn--primary" type="submit">Search</button></form>
<p class="count" style="margin-top:20px" aria-live="polite" data-s-count></p><ul class="results" data-s-results></ul></div></section>'''

def html_sitemap(p):
    groups = {}
    for path, t, d in PAGES:
        g = path.split('/')[0] or 'about'
        groups.setdefault(g, []).append((path, t))
    names = {'about':'About Us','expertise':'Expertise','projects':'Projects','equipment-rentals':'Equipment','how-we-work':'How We Work','company':'Company','investors':'Annual Reports','request-a-quote':'Request a Quote','search':'Search'}
    out = ''.join(f'<div><h2 style="font-size:1.125rem;margin-bottom:8px">{names.get(g,g)}</h2><ul style="padding-left:18px;line-height:1.9">' + ''.join(f'<li><a href="{p.u(pth)}">{esc(t.replace(" | Suntech Infra",""))}</a></li>' for pth, t in items) + '</ul></div>' for g, items in groups.items())
    return pagehead(p, [('Sitemap',None)], 'Sitemap', 'Every page on this site.', None) + f'<section class="sec" style="padding-top:32px"><div class="wrap"><div class="pillars" style="background:none">{out}</div></div></section>'
