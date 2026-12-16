"""Keller-style technique pages under /how-we-work/techniques/.
Technique descriptions are standard engineering practice. Suntech-specific statements come only from
the company profile, the fleet list and project data already used elsewhere on the site."""
from build import *
REG = load_register()

FIG = lambda label, svg, cap: (f'<figure class="tq__fig"><svg viewBox="0 0 760 300" role="img" aria-label="{label}">{svg}</svg>'
                               f'<figcaption>{cap} Diagram, not to scale.</figcaption></figure>')
GROUND = '<rect x="0" y="120" width="760" height="180" fill="#DCE0E6"/><line x1="0" y1="120" x2="760" y2="120" stroke="#03326E" stroke-width="3"/>'
T = lambda x, s: f'<text x="{x}" y="290" font-family="Montserrat,Arial" font-size="13" fill="#14213A" text-anchor="middle">{s}</text>'

SVG = {
 'bored': ('Bored cast-in-situ pile sequence: drill the bore, clean the base, lower the cage, concrete by tremie, finished pile',
   GROUND +
   '<rect x="58" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="74" y="40" width="12" height="160" fill="#5A6472"/>' + T(80, '1. Drill the bore') +
   '<rect x="208" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="214" y="246" width="32" height="12" fill="#5A6472"/>' + T(230, '2. Clean the base') +
   '<rect x="358" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="366" y="70" width="28" height="186" fill="none" stroke="#03326E" stroke-width="2" stroke-dasharray="6 4"/>' + T(380, '3. Lower the cage') +
   '<rect x="508" y="120" width="44" height="140" fill="#fff" stroke="#5A6472"/><rect x="508" y="190" width="44" height="70" fill="#9AA3AF"/><rect x="526" y="60" width="8" height="190" fill="#F5801D"/>' + T(530, '4. Tremie concrete') +
   '<rect x="658" y="120" width="44" height="140" fill="#9AA3AF"/><rect x="644" y="104" width="72" height="20" fill="#03326E"/>' + T(680, '5. Pile and cap'),
   'Bored cast-in-situ pile sequence.'),
 'dwall': ('Diaphragm wall sequence: guide walls, excavate a panel under slurry, lower the cage, concrete by tremie, repeat panel by panel',
   GROUND +
   '<rect x="50" y="108" width="14" height="24" fill="#03326E"/><rect x="96" y="108" width="14" height="24" fill="#03326E"/>' + T(80, '1. Guide walls') +
   '<rect x="200" y="120" width="70" height="140" fill="#C9E2F2" stroke="#5A6472"/><rect x="220" y="40" width="30" height="150" fill="#5A6472"/><path d="M214 190h42l-6 18h-30z" fill="#5A6472"/>' + T(235, '2. Grab under slurry') +
   '<rect x="355" y="120" width="70" height="140" fill="#C9E2F2" stroke="#5A6472"/><rect x="365" y="60" width="50" height="196" fill="none" stroke="#03326E" stroke-width="2" stroke-dasharray="6 4"/>' + T(390, '3. Lower the cage') +
   '<rect x="510" y="120" width="70" height="140" fill="#C9E2F2" stroke="#5A6472"/><rect x="510" y="180" width="70" height="80" fill="#9AA3AF"/><rect x="541" y="60" width="8" height="180" fill="#F5801D"/>' + T(545, '4. Tremie concrete') +
   '<rect x="640" y="120" width="40" height="140" fill="#9AA3AF" stroke="#fff"/><rect x="680" y="120" width="40" height="140" fill="#9AA3AF" stroke="#fff"/><rect x="720" y="120" width="30" height="140" fill="#C9E2F2" stroke="#5A6472"/>' + T(690, '5. Next panel'),
   'Diaphragm wall construction, panel by panel.'),
 'loadtest': ('Static pile load test: a hydraulic jack between the test pile and a steel reaction beam held down by reaction piles, with dial gauges measuring settlement',
   GROUND +
   '<rect x="170" y="120" width="30" height="160" fill="#9AA3AF"/><rect x="560" y="120" width="30" height="160" fill="#9AA3AF"/>'
   '<rect x="355" y="120" width="50" height="170" fill="#7D8794"/><rect x="150" y="40" width="460" height="26" fill="#03326E"/>'
   '<rect x="178" y="66" width="14" height="54" fill="#5A6472"/><rect x="568" y="66" width="14" height="54" fill="#5A6472"/>'
   '<rect x="360" y="70" width="40" height="44" fill="#F5801D"/><text x="380" y="98" font-family="Montserrat,Arial" font-size="11" fill="#14213A" text-anchor="middle">Jack</text>'
   '<circle cx="320" cy="112" r="9" fill="#fff" stroke="#14213A"/><circle cx="440" cy="112" r="9" fill="#fff" stroke="#14213A"/>'
   '<g font-family="Open Sans,Arial" font-size="12" fill="#14213A"><text x="380" y="30" text-anchor="middle">Reaction beam</text><text x="185" y="140" text-anchor="middle" fill="#fff">R</text><text x="575" y="140" text-anchor="middle" fill="#fff">R</text>'
   '<text x="460" y="150">Test pile</text><text x="610" y="200">Reaction piles (R)</text><text x="610" y="216">resist the uplift</text><text x="452" y="114">Dial gauges</text></g>',
   'Static load test with reaction piles.'),
 'pit': ('Low-strain pile integrity test: a small hammer taps the pile head, a sensor records the stress wave reflecting from the toe or from a defect',
   GROUND +
   '<rect x="330" y="110" width="80" height="180" fill="#9AA3AF"/><rect x="330" y="226" width="80" height="8" fill="#F5801D" opacity=".8"/>'
   '<path d="M300 70l26 34" stroke="#14213A" stroke-width="5"/><rect x="286" y="56" width="22" height="16" fill="#14213A"/>'
   '<rect x="380" y="98" width="14" height="12" fill="#03326E"/><path d="M387 98v-40h150" fill="none" stroke="#03326E" stroke-width="2"/>'
   '<rect x="537" y="30" width="190" height="70" fill="#fff" stroke="#5A6472"/><path d="M547 70h30l6-22 6 30 6-8h60l6-10 6 10h40" fill="none" stroke="#03326E" stroke-width="2"/>'
   '<path d="M360 130v80M372 130v80" stroke="#03326E" stroke-width="2" marker-end="url(#a)"/>'
   '<g font-family="Open Sans,Arial" font-size="12" fill="#14213A"><text x="210" y="60">Hand hammer</text><text x="560" y="118">Reflection trace</text>'
   '<text x="420" y="232">Change in section or toe shows as a reflection</text></g>',
   'Low-strain integrity test (sonic echo).'),
 'sc': ('Vibro stone column sequence: penetrate with the vibrator, feed stone, compact in lifts, finished column',
   '<rect x="0" y="80" width="760" height="220" fill="#DCE0E6"/><rect x="0" y="80" width="760" height="120" fill="#E9ECF0"/><line x1="0" y1="80" x2="760" y2="80" stroke="#03326E" stroke-width="3"/>'
   '<rect x="116" y="20" width="18" height="190" fill="#5A6472"/>' + T(125, '1. Penetrate') +
   '<rect x="306" y="20" width="18" height="170" fill="#5A6472"/><circle cx="315" cy="200" r="10" fill="#9AA3AF"/>' + T(315, '2. Feed stone or sand') +
   '<rect x="496" y="20" width="18" height="110" fill="#5A6472"/><rect x="488" y="130" width="34" height="80" rx="10" fill="#9AA3AF"/>' + T(505, '3. Compact in lifts') +
   '<rect x="666" y="80" width="38" height="130" rx="10" fill="#9AA3AF"/>' + T(685, '4. Finished column'),
   'Vibro column sequence.'),
 'micro': ('Micro pile sequence: drill a small-diameter hole with casing, place the bar, grout under pressure, connect to the structure',
   GROUND +
   '<rect x="90" y="120" width="16" height="140" fill="#fff" stroke="#5A6472"/><rect x="94" y="50" width="8" height="200" fill="#5A6472"/>' + T(98, '1. Drill with casing') +
   '<rect x="270" y="120" width="16" height="140" fill="#fff" stroke="#5A6472"/><rect x="276" y="70" width="4" height="186" fill="#03326E"/>' + T(278, '2. Place the bar') +
   '<rect x="450" y="120" width="16" height="140" fill="#9AA3AF"/><rect x="456" y="70" width="4" height="186" fill="#03326E"/><path d="M480 60h-14v60" fill="none" stroke="#F5801D" stroke-width="4"/>' + T(458, '3. Pressure grout') +
   '<rect x="630" y="120" width="16" height="140" fill="#9AA3AF"/><rect x="600" y="96" width="76" height="26" fill="#03326E"/>' + T(638, '4. Connect to footing'),
   'Micro pile installation.'),
 'sheet': ('Sheet piling: a vibro hammer on a crane drives interlocking steel sheets to form a continuous wall; plan view shows the interlocks',
   GROUND +
   '<rect x="150" y="20" width="60" height="44" fill="#F5801D"/><rect x="176" y="0" width="8" height="20" fill="#5A6472"/>'
   '<rect x="168" y="64" width="24" height="170" fill="#5A6472"/><rect x="214" y="120" width="24" height="150" fill="#7D8794"/><rect x="240" y="120" width="24" height="150" fill="#7D8794"/>'
   '<g font-family="Open Sans,Arial" font-size="12" fill="#14213A"><text x="222" y="46">Vibro hammer</text><text x="280" y="200">Driven sheets</text><text x="470" y="40">Plan view</text></g>'
   '<path d="M450 80h40l15 30h40l15-30h40l15 30h40l15-30h40" fill="none" stroke="#03326E" stroke-width="5"/>' + T(380, 'Interlocking sheets form a continuous retaining or cut-off wall'),
   'Sheet pile installation.'),
 'precast': ('Precast elements: cast in a yard, cure and inspect, lift and place on site',
   '<rect x="0" y="200" width="760" height="100" fill="#DCE0E6"/>'
   '<rect x="60" y="140" width="150" height="60" fill="none" stroke="#5A6472" stroke-width="3"/><rect x="66" y="150" width="138" height="44" fill="#9AA3AF"/>' + T(135, '1. Cast in moulds') +
   '<rect x="300" y="150" width="150" height="50" fill="#9AA3AF"/><path d="M310 140h130" stroke="#03326E" stroke-dasharray="4 4"/>' + T(375, '2. Cure and inspect') +
   '<path d="M560 20v40M600 20h-40" stroke="#5A6472" stroke-width="5"/><path d="M560 60l-30 50M560 60l30 50" stroke="#14213A" stroke-width="2"/><rect x="520" y="110" width="80" height="40" fill="#9AA3AF"/>'
   '<rect x="640" y="160" width="80" height="40" fill="#9AA3AF"/>' + T(620, '3. Lift and place'),
   'Precast element production and placing.'),
}

TECHNIQUES = [
 dict(slug='bored-cast-in-situ-piles', name='Bored cast-in-situ piles', group='Deep foundations', svg='bored',
  img=['rig-bucket-closeup.jpg', 'cage-tying.jpg', 'crane-lifting-cage.jpg', 'tremie-concreting.jpg', 'pile-heads-chipped.jpg'], case_tech='Bored cast-in-situ piles', reg_tech=['Piling', 'Piling and civil'],
  expertise='foundation-engineering', equip=['piling-rigs', 'crawler-cranes', 'concrete-boom-placers', 'batching-plants'],
  intro='A hydraulic rotary rig drills a bore to the founding level, a reinforcement cage is lowered in, and concrete is placed from the base up. Our standard method for heavy structures in mixed strata.',
  used_for=['Heavy foundations', 'Settlement control'],
  uses=['Foundations for refinery, petrochemical and power plant equipment and structures', 'High-rise residential and commercial towers',
        'Bridges, flyovers and metro structures', 'Sites with water-bearing or collapsing strata, using casing or support fluid'],
  process=['The rig sets a temporary casing through the top soft layers, then drills with a Kelly bar and bucket or auger to the design depth. Where the bore would collapse, bentonite or polymer support fluid holds it open.',
           'The base is cleaned, the bore depth is checked, and the reinforcement cage is lowered. Concrete is placed through a tremie pipe from the base up, displacing the support fluid, so the concrete never falls through water.',
           'After curing, the pile head is chipped to the cut-off level and the reinforcement is bent into the pile cap.'],
  advantages=['High load capacity from a single pile', 'Works in clay, sand, gravel and weak rock', 'Low vibration and noise compared with driven piles',
              'The soil from each bore is seen, so the ground is checked as you go', 'Large diameters cut the number of piles under heavy loads'],
  suntech='We run our own hydraulic rotary piling rigs, covering piles up to 2,000 mm diameter. Recent projects used 500 to 1,200 mm piles at depths of 10 to 40 m: 900 mm piles to 35 m at the Mundra PVC plant, 600 mm piles to 22.5 m at a petrochemical complex in Dahej, and a 1,200 mm trial pile at Sector 104, Gurugram. We use bentonite or polymer support as the ground requires.',
  qa='Every pile gets a bore log, cage and concrete records. We run initial and routine vertical, lateral and pull-out load tests and low-strain integrity tests, and hand the records over at completion.'),
 dict(slug='diaphragm-walls', name='Diaphragm walls', group='Earth retention', svg='dwall',
  img=['dwall-rig-tkil.jpg', 'dwall-cage-tkil.jpg', 'dwall-concreting-tkil.jpg'], case_tech='Diaphragm wall', reg_tech=[],
  expertise='foundation-engineering', equip=['diaphragm-wall-grabs', 'crawler-cranes'],
  intro='Reinforced concrete panels excavated under slurry with a hydraulic grab, joined panel by panel into a continuous wall that retains soil and cuts off groundwater.',
  used_for=['Excavation support', 'Seepage control'],
  uses=['Deep basements and underground structures', 'Excavations beside existing buildings or running plant',
        'Pits, sumps and handling systems in industrial plants', 'Walls that also carry vertical load'],
  process=['Shallow concrete guide walls are built first to set the line and guide the grab. The grab then excavates a panel while bentonite slurry keeps the trench open.',
           'The trench is cleaned, stop-ends are placed at the panel joints, and the reinforcement cage is lowered. Concrete is placed by tremie from the base up, displacing the slurry for reuse.',
           'Panels are built in a primary and secondary sequence so each new panel locks into its neighbours.'],
  advantages=['Retains soil and water in one structural wall', 'Low vibration, suited to work beside existing structures',
              'Can form the permanent basement wall', 'Deep walls are possible in soft and water-bearing ground'],
  suntech='We run our own D-wall grab and built the diaphragm wall for the salt handling system at TKIL, Dahej.',
  qa='Trench verticality, slurry properties, panel depth and concrete volumes are recorded for every panel.'),
 dict(slug='pile-load-testing', name='Pile load testing', group='Testing', svg='loadtest',
  img=[], card_img='load-test-kentledge.jpg', case_tech=None, reg_tech=[],
  expertise='foundation-engineering', equip=['crawler-cranes'],
  intro='A static load test pushes a pile with a hydraulic jack against kentledge or reaction piles and measures how much it settles, to prove the design capacity before or during production piling.',
  used_for=['Design verification', 'Quality assurance'],
  uses=['Initial tests on trial piles to confirm the design before production piling', 'Routine tests on working piles during production',
        'Lateral and pull-out tests for structures with horizontal or uplift loads'],
  process=['A test pile and its reaction piles (or a kentledge platform) are installed and allowed to cure. A steel reaction beam is set over the test pile with a calibrated jack between them.',
           'Load is applied in increments, usually to a multiple of the safe working load, and held at each stage while dial gauges record settlement. The load is then released in stages and the rebound recorded.',
           'The load and settlement curve shows whether the pile meets the design criteria in the governing standard, IS 2911 in India.'],
  advantages=['Direct proof of pile capacity in your ground', 'Lets the designer refine pile lengths before production',
              'Gives the client and consultant a test record for approval'],
  suntech='We carry out initial and routine vertical, lateral and pull-out load tests, and dynamic load tests (company profile). At Sector 104, Gurugram, a 1,200 mm trial pile was tested for a 468-tonne safe working load.',
  qa='Jacks and gauges are calibrated, and results are recorded against the test procedure approved by the consultant.'),
 dict(slug='pile-integrity-testing', name='Pile integrity testing', group='Testing', svg='pit',
  img=['pile-heads-chipped.jpg'], case_tech=None, reg_tech=[],
  expertise='foundation-engineering', equip=[],
  intro='A low-strain test that checks each pile for necking, voids or breaks by tapping the pile head and reading the stress wave reflected back from the toe.',
  used_for=['Quality assurance'],
  uses=['Screening a large number of working piles quickly', 'Checking piles where concreting records show an anomaly', 'Meeting test frequencies set in the specification'],
  process=['The pile head is trimmed to sound concrete. A sensor is fixed to the head and a hand hammer taps it.',
           'The sensor records the stress wave travelling down the pile and its reflection from the toe or from any change in section. Software plots the trace against depth.',
           'Piles with clean traces pass; any pile with an early reflection is investigated further. Testing follows IS 14893.'],
  advantages=['Fast: many piles can be tested in a day', 'No preparation beyond a clean pile head', 'Finds major defects before the pile cap is cast'],
  suntech='Integrity testing is in the scope of most of our piling contracts. Recent examples: 90 tests at each of the Sector 104 sites in Gurugram, 500 at the Virat Ramayan Mandir, and tests to IS 14893 at the Mundra PVC plant.',
  qa='Every trace is saved with the pile number and handed over with the pile records.'),
 dict(slug='stone-and-sand-columns', name='Stone and sand columns', group='Ground improvement', svg='sc',
  img=['eq-stone-column.jpg'], case_tech=None, reg_tech=['Sand columns (vibro flotation)'],
  expertise='ground-improvement', equip=['stone-column-rigs', 'vibro-hammers'],
  intro='A vibrating probe penetrates soft or loose soil and builds a column of compacted stone or sand, stiffening the ground so foundations settle less.',
  used_for=['Settlement control', 'Bearing capacity'],
  uses=['Tank foundations and storage areas', 'Industrial floors and warehouses', 'Embankments and approach roads', 'Loose sands at risk of liquefaction'],
  process=['The vibrator penetrates to the design depth under its own weight and vibration, assisted by water or air.',
           'Stone or sand is fed from the top or, in soft and water-bearing soils, through the tip of the probe (bottom feed). The probe is raised and re-driven in short lifts to compact each layer and push it into the surrounding soil.',
           'The finished columns and the soil between them act together as a stiffer layer under the foundation.'],
  advantages=['Often cheaper and faster than piling for moderate loads', 'Uses natural materials with little spoil', 'Improves drainage and reduces liquefaction risk'],
  suntech='We own 2 stone column rigs (company profile) and installed sand columns by vibro flotation at Pragati Maidan, New Delhi.',
  qa='Depth, stone consumption and compaction are recorded for each column. Plate load tests and CPTs before and after treatment prove the improvement.'),
 dict(slug='micro-piling', name='Micro piling', group='Deep foundations', svg='micro',
  img=[], case_tech=None, reg_tech=['Micro piling'],
  expertise='foundation-engineering', equip=[],
  intro='Small-diameter drilled and grouted piles with a steel bar or tube, for sites where large rigs cannot reach.',
  used_for=['Restricted access', 'Underpinning'],
  uses=['Tunnel portals and slopes in hill terrain', 'Strengthening existing foundations', 'Low-headroom and confined sites'],
  process=['A small rig drills the hole, usually with a temporary casing. A steel bar or tube is placed in the hole.',
           'Grout is injected under pressure as the casing is withdrawn, bonding the pile to the surrounding ground. The pile is then connected to a new or existing footing.'],
  advantages=['Small, light rigs for tight or remote sites', 'Low vibration near existing structures', 'Can be drilled through obstructions and rock'],
  suntech='We used micro piles at the Z-Morh tunnel project in Jammu and Kashmir.',
  qa='Drilling depth, grout volume and pressure are logged for every pile; load tests confirm capacity.'),
 dict(slug='sheet-piling', name='Sheet piling', group='Earth retention', svg='sheet',
  img=['eq-vibro-hammer.jpg'], case_tech=None, reg_tech=['Sheet piling'],
  expertise='foundation-engineering', equip=['vibro-hammers', 'crawler-cranes'],
  intro='Interlocking steel sections driven into the ground with a vibro hammer to form a continuous wall for temporary or permanent retention.',
  used_for=['Excavation support', 'Seepage control'],
  uses=['Temporary support for trenches, pits and basements', 'Cofferdams and water cut-off', 'Permanent retaining walls'],
  process=['A vibro hammer hung from a crane grips the sheet and vibrates it into the ground, guided by a frame to keep the line.',
           'Each sheet locks into the previous one, forming a continuous wall. Temporary sheets are extracted with the same hammer once the permanent works are complete.'],
  advantages=['Fast to install and remove', 'Sheets can be reused on temporary works', 'Forms a cut-off against groundwater'],
  suntech='We installed sheet piles at the HOM-DB diesel locomotive shed, Roza, Uttar Pradesh.',
  qa='Sheet position, verticality and toe level are recorded as the wall is driven.'),
 dict(slug='precast-elements', name='Precast elements', group='Civil works', svg='precast',
  img=['precast-elements.jpg'], case_tech=None, reg_tech=['Precast elements'],
  expertise='civil-works', equip=['crawler-cranes'],
  intro='Concrete elements cast in a controlled yard, cured and inspected, then lifted into place on site.',
  used_for=['Faster programmes', 'Quality control'],
  uses=['Underground elements and buoyancy blocks for pipelines', 'Repetitive civil elements on industrial sites'],
  process=['Elements are cast in steel moulds in a yard next to the site, cured, and inspected for dimensions and finish.',
           'Cranes lift and place the elements on prepared bedding, often while other work continues on site.'],
  advantages=['Consistent quality from yard conditions', 'Less work at the final location', 'Casting can run ahead of site readiness'],
  suntech='We cast underground elements and buoyancy blocks for the HRRL refinery at Pachpadra.',
  qa='Concrete cubes, dimensions and lifting inspections are recorded for each batch.'),
]
TECH_BY = {t['slug']: t for t in TECHNIQUES}
TECH_BY_NAME = {t['name'].lower(): t for t in TECHNIQUES}
TECH_BY_NAME.update({'diaphragm wall': TECH_BY['diaphragm-walls'], 'static load testing': TECH_BY['pile-load-testing'],
                     'pile load testing': TECH_BY['pile-load-testing'], 'load testing': TECH_BY['pile-load-testing'],
                     'micro piles': TECH_BY['micro-piling'], 'sheet piles': TECH_BY['sheet-piling'], 'vibro stone columns, top and bottom feed': TECH_BY['stone-and-sand-columns'],
                     'vibro compaction and sand columns': TECH_BY['stone-and-sand-columns'], 'sand columns (vibro flotation)': TECH_BY['stone-and-sand-columns']})

def full_body(p, t, li, photos=''):
    steps = '<ol class="tq__steps">' + ''.join(f'<li><h3>{esc(h)}</h3><p>{esc(x)}</p></li>' for h, x in t['steps']) + '</ol>'
    var = '<div class="tq__vars">' + ''.join(f'<div><h3>{esc(h)}</h3><p>{esc(x)}</p></div>' for h, x in t['variants']) + '</div>'
    rows = ''.join(f'<tr><th scope="row">{esc(r)}</th><td>{esc(v)}</td><td><a href="{REF[s][1]}" target="_blank" rel="noopener">{esc(REF[s][0].split(",")[0])}</a></td></tr>' for r, v, s in t['code'])
    std = ''.join(f'<li><b>{esc(c)}</b><span>{esc(d)}</span></li>' for c, d in t['standards'])
    faq = ''.join(f'<details><summary>{esc(q)}</summary><div class="in"><p>{esc(a)}</p></div></details>' for q, a in t['faq'])
    refs = ''.join(f'<li><a href="{REF[r][1]}" target="_blank" rel="noopener">{esc(REF[r][0])}</a></li>' for r in t['refs'])
    return f"""<h2>Common uses</h2>{li(t['uses'])}
<h2>How it works</h2>{steps}
<h2>Methods we use</h2>{var}
<div class="tq__pros"><div><h2>Advantages</h2>{li(t['advantages'])}</div><div><h2>Limitations</h2>{li(t['limits'])}</div></div>
<h2>Quality assurance</h2><p>{esc(t['qa'])}</p>
<h2>What the code requires</h2><p class="fine" style="margin:6px 0 12px">Key values from the governing standards, for reference. The project specification and drawings always govern; check current editions before use.</p>
<div class="scroll"><table class="tq__code"><thead><tr><th scope="col">Item</th><th scope="col">Requirement</th><th scope="col">Source</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Standards we work to</h2><ul class="tq__std">{std}</ul>
<h2>How Suntech delivers it</h2><p>{esc(t['suntech'])}</p>
{f'<div class="gallery" style="margin-top:20px">{photos}</div>' if photos else ''}
<h2>Frequently asked questions</h2><div class="acc">{faq}</div>
<h2 class="tq__refh">References</h2><ul class="tq__refs">{refs}</ul>"""

def tech_href(name):
    t = TECH_BY_NAME.get(name.lower())
    return f'how-we-work/techniques/{t["slug"]}/' if t else None

def technique_page(t):
    path = f'how-we-work/techniques/{t["slug"]}/'
    trail = [('How We Work', 'how-we-work/'), ('Techniques', 'how-we-work/techniques/'), (t['name'], None)]
    def body(p):
        cases = [c for c in CASES if t['case_tech'] and c['tech'] == t['case_tech']]
        cases += [c for c in CASES if c not in cases and any(tech_href(n) == path for n, u in ARTICLES.get(c['slug'], {}).get('techniques', []))]
        extra = {'pile-integrity-testing': ('indiabulls-pharmacare-sector-104', 'virat-ramayan-mandir'), 'pile-load-testing': ('indiabulls-pharmacare-sector-104', 'hrrl-pachpadra-barmer')}
        cases += [CASE_BY[s] for s in extra.get(t['slug'], ()) if s in CASE_BY and CASE_BY[s] not in cases]
        regs = [r for r in REG if r['tech'] in t['reg_tech'] and not r['case']] if t['reg_tech'] and t['reg_tech'][0] not in ('Piling',) else []
        cards = ''.join(case_card(p, c) for c in cases[:3])
        reglist = ''.join(f'<li>{esc(r["name"])}<span>{esc(r["place"])}</span></li>' for r in regs)
        proj = (f'<div class="cards">{cards}</div>' if cards else '') + (f'<ul class="tq__reg">{reglist}</ul>' if reglist else '')
        if not proj: proj = '<p class="tq__none">Project write-ups for this technique are being prepared.</p>'
        fig = FIG(*SVG[t['svg']])
        photos = ''.join(f'<img src="{p.img(i)}" alt="{esc(t["name"])} on a Suntech Infra site" loading="lazy">' for i in t['img'][1:])
        hero = pic(p, t['img'][0], f'{t["name"]} on a Suntech Infra site', eager=True) if t['img'] else fig.replace('<figure class="tq__fig">', '<figure class="tq__fig tq__fig--hero">')
        if not t['img']: fig = '<p class="fine" style="margin-bottom:8px"><span class="todo">[Site photographs of this technique to be added]</span></p>'
        groups = {}
        for o in TECHNIQUES: groups.setdefault(o['group'], []).append(o)
        side = ''.join(f'<h3>{esc(g)}</h3><ul>' + ''.join(f'<li><a href="{p.u("how-we-work/techniques/"+o["slug"]+"/")}"{" aria-current=\"page\"" if o is t else ""}>{esc(o["name"])}</a></li>' for o in os_) + '</ul>' for g, os_ in groups.items())
        eq = ''.join(f'<li><a href="{p.u("equipment-rentals/"+s+"/")}">{esc(EQ_BY[s]["name"])}</a></li>' for s in t['equip'] if s in EQ_BY)
        ex = EX_BY[t['expertise']]
        li = lambda xs: '<ul class="tq__list">' + ''.join(f'<li>{esc(x)}</li>' for x in xs) + '</ul>'
        return f'''<div class="diffuse"><div class="wrap">{crumbs(p, trail)}
<header class="tq__head"><div><h1>{esc(t['name'])}</h1><p class="phead__lead">{esc(t['intro'])}</p>
<div class="tq__used"><h2>Typically used for</h2><p>{' · '.join(esc(u) for u in t['used_for'])}</p></div>
<div class="btns"><a class="btn btn--primary" href="{p.u('request-a-quote/')}">Request a quote</a><a class="btn btn--line" href="{p.u('company/contact/')}">Get assistance</a></div></div>
<div class="tq__hero">{hero}</div></header>
{('<dl class="tq__glance">' + ''.join(f'<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in t['glance']) + '</dl>') if t.get('glance') else ''}</div></div>
<section class="sec"><div class="wrap story"><article class="story__body tq__body">
{fig}
{full_body(p, t, li, photos) if t.get('steps') else f'''<h2>Common uses</h2>{li(t['uses'])}
<h2>Process</h2>{''.join(f'<p>{esc(x)}</p>' for x in t['process'])}
<h2>Advantages</h2>{li(t['advantages'])}
<h2>How Suntech delivers it</h2><p>{esc(t['suntech'])}</p>
<h2>Quality assurance</h2><p>{esc(t['qa'])}</p>'''}
{f'<div class="gallery" style="margin-top:28px">{photos}</div>' if photos and not t.get('steps') else ''}
</article>
<aside class="story__side"><nav class="tq__side" aria-label="Techniques"><h2>Techniques</h2>{side}</nav>
{f'<div class="tq__side"><h2>Equipment used</h2><ul>{eq}</ul></div>' if eq else ''}
<div class="tq__side"><h2>Part of</h2><ul><li><a href="{p.u('expertise/'+ex['slug']+'/')}">{esc(ex['name'])}</a></li></ul></div></aside></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Related projects</h2></div><a class="btn btn--line" href="{p.u('projects/')}">Show more projects {ARW}</a></div>{proj}</div></section>
{band(p, f'Need {t["name"].lower()} on your site?', 'Send the soil report, drawings and programme.')}'''
    ld = [{'@context': 'https://schema.org', '@type': 'Service', 'name': t['name'], 'serviceType': t['name'], 'description': t['intro'],
           'provider': {'@id': D + '/#org'}, 'areaServed': 'IN'}]
    if t.get('faq'):
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']]})
    page(path, f'{t["name"]}: how it works', t['intro'][:158], body, 'how-we-work/', trail, ld, og=t['img'][0] if t['img'] else 'rig-panorama.jpg')

def techniques_index():
    trail = [('How We Work', 'how-we-work/'), ('Techniques', None)]
    def body(p):
        groups = {}
        for t in TECHNIQUES: groups.setdefault(t['group'], []).append(t)
        out = ''
        for g, ts in groups.items():
            out += f'<h2 style="margin:40px 0 18px">{esc(g)}</h2><div class="tiles tiles--4">' + ''.join(tile(p, esc(t['name']), esc(t['intro'].split('. ')[0].rstrip('.') + '.'), p.u('how-we-work/techniques/'+t['slug']+'/'), t.get('card_img') or (t['img'][0] if t['img'] else 'diagrams/'+t['slug']+'.svg')) for t in ts) + '</div>'
        fit = [('Heavy loads from towers, plant or bridges', 'bored-cast-in-situ-piles'), ('Deep basement or pit beside existing buildings', 'diaphragm-walls'),
               ('Wide area on soft clay or loose sand (tanks, warehouses, embankments)', 'stone-and-sand-columns'), ('Prove a pile design before production piling', 'pile-load-testing'),
               ('Check every pile is continuous before the caps are cast', 'pile-integrity-testing'), ('Tight access, low headroom or underpinning', 'micro-piling'),
               ('Temporary trench or cofferdam', 'sheet-piling')]
        rows = ''.join(f'<tr><th scope="row">{esc(a)}</th><td><a href="{p.u("how-we-work/techniques/"+s+"/")}">{esc(TECH_BY[s]["name"])}</a></td><td>{esc(TECH_BY[s]["standards"][0][0]) if TECH_BY[s].get("standards") else ""}</td></tr>' for a, s in fit)
        chooser = f'<h2 style="margin:8px 0 8px">Which technique fits?</h2><p class="lede" style="margin-bottom:16px">A starting point. The right answer comes from your soil report, loads and site; our engineers will confirm it.</p><div class="scroll"><table class="tq__code"><thead><tr><th scope="col">Your problem</th><th scope="col">Technique</th><th scope="col">Governing code</th></tr></thead><tbody>{rows}</tbody></table></div>'
        return pagehead(p, trail, 'Techniques', 'How each method works, where it fits, the Indian Standards behind it, and the projects where we have used it.', 'rig-panorama.jpg') + f'<section class="sec" style="padding-top:40px"><div class="wrap">{chooser}{out}</div></section>' + band(p, 'Not sure which technique fits?', 'Send us your soil report and drawings.')
    page('how-we-work/techniques/', 'Foundation and ground engineering techniques', 'Bored piles, diaphragm walls, load and integrity testing, stone columns, micro piles, sheet piles and precast elements: how each works.', body, 'how-we-work/', trail)

# ---------- Full-page content for the five core techniques (researched Dec 2026) ----------
# Code values: IS 2911 (Part 1/Sec 2):2010, IS 2911 (Part 4), IS 9556:1980, IS 15284 (Part 1):2003, IS 14893:2021.
# Values from earlier editions are labelled as such on the page; the project specification always governs.
REF = {
 'is2911': ('IS 2911 (Part 1/Sec 2):2010, bored cast in-situ concrete piles', 'https://law.resource.org/pub/in/bis/S03/is.2911.1.2.2010.pdf'),
 'is2911-4': ('IS 2911 (Part 4):2013, load test on piles (BIS record)', 'https://services.bis.gov.in/php/BIS_2.0/bisconnect/knowyourstandards/Indian_standards/isdetails/NDM4'),
 'is2911-4-1985': ('IS 2911 (Part 4):1985, earlier edition of the load test code', 'https://law.resource.org/pub/in/bis/S03/is.2911.4.1985.pdf'),
 'is9556': ('IS 9556:1980, design and construction of diaphragm walls', 'https://law.resource.org/pub/in/bis/S03/is.9556.1980.pdf'),
 'is15284': ('IS 15284 (Part 1):2003, stone columns', 'https://law.resource.org/pub/in/bis/S03/is.15284.1.2003.pdf'),
 'is15284-2026': ('IS 15284 (Part 1):2026, first revision (BIS record)', 'https://www.services.bis.gov.in/php/BIS_2.0/bisconnect/knowyourstandards/Indian_standards/isdetails/NjcxMTA='),
 'is14893': ('IS 14893:2021, low strain integrity testing of piles', 'https://shop.standards.ie/en-ie/standards/is-14893-2021-177083_saig_bis_bis_3095377/'),
 'astm4945': ('ASTM D4945, high-strain dynamic testing of deep foundations', 'https://webstore.ansi.org/standards/astm/astmd494517'),
 'csl': ('Cross-hole sonic logging, ASTM D6760 (review)', 'https://journal.ump.edu.my/construction/article/download/9572/3071'),
 'lam': ('Lam et al., polymer and bentonite support fluids in bored piles (2010)', 'https://research.manchester.ac.uk/en/publications/2cfe216a-7769-47e4-8300-182ab541df4f'),
 'k-bored': ('Keller: bored piles / drilled shafts', 'https://www.keller.com/expertise/techniques/bored-piles-drilled-shafts'),
 'k-dwall': ('Keller: diaphragm walls / barrettes (grab)', 'https://www.keller.com/expertise/techniques/diaphragm-walls-barrettes-grab'),
 'k-vsc': ('Keller: vibro stone columns / vibro replacement', 'https://www.keller.com/expertise/techniques/vibro-stone-columns-vibro-replacement'),
}

FULL = {
 'bored-cast-in-situ-piles': dict(
  glance=[('Diameter', 'Up to 2,000 mm with our rigs; 450 mm is the code minimum'), ('Depth on recent projects', '10 to 40 m'), ('Governing code', 'IS 2911 (Part 1/Sec 2)'), ('Our fleet', 'Our own hydraulic rotary piling rigs')],
  steps=[('Set out and case the top', 'The pile position is surveyed and the rig sets a temporary casing through the top soft layers. The code asks for at least 2 m of casing, more where the ground needs it.'),
         ('Bore to founding level', 'A Kelly bar with a bucket or auger drills to the design depth. Where the bore would collapse, it is kept full of bentonite or polymer support fluid, held at least 1.5 m above the groundwater level.'),
         ('Check and clean the base', 'The depth is measured against the design, the base is cleaned, and the fluid at the bottom of the bore is tested. Concreting does not start if its density is above 1.12.'),
         ('Lower the reinforcement cage', 'The cage goes in with spacers for at least 50 mm cover. Circular piles carry at least six 12 mm bars, and at least 0.4% steel over the full length.'),
         ('Concrete by tremie', 'Concrete flows through a tremie pipe from the base up in one continuous pour, with the pipe kept at least 1 m inside the rising concrete. It is cast above the cut-off level so the contaminated top can be removed.'),
         ('Cut off and test', 'After at least 7 days the head is chipped to cut-off level. Integrity tests and load tests then confirm the pile before the pile cap is cast.')],
  variants=[('Cased dry bore', 'Stable cohesive ground above the water table: a temporary casing holds the top and the rest of the bore stands open.'),
            ('Bentonite-supported bore', 'The standard method in water-bearing sands and silts. The slurry forms a filter cake on the bore wall and is cleaned and recycled through a desanding plant.'),
            ('Polymer-supported bore', 'Synthetic polymer fluid needs a smaller plant and is simpler to mix. Field trials in the UK found polymer-supported piles gave a stiffer load response than a bentonite-supported pile.'),
            ('Permanent liner or rock socket', 'A steel liner stays in place through loose fill, soft marine clay or aggressive groundwater; in rock, the pile is socketed into the rock for end bearing and friction.')],
  limits=['Needs working room for the rig, a crane and, with support fluid, a mixing and desanding plant.', 'Spoil and used fluid have to be removed and disposed of.', 'Concrete quality depends on base cleaning and tremie discipline, which is why every pile is recorded and tested.', 'For light loads on good ground, a shallow foundation or ground improvement is usually cheaper.'],
  code=[('Minimum concrete grade', 'M25 (M30 for marine piles)', 'is2911'), ('Minimum cement content', '400 kg/m³; 350 kg/m³ with a proper mix design and admixtures', 'is2911'), ('Slump at placing', '150 to 180 mm', 'is2911'),
        ('Tremie pipe', 'At least 200 mm diameter for 25 mm aggregate; kept at least 1 m inside the concrete', 'is2911'),
        ('Bentonite before concreting', 'Density no more than 1.12 at the base; fresh mix 1.03 to 1.10; pH 9 to 11.5', 'is2911'), ('Fluid level', 'At least 1.5 m above groundwater', 'is2911'),
        ('Verticality', 'Within 1.5% for vertical piles', 'is2911'), ('Position', '75 mm or D/6, whichever is less; for piles over 600 mm, 75 mm or D/10, whichever is more', 'is2911'),
        ('Cover to main bars', 'At least 50 mm', 'is2911'), ('Chipping', 'Not before 7 days after casting', 'is2911')],
  standards=[('IS 2911 (Part 1/Sec 2):2010', 'Design and construction of bored cast in-situ concrete piles'), ('IS 2911 (Part 4):2013', 'Load test on piles'), ('IS 14893:2021', 'Low strain integrity testing of piles')],
  faq=[('What is the difference between bored and driven piles?', 'A bored pile is formed by removing soil and filling the hole with reinforced concrete, so it causes little vibration and the ground can be checked as it is drilled. A driven pile is forced into the ground and displaces the soil, which is noisier and harder to use next to existing structures.'),
       ('Why is bentonite or polymer used?', 'In sands, silts and below the water table the bore wall would collapse. A support fluid held above the groundwater level keeps the bore open until the concrete displaces it.'),
       ('How is a bored pile checked?', 'Every pile has a record of its depth, strata, cage, fluid and concrete. Low strain integrity tests check its shape, and static load tests on trial and working piles check its capacity under IS 2911 (Part 4).'),
       ('What size of pile do I need?', 'The diameter and depth come from the loads and the soil investigation. Send your soil report and loads and our engineers will propose a pile size and method.')],
  refs=['is2911', 'is2911-4', 'lam', 'k-bored']),

 'diaphragm-walls': dict(
  glance=[('Wall thickness', 'Structural walls typically 450 to 1,200 mm (IS 9556)'), ('Panel length', 'Usually 1.5 to 6 m'), ('Governing code', 'IS 9556 (reaffirmed 2023)'), ('Our fleet', '4 diaphragm wall rigs')],
  steps=[('Build guide walls', 'Two shallow reinforced concrete guide walls, typically 100 to 250 mm thick and 1 to 2 m deep, set the line of the wall and guide the grab.'),
         ('Excavate the primary panels', 'A hydraulic grab digs each panel while bentonite slurry, kept at least 1.5 m above the groundwater, holds the trench open.'),
         ('Clean and check', 'The trench is cleaned and its depth and verticality are checked. The code allows 1 in 80 out of vertical.'),
         ('Place stop-ends and the cage', 'Stop-end tubes form the panel joints, and the reinforcement cage goes in with at least 75 mm cover.'),
         ('Concrete by tremie', 'Concrete with 150 to 200 mm slump and a water-cement ratio of 0.6 or less is placed by tremie, displacing the slurry for reuse.'),
         ('Build the secondary panels', 'The stop-ends are drawn after the concrete sets, and secondary panels fill the gaps to complete a continuous wall. A capping beam ties the top before excavation starts.')],
  variants=[('Structural RCC wall', 'Retains soil and water around a basement or pit, and can be the permanent wall.'),
            ('Cut-off wall', 'A thinner grout or plastic concrete wall that stops seepage where no structural strength is needed.'),
            ('Load-bearing elements (barrettes)', 'Single rectangular panels that act as deep foundations for heavy columns.'),
            ('Propped, anchored or top-down', 'The wall is held by temporary props, ground anchors or the permanent floor slabs as the excavation goes down.')],
  limits=['Needs space for guide walls, the grab rig, a crane and a slurry plant.', 'Slurry must be mixed, tested, cleaned and disposed of under control.', 'Panel joints are the most likely leakage points, so stop-ends and sequencing need care.', 'For shallow or temporary excavations, sheet piles or secant piles are often cheaper.'],
  code=[('Fresh bentonite density', '1.04 to 1.10 g/ml', 'is9556'), ('Density before concreting', 'No more than 1.25 g/ml', 'is9556'), ('pH and viscosity', 'pH 9.5 to 12; Marsh viscosity 30 to 90 s', 'is9556'),
        ('Slurry level', 'At least 1.5 m above the water table (Amendment 1)', 'is9556'), ('Verticality', 'Within 1 in 80', 'is9556'), ('Guide wall tolerance', 'No more than 25 mm in 3 m', 'is9556'),
        ('Concrete', 'Slump 150 to 200 mm; water-cement ratio 0.6 or less', 'is9556'), ('Cover and bar spacing', 'At least 75 mm clear cover; at least 100 mm clear between bars', 'is9556')],
  standards=[('IS 9556:1980', 'Design and construction of diaphragm walls (reaffirmed 2023)'), ('IS 14344:2021', 'Diaphragms for under-seepage control')],
  faq=[('When is a diaphragm wall better than sheet piles?', 'When the excavation is deep, the ground is wet, neighbouring structures are close, or the wall will be the permanent basement wall. Sheet piles suit shallower or temporary support.'),
       ('Is a diaphragm wall watertight?', 'The concrete panels are close to watertight; the joints are the weak points. Careful stop-ends, sequencing and, where needed, waterstops keep seepage low.'),
       ('Can it carry building loads?', 'Yes. A structural diaphragm wall can carry vertical load, and single panels (barrettes) are used as deep foundations.'),
       ('How deep can you build?', 'Depth depends on the grab, the ground and the wall thickness. Send the drawings and soil report and we will confirm what our rigs can reach on your site.')],
  refs=['is9556', 'k-dwall']),

 'pile-load-testing': dict(
  glance=[('Governing code', 'IS 2911 (Part 4):2013'), ('Test types', 'Vertical compression, lateral and pull-out'), ('Initial test load', 'At least 2.5 × the estimated safe load'), ('Routine test load', '1.5 × the working load')],
  steps=[('Plan the test', 'Initial tests are on separate trial piles, built the same way as the working piles, to set the design. Routine tests are on working piles, to check them.'),
         ('Build the reaction', 'Reaction piles or ground anchors are set at least 3 pile diameters from the test pile, or a kentledge platform is built. The reaction should exceed the maximum test load with a margin.'),
         ('Set up and calibrate', 'A steel beam spans the test pile with a calibrated hydraulic jack between them. Dial gauges on independent datum bars measure settlement.'),
         ('Load in stages', 'Load goes on in steps of about 20% of the safe load, each held until settlement slows to the rate the code sets, then the maximum load is held.'),
         ('Unload and record rebound', 'The load comes off in stages and the elastic rebound is recorded.'),
         ('Interpret', 'The load-settlement curve gives the safe load from the code criteria. The 2013 revision sets separate criteria by pile diameter.')],
  variants=[('Initial (trial) test', 'On a trial pile before production piling, loaded to at least 2.5 times the estimated safe load to find the capacity.'),
            ('Routine test', 'On selected working piles, loaded to 1.5 times the working load to check them.'),
            ('Lateral and pull-out tests', 'For structures with horizontal or uplift loads: pipe racks, towers, jetties and tanks.'),
            ('Cyclic test', 'Load and unload at each stage to separate shaft friction from end bearing, on initial tests.'),
            ('High-strain dynamic test', 'A drop weight strikes the pile and sensors record force and velocity (ASTM D4945). Faster than a static test; used alongside static tests, not covered by IS 2911 (Part 4).')],
  limits=['A static test takes days and needs a heavy reaction system and crane support.', 'A trial pile must be built exactly like the working piles, or its result does not apply.', 'Dynamic tests need correlation with static results on the same site.'],
  code=[('Initial test load', 'Not less than the estimated safe load × 2.5', 'is2911-4'), ('Routine test load', 'At least 1.5 × the working load', 'is2911-4-1985'),
        ('Load increments', 'About 20% of the safe load', 'is2911-4-1985'), ('Reaction capacity', 'At least 25% above the final test load', 'is2911-4-1985'),
        ('Anchor piles', 'At least 3 shaft diameters (2 m minimum) from the test pile', 'is2911-4-1985'), ('Gauges', 'At least 2 dial gauges for a single pile, 4 for a group', 'is2911-4-1985'),
        ('Routine tests', 'Typically about 0.5% of working piles, up to 2% where the structure or soil calls for it', 'is2911-4-1985')],
  standards=[('IS 2911 (Part 4):2013', 'Load test on piles (vertical, lateral, pull-out)'), ('ASTM D4945', 'High-strain dynamic testing of deep foundations')],
  faq=[('What is the difference between an initial and a routine test?', 'An initial test is on a separate trial pile before production, taken well past the working load to establish the design capacity. A routine test is on a working pile, taken to 1.5 times its working load to confirm it.'),
       ('How many piles are load tested?', 'The project specification sets the number. Code guidance has been about 0.5% of working piles for routine tests, rising to 2% for sensitive structures or variable ground.'),
       ('Can a dynamic test replace a static load test?', 'It can reduce the number of static tests once it has been correlated with static results on the same site. Most specifications in India still ask for static tests.'),
       ('How long does a test take?', 'Setting up the reaction usually takes longer than the loading itself. We plan the reaction piles into the piling sequence so the test does not hold up production.')],
  refs=['is2911-4', 'is2911-4-1985', 'astm4945']),

 'pile-integrity-testing': dict(
  glance=[('Governing code', 'IS 14893:2021 (pulse-echo method)'), ('Method', 'Hand hammer and accelerometer at the pile head'), ('Typical use', 'Screening most or all working piles'), ('Reliable range', 'Up to about 20 to 30 pile diameters deep')],
  steps=[('Prepare the pile head', 'The pile is trimmed to sound concrete and a small spot is ground flat for the sensor.'),
         ('Fix the sensor', 'An accelerometer is fixed to the head with a coupling compound.'),
         ('Tap and record', 'A light hand hammer strikes the head several times and the instrument averages the stress waves travelling down and back.'),
         ('Read the trace', 'The reflection from the toe gives the pile length. An earlier reflection points to a change in section or concrete quality.'),
         ('Classify and report', 'Each pile is reported as sound or with an anomaly at a stated depth.'),
         ('Follow up anomalies', 'A suspect pile is investigated further: excavation, coring, cross-hole testing or a load test, before the engineer decides on acceptance or a repair.')],
  variants=[('Low strain (pulse-echo)', 'Fast and cheap, with no preparation beyond a clean head. Our standard screening test.'),
            ('Cross-hole sonic logging', 'Ultrasonic pulses between access tubes cast into the cage (ASTM D6760) map the concrete across the whole length. Typically one tube per 0.25 to 0.35 m of diameter, at least three.'),
            ('High-strain dynamic test', 'A drop weight gives capacity and integrity together (ASTM D4945).')],
  limits=['The signal fades with depth: beyond about 20 to 30 pile diameters, or in stiff soils, the toe may not be seen.', 'It does not measure capacity, and it can miss small defects or a second defect below the first.', 'Defects very near the head are hard to read.'],
  code=[('Scope', 'Pulse-echo testing of bored and driven cast in-situ concrete piles', 'is14893'), ('Cross-hole tubes', 'One per 0.25 to 0.35 m of diameter, at least three', 'csl')],
  standards=[('IS 14893:2021', 'Low strain non-destructive integrity testing of piles'), ('ASTM D6760', 'Cross-hole sonic logging of concrete deep foundations'), ('ASTM D4945', 'High-strain dynamic testing')],
  faq=[('What does a pile integrity test tell you?', 'It shows whether the pile is continuous to its toe and flags changes in section or concrete quality, with the depth of each. It does not tell you the load the pile can carry.'),
       ('Does it replace a load test?', 'No. Integrity tests check the shape of many piles quickly; load tests check the capacity of a few. Most projects need both.'),
       ('When can a pile be tested?', 'Once the concrete has gained enough strength and the head has been trimmed to sound concrete, before the pile cap is cast.'),
       ('What happens if a pile shows an anomaly?', 'It is investigated further by excavation, coring or another test. The structural engineer then accepts it, asks for a repair or adds a pile.')],
  refs=['is14893', 'csl', 'astm4945']),

 'stone-and-sand-columns': dict(
  glance=[('Suitable soils', 'Soft clays (undrained strength about 7 to 50 kPa) and loose sands'), ('Governing code', 'IS 15284 (Part 1), revised 2026'), ('Typical depth in India', 'About 15 m, deeper is possible'), ('Our fleet', '2 stone column rigs')],
  steps=[('Trial and design', 'Diameter, spacing and depth come from the soil investigation and, on large sites, a field trial. A triangular grid is preferred.'),
         ('Penetrate', 'A vibroflot sinks to the design depth under its own weight and vibration, helped by water jets (wet method) or air (dry method).'),
         ('Feed the stone', 'Hard, inert stone graded from about 75 mm down to 2 mm is fed from the top or through the tip of the probe.'),
         ('Compact in lifts', 'The probe is raised and re-driven in short lifts. Peak readings on the ammeter or hydraulic gauge show each lift has reached full density.'),
         ('Place the blanket', 'A compacted sand blanket at least 0.5 m thick spreads the load and drains pore water from the columns.'),
         ('Load test', 'Single-column and three-column group tests at a trial site, then routine tests across the area.')],
  variants=[('Wet top feed (vibro replacement)', 'For soft to firm soils with a high water table. Water jets flush the hole and stone is fed from the surface.'),
            ('Dry bottom feed', 'Stone goes down a tube to the tip of the probe, so the hole never has to stand open. Suits soft or water-bearing soils where flushing is not wanted.'),
            ('Rammed stone columns', 'A cased hole is bored or a closed pipe is driven, then stone is placed and rammed in stages.'),
            ('Sand columns by vibro flotation', 'Densifies loose sands and silty sands to raise bearing capacity and reduce liquefaction risk.')],
  limits=['Not for sensitive clays and silts that lose strength when vibrated, or very soft clays below about 7 kPa.', 'Needs a firmer layer below the weak soil, or columns long enough to control settlement.', 'Best for wide loaded areas and structures that tolerate some settlement; heavy point loads usually need piles.', 'The wet method produces water and fines that have to be managed on site.'],
  code=[('Soils', 'Soft clays with undrained strength about 7 to 50 kPa; loose sands', 'is15284'), ('Stone', 'Well graded, about 75 mm to 2 mm, hard and inert', 'is15284'),
        ('Pattern', 'Triangular preferred; equivalent diameter 1.05 × spacing', 'is15284'), ('Sand blanket', 'At least 0.5 m, compacted to 75 to 80% relative density', 'is15284'),
        ('Initial load tests', 'Single column and a 3-column group, to 1.5 × design load', 'is15284'), ('Routine tests', 'About one per 625 m², to 1.1 × design load', 'is15284')],
  standards=[('IS 15284 (Part 1):2026', 'Design and construction for ground improvement: stone columns (supersedes the 2003 edition)'), ('IS 1888:1982', 'Method of load test on soils (plate load test)')],
  faq=[('When are stone columns better than piles?', 'For wide areas with moderate loads, such as tank farms, warehouses and embankments, where the problem is settlement or loose ground. Stone columns are usually quicker and cheaper there; heavy concentrated loads still need piles.'),
       ('What is the difference between top feed and bottom feed?', 'Top feed drops stone into a water-flushed hole from the surface. Bottom feed delivers stone through a tube to the tip of the probe, so the hole never stands open.'),
       ('How is the improvement proven?', 'Each column is logged for depth, stone used and compaction readings. Load tests on single columns and groups, and plate load tests or CPTs before and after treatment, show the improvement.'),
       ('Do stone columns help with liquefaction?', 'Yes. They densify loose sands and give pore water a drainage path, which reduces the risk of liquefaction.')],
  refs=['is15284', 'is15284-2026', 'k-vsc']),
}
for _t in TECHNIQUES:
    _t.update(FULL.get(_t['slug'], {}))
