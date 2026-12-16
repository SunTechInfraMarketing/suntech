"""Content for the Suntech Infra website. Every figure here has a source noted beside it.
Sources: CP = Company Profile (corporate presentation, 2026); SITE = suntechinfra.com (Dec 2026);
FL = Equipments_List.pdf (fleet list); OJ = Ongoing Job Details, 1 Oct 2026; RP = Recent projects.xlsx;
MAP = Project map (99 records); NSE = filings on nsearchives.nseindia.com; BG = Brand Guidelines v1.0."""
import json, re

from siteconfig import COMPANY, METRICS, metric
# Company details and figures come from config/company.json and config/metrics.json (single source of truth).
_C = COMPANY
ORG = dict(
    legal=_C['legal_name'], short=_C['short_name'], founded=str(_C['founded_year']),
    nse=_C['listing']['symbol'], isin=_C['listing']['isin'], listed=_C['listing']['listed_on'],
    phone1=_C['phones']['main'], phone2=_C['phones']['plant'], email=_C['email'],
    street=_C['address']['street'], city=_C['address']['city'], pin=_C['address']['pin'],
    domain=_C['domain'],
)

# 'Our work at scale' band: the metric ids are listed in config/metrics.json -> scale_band.
SCALE = [(str(metric(m)['value']), metric(m)['suffix'], metric(m)['label'], metric(m)['source']) for m in METRICS['scale_band']]

# Client testimonials: one list, used by the home page rotator, the Clients page and the case studies.
# Wording is verbatim from the client letters; add a new one only with the client's written approval.
TESTIMONIALS = [
    dict(id='lt-hrrl', quote='Has successfully executed piling work of 6211 Nos. pile … in 6 months recorded time frame.',
         who='G.K. Wadhwa, RCM, L&T Energy Hydrocarbon', project='HRRL Pachpadra refinery, Barmer', case='hrrl-pachpadra-barmer'),
    dict(id='tecnimont-barauni', quote='Completed the job within the specified time frame … maintaining all safety rules & regulations.',
         who='Prashant Purushan, Project Manager, Tecnimont', project='EPCC 8 polypropylene unit, IOCL Barauni', case='iocl-barauni-refinery'),
    dict(id='airproducts-barauni', quote='We are extremely satisfied and appreciate the performance of Suntech.',
         who='Vikas Bhatia, Air Products', project='Hydrogen and nitrogen plant, IOCL Barauni', case='barauni-hydrogen-nitrogen-plant'),
]
TESTIMONIAL = {t['id']: t for t in TESTIMONIALS}

# ---------------- EXPERTISE ----------------
EXPERTISE = [
 dict(slug='foundation-engineering', name='Foundation engineering', img='site-wide-dahej.jpg',
  short='Bored, driven, precast, CFA, sheet and micro piles, retention systems and pile testing.',
  lead='Piles designed and installed for the strata on your site, from 400 to 2,000 mm diameter, with our own rigs and our own test records.',
  techniques=[
   ('Bored cast-in-situ piles', 'A hydraulic rotary rig drills the bore with a Kelly bar, the reinforcement cage is lowered and concrete is placed by tremie from the base up. Our standard method for heavy structures and variable strata.'),
   ('Driven cast-in-situ and precast piles', 'A casing or precast element is driven to set. Suited where spoil removal is a problem and the ground allows driving.'),
   ('CFA piles', 'A continuous-flight auger drills and concrete is pumped through the stem as it is withdrawn, so the bore is never left open.'),
   ('Micro piles', 'Small-diameter piles for restricted access and underpinning. Used at the Z-Morh tunnel project in Jammu and Kashmir.'),
   ('Sheet piles', 'Interlocking steel sections driven with a vibro hammer for temporary or permanent retention. Used at the HOM-DB loco shed, Roza.'),
   ('Diaphragm walls', 'Reinforced concrete panels excavated under slurry with a hydraulic grab, for deep basements and retaining structures beside existing buildings.'),
   ('Secant piles and ground anchors', 'Interlocking piles or tied-back anchors that hold excavation faces where a D-wall is not needed.'),
   ('Load testing', 'Initial and routine vertical, lateral and pull-out load tests, dynamic load tests and pile integrity tests (PIT), with records for handover.'),
  ],
  apps=['Refineries and petrochemical units', 'Power plants', 'High-rise residential towers', 'Metro, rail and highway structures', 'Industrial plants and warehouses'],
  limits='Pile diameters of 400 to 2,000 mm (fleet range on suntechinfra.com). Recorded pile depths on recent projects run from 10 m to 40 m. Maximum depth and diameter for a given rig depend on its torque, Kelly length and the ground, so we confirm them against your soil report.',
  equip=['piling-rigs', 'diaphragm-wall-grabs', 'vibro-hammers', 'crawler-cranes'],
  projects=['mundra-green-pvc', 'indiabulls-pharmacare-sector-104', 'hrrl-pachpadra-barmer', 'tkil-dahej-diaphragm-wall'],
  faq=[('What pile diameters can Suntech install?', 'Our rig fleet covers bored piles from 400 mm to 2,000 mm diameter. Recent projects used 500 to 1,000 mm piles at depths of 10 to 40 m.'),
       ('Do you carry out pile load testing?', 'Yes. We run initial and routine vertical, lateral and pull-out load tests, dynamic load tests and pile integrity tests, and hand over the records.')]),
 dict(slug='ground-improvement', name='Ground improvement', img='eq-stone-column.jpg',
  short='Stone columns, vibro compaction, soil nailing and in-house design.',
  lead='Strengthen weak or loose ground so foundations settle less, often at lower cost than piling.',
  techniques=[
   ('Vibro stone columns, top and bottom feed', 'A vibrating probe penetrates the soft layer and builds a column of compacted stone. Bottom feed delivers stone through the probe tip for soft or water-bearing soils.'),
   ('Vibro compaction and sand columns', 'Densifies loose granular soil. Used with vibro flotation at Pragati Maidan, New Delhi.'),
   ('Soil nailing', 'Steel bars grouted into an excavation face to stabilise cuts and slopes.'),
   ('CPT and load tests', 'Cone penetration tests and plate load tests before and after treatment prove the improvement.'),
  ],
  apps=['Tank foundations and storage areas', 'Industrial floors and warehouses', 'Embankments and approach roads', 'Sites with loose fill or soft clay'],
  limits='We own 2 stone column rigs (company profile). The improvement achievable depends on soil grading and fines content; we design from your soil investigation and prove it by testing.',
  equip=['stone-column-rigs', 'vibro-hammers'],
  projects=[],
  faq=[('When is ground improvement better than piling?', 'When loads are moderate and the problem is settlement or liquefaction of soft or loose soil, stone columns or vibro compaction can carry the load at lower cost and faster than piles.')]),
 dict(slug='civil-works', name='Civil works', img='civil-dahej.jpg',
  short='Pile caps, pedestals, plinth beams, superstructure and turnkey civil packages.',
  lead='We plan pile caps in parallel with piling, so the next stage of your project starts sooner and interfaces stay with one contractor.',
  techniques=[
   ('Pile caps, pedestals and plinth beams', 'Reinforcement, shuttering, concreting and curing planned rig by rig behind the piling front.'),
   ('Sub-structure and superstructure', 'Columns, utility buildings and plant structures. Current work includes the chloro-alkali package at Mundra.'),
   ('Precast elements', 'Underground and buoyancy blocks cast for the HRRL refinery at Pachpadra.'),
   ('Infrastructure works', 'Substations, bridges, boundary walls and drains for industrial and rail clients.'),
  ],
  apps=['Refinery and petrochemical plant packages', 'Substations', 'Rail over- and under-bridges', 'Industrial buildings'],
  limits='Recent civil packages: 14,848 m³ concrete and 2,130 MT steel (Adani Green PVC sub-structure); 18,654 m³ and 785 MT (chloro-alkali package). Larger scopes are planned with partners where needed.',
  equip=['concrete-boom-placers', 'batching-plants', 'crawler-cranes', 'earthmoving-equipment'],
  projects=['mundra-green-pvc', 'tkil-dahej-diaphragm-wall'],
  faq=[('Can Suntech take on pile caps as well as piling?', 'Yes. Taking piling and pile caps together removes an interface and lets caps start while piling continues on the next front.')]),
 dict(slug='industrial-infrastructure', name='Industrial and infrastructure engineering', img='mundra.jpg',
  short='Foundation and civil packages for refineries, power, metro, rail and highways.',
  lead='Most of our work is inside running or new industrial plants, where safety systems, permits and tight interfaces with the EPC contractor matter as much as the piling itself.',
  techniques=[
   ('Refineries and petrochemicals', 'Piling packages at IOCL Barauni, Panipat and Paradip, HRRL Pachpadra, HPCL Visakhapatnam and Mundra.'),
   ('Power plants', 'Thermal power projects at Buxar, Jawaharpur, Unchahar, Kanti, North Chennai, Gadarwara and Nabinagar.'),
   ('Metro, rail and highways', 'DMRC corridors, Patna metro, DFCC bridges, the New Yamuna railway bridge and the Dwarka Expressway.'),
   ('Cement, gas and chemicals', 'Cement plants, ammonia and LNG storage, and chemical plants at Dahej.'),
  ],
  apps=['EPC contractors', 'Industrial project owners', 'Infrastructure developers'],
  limits='Project names above come from our project register. Client names are shown only where approved for publication.',
  equip=['piling-rigs', 'crawler-cranes', 'concrete-boom-placers'],
  projects=['iocl-barauni-refinery', 'ntpc-gadarwara', 'deepak-chem-tech-dahej', 'indo-asia-copper'],
  faq=[]),
]

# ---------------- EQUIPMENT (FL = fleet list; CP = profile counts) ----------------
# cap = numeric value for filtering, unit shown beside it
EQUIP = [
 dict(slug='piling-rigs', name='Hydraulic rotary piling rigs', cat='Piling and foundation', owned=None, img=['rig-sr185-sky.jpg','rig-auger.jpg','rig-sr155-crane.jpg','eq-piling-rig.jpg','rigs-crew.jpg','fleet-wide.jpg','rig-panorama.jpg'],
  summary='Rotary rigs with Kelly bars for bored cast-in-situ piles.', unit='kN·m', capname='Rated torque',
  models=[('Sany SR 360',350),('Sany SR 285',280),('Sany SR 235',230),('Sany SR 205',200),('Sany SR 185',185),('Sany SR 155',150)],
  apps=['Bored cast-in-situ piles', 'CFA piles (with CFA tooling)', 'Casing installation'],
  attach=['Kelly bars, augers and buckets [sizes to confirm]', 'Casing oscillator [confirm if owned]'],
  ops='Each rig is hired with a trained operator and needs a level, compacted working platform designed for its track pressure, plus a service crane for cages and casings.',
  safety='Platform certificate before mobilisation, daily pre-start inspection, exclusion zone around the mast and Kelly, and banksman for all travel.',
  note='Torque values are from our fleet list, which gives no unit; kN·m is assumed and needs confirming.'),
 dict(slug='diaphragm-wall-grabs', name='Diaphragm wall grabs', cat='Diaphragm wall', owned=None, img=['dwall-rig-tkil.jpg','dwall-cage-tkil.jpg','dwall-concreting-tkil.jpg','eq-dwall.jpg'],
  summary='Hydraulic grabs for diaphragm wall panels under slurry.', unit='mm wall width', capname='Wall width',
  models=[('Sany SR 235 grab attachment',1200),('Casagrande B200 grab',None)],
  apps=['Diaphragm walls for basements and pits', 'Cut-off walls', 'Retaining structures'],
  attach=['Bentonite plant and desanding unit [confirm]', 'Guide wall formwork'],
  ops='Hired with operator and grab crew. Needs guide walls, a slurry plant and a crane for reinforcement cages.',
  safety='Slurry level monitoring, cage lifting plan, edge protection at open panels.',
  note='Sany SR 235 grab: 600 to 1,200 mm (fleet list). Casagrande B200: listed as "600 mm to" with the upper limit missing.'),
 dict(slug='crawler-cranes', name='Crawler and service cranes', cat='Cranes and lifting', owned=None, img=['site-rigs-cranes.jpg','concrete-pour-wide.jpg','crane-lifting-cage.jpg','eq-crane.jpg','rig-panorama.jpg'],
  summary='Service cranes for cage handling, casings and general lifting.', unit='t', capname='Capacity',
  models=[('Sany SCC1500',150),('XCMG QY50K',50),('Sany SCC450',45)],
  apps=['Reinforcement cage handling', 'Casing and tremie handling', 'General site lifting'],
  attach=['Hooks, slings and lifting beams [confirm]'],
  ops='Hired with certified operator and rigger. Lifting plan required for every critical lift.',
  safety='Third-party load test certificates, daily checks, outrigger or track ground assessment, no one under a suspended load.',
  note='XCMG QY50K is listed as a crawler crane in the fleet list; the model name usually denotes a truck crane, so please confirm. The 25 service cranes count is from the company profile. Our old website claimed cranes up to 250 t; the fleet list tops out at 150 t.'),
 dict(slug='concrete-boom-placers', name='Concrete boom placers', cat='Concreting', owned=None, img=['eq-boom-placer.jpg'],
  summary='Putzmeister placing booms for pile caps, rafts and structures.', unit='m boom', capname='Boom length',
  models=[('Putzmeister boom placer 42 m',42),('Putzmeister boom placer 36 m',36)],
  apps=['Pile caps and rafts', 'Columns and slabs', 'Large continuous pours'],
  attach=['Pipelines and hoses [confirm]'], ops='Hired with operator. Needs a stable base and pump connection.',
  safety='Boom exclusion zone, outrigger checks, pipeline pressure checks.', note=''),
 dict(slug='vibro-hammers', name='Vibro hammers', cat='Piling and foundation', owned=None, img=['eq-vibro-hammer.jpg'],
  summary='Vibratory hammers for sheet piles and casings.', unit='t', capname='Rating',
  models=[('OMS SVR50NF',8),('PTC 30H1A',None)],
  apps=['Sheet pile driving and extraction', 'Casing installation'], attach=['Clamps [confirm]'],
  ops='Crane-suspended; hired with crane and operator.', safety='Lifting plan, clamp inspection, vibration monitoring near structures.',
  note='OMS SVR50NF: 8 t (fleet list). PTC 30H1A: the fleet list entry reads "41200mm Ton", which needs correcting.'),
 dict(slug='man-lifts', name='Man lifts', cat='Cranes and lifting', owned=None, img=[],
  summary='Boom man lift for work at height.', unit='ft', capname='Working height',
  models=[('XCMG man lift',135)], apps=['Work at height on structures and plant'], attach=[],
  ops='Hired with trained operator.', safety='Harness anchored in the basket, wind limits, ground check.', note='135 ft from the fleet list.'),
 dict(slug='shotcrete-machines', name='Shotcrete machines', cat='Concreting', owned=None, img=[],
  summary='Sprayed concrete for slopes, tunnels and excavation faces.', unit='m', capname='Reach',
  models=[('Sany SPJ3217',32)], apps=['Slope and excavation face protection', 'Tunnel lining'], attach=[],
  ops='Hired with nozzleman and operator.', safety='Rebound zone control, PPE including face protection.', note='32 m from the fleet list; please confirm it is boom reach.'),
 dict(slug='stone-column-rigs', name='Stone column rigs', cat='Drilling and ground improvement', owned=None, img=['eq-stone-column.jpg'],
  summary='Vibro rigs for top- and bottom-feed stone columns.', unit='', capname='', models=[],
  apps=['Stone columns', 'Vibro compaction'], attach=['Bottom-feed stone delivery system'], ops='Hired with crew, or as part of a ground improvement package.',
  safety='Probe lifting plan, exclusion zone.', note='Make and model not in the fleet list.'),
 dict(slug='batching-plants', name='Batching plants', cat='Concreting', owned=None, img=['eq-batching.jpg'],
  summary='On-site concrete batching for large piling and civil packages.', unit='', capname='', models=[],
  apps=['On-site concrete supply'], attach=[], ops='Mobilised with operators and a QA technician.', safety='Guarding, silo access control.', note='Capacity per plant not in the fleet list.'),
 dict(slug='milling-machines', name='Milling machines', cat='Earthmoving and roads', owned=None, img=['eq-milling.jpg'],
  summary='Road surface milling.', unit='', capname='', models=[], apps=['Road resurfacing'], attach=[], ops='Hired with operator.', safety='Traffic management.', note='Make and model not in the fleet list.'),
 dict(slug='earthmoving-equipment', name='Earthmoving and support machines', cat='Earthmoving and roads', owned=None, img=['excavator-flagmen.jpg','eq-excavator.jpg','eq-backhoe.jpg','eq-dumper.jpg','eq-roller.jpg','eq-mixer.jpg'],
  summary='Excavators, backhoe loaders, dumpers, transit mixers and vibratory rollers.', unit='', capname='', models=[],
  apps=['Excavation and spoil removal', 'Concrete delivery', 'Compaction'], attach=[], ops='Hired with operators, usually alongside a piling spread.',
  safety='Reversing alarms, banksman, segregated walkways.', note='Images are placeholders from the profile, not photos of our own machines.'),
]
EQ_CATS = ['Piling and foundation', 'Diaphragm wall', 'Cranes and lifting', 'Concreting', 'Earthmoving and roads', 'Drilling and ground improvement']

# ---------------- CASE STUDIES (CP pages 17–34 unless noted) ----------------
CASES = [
 dict(slug='mundra-green-pvc', title='Green PVC plant piling and sub-structure', owner='Mundra Petrochem Ltd (Adani)', place='Mundra, Kachchh, Gujarat', state='Gujarat',
  sector='Petrochemical', work='Foundation engineering', tech='Bored cast-in-situ piles', status='Piling completed', img=['mundra.jpg'], year='2024–2026',
  overview='Bored piling, pile caps, pedestals and plinth beams for the Green PVC plant inside the Mundra SEZ. Our largest single order.',
  challenge='[To be written by the project team: ground conditions, programme and access constraints.]',
  scope='Piling work, pile caps, pedestals and plinth beams for Green PVC (SEZ premises).',
  solution='[To be written: pile design basis and how 9 rigs were sequenced to finish 8,941 piles in 8 months.]',
  equip='9 piling rigs, 9 service cranes',
  facts=[('Piles','8,941'),('Duration','8 months'),('Diameter','600 mm: 349 · 750 mm: 7,606 · 900 mm: 986'),('Depth','17 to 30 m'),('Concrete','M35, 1,13,700 m³'),('Reinforcement','9,050.32 MT'),('Load tests','45 (9 vertical, 36 lateral)'),('Integrity tests','2,777'),('Peak manpower','250 to 300')],
  timeline='Piling completed 15 May 2025 (company profile). Civil sub-structure: 14,848 m³ concrete and 2,130 MT steel, scheduled to 30 June 2026.',
  quality='45 load tests and 2,777 pile integrity tests.', safety='[To be added: HSE set-up and records for this site.]',
  related=['indo-asia-copper','deepak-chem-tech-dahej']),
 dict(slug='deepak-chem-tech-dahej', title='Polycarbonate, offsite and utilities piling', owner='Deepak Chem Tech Limited', place='Dahej, Bharuch, Gujarat', state='Gujarat',
  sector='Chemical', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=['site-wide-dahej.jpg','rig-sr185-sky.jpg','cage-tying.jpg','crane-lifting-cage.jpg','tremie-concreting.jpg','pile-heads-chipped.jpg','team-cranes-wide.jpg','toolbox-talk.jpg','site-office-ambulance.jpg'], year='2026',
  overview='Bored cast-in-situ piles for the polycarbonate, offsite and utilities areas of a chemical complex at Dahej.',
  challenge='[To be written by the project team.]', scope='6,400 bored piles with initial and routine load testing.', solution='[To be written.]',
  equip='7 to 8 rigs, 8 to 10 service cranes',
  facts=[('Piles','6,400'),('Duration','9 months'),('Reinforcement','2,889 MT'),('Concrete grade','M30'),('Load tests','Initial and routine: vertical, lateral, pull-out'),('Integrity tests','654')],
  timeline='Effective 2 January 2026 (ongoing job register). In progress.', quality='Initial and routine load tests; 654 pile integrity tests.',
  safety='HSE park set up on site (photo).', related=['mundra-green-pvc','indo-asia-copper']),
 dict(slug='indo-asia-copper', title='Integrated copper smelter and refining plant piling', owner='Indo Asia Copper Limited', place='Amreli district, Gujarat [location to confirm]', state='Gujarat',
  sector='Industrial', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=[], year='2026',
  overview='Bored piles for an integrated copper smelter and refinery in Gujarat.', challenge='[To be written.]', scope='3,510 main-works piles of 600 and 750 mm.', solution='[To be written.]',
  equip='4 rigs, 4 service cranes, 1 RMC plant',
  facts=[('Piles','3,510'),('Diameter','600 and 750 mm'),('Depth','30 m'),('Duration','7 months'),('Concrete grade','M30 / M35'),('Integrity tests','100% of piles')],
  timeline='Work orders from January to July 2026 (ongoing job register).', quality='Initial and routine load tests; integrity test on every pile.', safety='[To be added.]',
  related=['mundra-green-pvc','deepak-chem-tech-dahej']),
 dict(slug='ntpc-gadarwara', title='NTPC Gadarwara super thermal power project', owner='L&T Construction for NTPC', place='Gadarwara, Madhya Pradesh', state='Madhya Pradesh',
  sector='Power', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=[], year='2025–2026',
  overview='Bored cast-in-situ piles for L&T at NTPC Gadarwara.', challenge='[To be written.]', scope='3,285 bored piles.', solution='[To be written.]',
  equip='6 rigs, 7 service cranes',
  facts=[('Piles','3,285'),('Depth','28 m'),('Reinforcement','4,435 MT'),('Concrete grade','M30 / M35'),('Integrity tests','500')],
  timeline='Effective July 2025; scheduled to October 2026 (ongoing job register).', quality='Initial and routine load tests; 500 integrity tests.', safety='[To be added.]',
  related=['tata-projects-nabinagar','iocl-barauni-refinery']),
 dict(slug='virat-ramayan-mandir', title='Virat Ramayan Mandir piling and civil works', owner='Shri Mahavir Sthan Nyas Samiti', place='East Champaran, Bihar', state='Bihar',
  sector='Heritage', work='Foundation and civil', tech='Bored cast-in-situ piles', status='In progress', img=[], year='2024–2026',
  overview='Piling and civil works for the Virat Ramayan Mandir temple complex, which includes a 33-foot Shivling.', challenge='[To be written.]',
  scope='3,310 bored piles and civil works.', solution='[To be written.]', equip='6 rigs, 6 service cranes',
  facts=[('Piles','3,310'),('Depth','23 m'),('Reinforcement','1,061 MT'),('Concrete grade','M30'),('Integrity tests','500')],
  timeline='Effective 21 June 2024 (ongoing job register). Listed as in progress.', quality='Initial and routine load tests; 500 integrity tests.', safety='[To be added.]',
  related=['ntpc-gadarwara']),
 dict(slug='tata-projects-nabinagar', title='Bored piling at a thermal power plant, Nabinagar', owner='Tata Projects Limited', place='Nabinagar, Aurangabad, Bihar', state='Bihar',
  sector='Power', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=[], year='2025–2026',
  overview='Our first contract from Tata Projects: bored piles at the NTPC Nabinagar thermal power plant.', challenge='[To be written.]', scope='1,200 bored piles.', solution='[To be written.]',
  equip='3 rigs, 3 service cranes', facts=[('Piles','1,200'),('Depth','22 m'),('Reinforcement','794 MT'),('Concrete grade','M25')],
  timeline='Awarded November 2025 (NSE disclosure).', quality='Initial and routine load tests.', safety='[To be added.]', related=['ntpc-gadarwara']),
 dict(slug='indiabulls-pharmacare-sector-104', title='Residential towers, Sector 104 (SP 2)', owner='Indiabulls Pharmacare Limited', place='Sector 104, Gurugram, Haryana', state='Haryana',
  sector='Building', work='Foundation engineering', tech='Bored cast-in-situ piles', status='Completed', img=['indiabulls-pharma.jpg','safety-week-indiabulls.jpg'], year='2026',
  overview='Cast-in-situ piling for three residential towers.', challenge='[To be written.]', scope='450 piles of 1,000 mm.', solution='[To be written.]',
  equip='2 rigs, 2 cranes',
  facts=[('Piles','450'),('Duration','5 months'),('Diameter','1,000 mm'),('Depth','35 m: 422 · 40 m: 24 · 15 m: 4'),('Concrete','M50, 12,405 m³'),('Reinforcement','1,009 MT'),('Load tests','9'),('Integrity tests','90'),('Peak manpower','60')],
  timeline='Completed May 2026.', quality='9 load tests, 90 integrity tests.', safety='Safety week and road safety campaign held on site (photo).',
  related=['indiabulls-nests-sector-104','experion-sector-151-noida']),
 dict(slug='indiabulls-nests-sector-104', title='Towers A to D, Sector 104 (SP 3)', owner='Indiabulls Nests Limited', place='Sector 104, Gurugram, Haryana', state='Haryana',
  sector='Building', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=['indiabulls-nests.jpg'], year='2026',
  overview='Cast-in-situ piling for four residential towers.', challenge='[To be written.]', scope='417 piles of 1,000 mm.', solution='[To be written.]',
  equip='3 rigs, 3 cranes',
  facts=[('Piles','417'),('Diameter','1,000 mm'),('Depth','35 m: 412 · 30 m: 5'),('Concrete','M40, 12,577 m³'),('Reinforcement','1,031 MT'),('Load tests','10'),('Integrity tests','90')],
  timeline='22% complete on 29 November 2026 (company profile). [Completion date to confirm: the profile says Feb 2026.]', quality='10 load tests, 90 integrity tests.', safety='[To be added.]',
  related=['indiabulls-pharmacare-sector-104','experion-sector-151-noida']),
 dict(slug='experion-sector-151-noida', title='Group housing, Sector 151', owner='Experion Developers Pvt. Ltd.', place='Sector 151, Noida, Uttar Pradesh', state='Uttar Pradesh',
  sector='Building', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=['experion.jpg'], year='2026–2027',
  overview='Bored piling for a group housing project.', challenge='[To be written.]', scope='1,107 piles of 1,000 mm.', solution='[To be written.]',
  equip='3 rigs, 3 cranes',
  facts=[('Piles','1,107'),('Duration','15 months'),('Diameter','1,000 mm'),('Depth','30 m: 254 · 25 m: 183 · 20 m: 670'),('Concrete','M55: 6,385 m³ · M30: 15,167 m³'),('Reinforcement','1,912 MT'),('Load tests','23'),('Integrity tests','1,107')],
  timeline='Test pile done, initial test running. [Completion to confirm: Nov 2027 in profile, 16 Dec 2027 in job register.]', quality='Integrity test on every pile.', safety='[To be added.]',
  related=['indiabulls-nests-sector-104']),
 dict(slug='hrrl-pachpadra-barmer', title='HRRL refinery piling, Pachpadra', owner='L&T Hydrocarbon Engineering for HRRL', place='Pachpadra, Barmer, Rajasthan', state='Rajasthan',
  sector='Refinery', work='Foundation engineering', tech='Bored cast-in-situ piles', status='Completed', img=['hse-award-event.jpg','hse-excellence-award.jpg'], year='2021',
  overview='Piling for the dual-feed cracker unit at the HRRL refinery, delivered in six months.', challenge='[To be written.]', scope='Bored piles of 500, 600 and 750 mm.', solution='[To be written.]',
  equip='[To be added]',
  facts=[('Piles','6,212'),('Duration','13 Feb to 20 Dec 2021'),('Diameter','500, 600, 750 mm'),('Depth','10 to 16 m'),('Concrete','29,680 m³'),('Reinforcement','3,321 MT')],
  timeline='Completed December 2021.', quality='[To be added.]', safety='HSE Excellence Award from L&T Hydrocarbon for the DFCU project.',
  testimonial='lt-hrrl',
  related=['iocl-barauni-refinery']),
 dict(slug='iocl-barauni-refinery', title='IOCL Barauni refinery expansion: five piling packages', owner='McDermott, Technip Energies, Air Products, Tecnimont and ISGEC', place='Barauni, Bihar', state='Bihar',
  sector='Refinery', work='Foundation engineering', tech='Bored cast-in-situ piles', status='Completed', img=['iocl-barauni.jpg'], year='2021–2023',
  overview='Five piling packages for different EPC contractors at the IOCL Barauni refinery expansion.', challenge='[To be written.]',
  scope='5,214 piles of 500 to 750 mm across five packages.', solution='[To be written.]', equip='[To be added]',
  facts=[('McDermott','850 piles, 20 to 26 m, 2022–2023'),('Technip Energies','368 piles, 15 to 25 m, 2022–2023'),('Air Products','1,047 piles, 13 to 20 m, 2022–2023'),('Tecnimont','2,001 piles, 12 to 26 m, 2021–2022'),('ISGEC','948 piles, 14 to 23 m, 2022–2023')],
  timeline='December 2021 to October 2023.', quality='[To be added.]', safety='Best Safety Conscious Person award, BR-09 expansion AVU project (L&T).',
  testimonial='tecnimont-barauni',
  related=['hrrl-pachpadra-barmer']),
 dict(slug='tkil-dahej-diaphragm-wall', title='Diaphragm wall and civil works, salt handling system', owner='TKIL', place='Dahej, Gujarat', state='Gujarat',
  sector='Industrial', work='Retention and civil', tech='Diaphragm wall', status='In progress', img=['dwall-rig-tkil.jpg','dwall-cage-tkil.jpg','dwall-concreting-tkil.jpg','civil-dahej.jpg'], year='2025–2026',
  overview='Diaphragm wall installation and civil works for a salt handling system at Dahej.', challenge='[To be written.]', scope='D-wall panels and civil works.', solution='[To be written.]',
  equip='Grab rig, service crane [to confirm]', facts=[('Technique','Diaphragm wall'),('Scope','D-wall and civil packages')],
  timeline='D-wall order effective October 2025 (ongoing job register).', quality='[To be added.]', safety='[To be added.]', related=['mundra-green-pvc']),
 dict(slug='versace-tower-karol-bagh', title='Versace Tower', owner='Unity Group', place='Karol Bagh, New Delhi', state='Delhi',
  sector='Building', work='Foundation engineering', tech='Bored cast-in-situ piles', status='Completed', img=['versace-tower.jpg'], year='2019–2020',
  overview='Bored piles for a high-rise residential development in central Delhi.', challenge='[To be written.]', scope='463 piles of 1,000 mm.', solution='[To be written.]',
  equip='[To be added]', facts=[('Piles','463'),('Diameter','1,000 mm'),('Depth','12, 21 and 32 m'),('Concrete','11,523 m³'),('Reinforcement','891.67 MT')],
  timeline='4 October 2019 to 23 July 2020.', quality='[To be added.]', safety='[To be added.]', related=['indiabulls-pharmacare-sector-104']),
]

# ---- Added 10 Dec 2026 from the order list supplied by Suntech (contract values deliberately not published) ----
CASES += [
 dict(slug='hcl-it-city-lucknow', title='Phase 2 expansion piling, HCL IT City', owner='HCL IT City Lucknow Pvt Ltd', place='Lucknow, Uttar Pradesh', state='Uttar Pradesh',
  sector='Building', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=[], year='2025–',
  overview='Piling for the phase 2 expansion of the HCL IT City campus in Lucknow.', challenge='[To be written.]', scope='Piling work. [Pile count, diameter and depth to add from the work order.]', solution='[To be written.]',
  equip='[To be added]', facts=[('Start', '25 July 2025'), ('Scope', 'Piling work')],
  timeline='Started 25 July 2025 (order list). [Status and completion date to confirm.]', quality='[To be added.]', safety='[To be added.]',
  related=['indiabulls-nests-sector-104', 'experion-sector-151-noida']),
 dict(slug='dahej-petrochemical-piling', title='Piling for a petrochemical expansion, Dahej', owner='Confidential', place='Dahej, Bharuch, Gujarat', state='Gujarat',
  sector='Chemical', work='Foundation engineering', tech='Bored cast-in-situ piles', status='In progress', img=[], year='2024–',
  overview='Bored cast-in-situ piling with hydraulic rotary rigs for offsite and process units at a petrochemical complex in Dahej.', challenge='[To be written.]',
  scope='Bored cast-in-situ piles, including 600 mm piles up to 22.5 m deep, with ready-mixed concrete.', solution='[To be written.]',
  equip='Hydraulic rotary piling rigs [models to add]', facts=[('Start', '5 September 2024'), ('Piles', '600 mm, up to 22.5 m [other sizes to add]'), ('Owner', 'Confidential (contract restricts disclosure)')],
  timeline='Started 5 September 2024 (order list). In progress.', quality='[To be added.]', safety='[To be added.]',
  related=['deepak-chem-tech-dahej', 'mundra-green-pvc']),
 dict(slug='barauni-hydrogen-nitrogen-plant', title='Civil works for a hydrogen and nitrogen plant, Barauni', owner='Prodair Air Products India Pvt Ltd', place='IOCL Barauni Refinery, Bihar', state='Bihar',
  sector='Refinery', work='Civil works', tech='Civil works', status='In progress', img=[], year='2023–',
  overview='Civil works for the hydrogen and nitrogen plant that Prodair Air Products is building at the IOCL Barauni refinery.', challenge='[To be written.]',
  scope='Civil works. [Quantities to add from the work order.]', solution='[To be written.]', equip='[To be added]',
  facts=[('Start', '20 June 2023'), ('Scope', 'Civil works')],
  timeline='Started 20 June 2023 (order list). [Status to confirm: the project map lists it as ongoing.]', quality='[To be added.]', safety='[To be added.]',
  related=['iocl-barauni-refinery', 'hrrl-pachpadra-barmer']),
 dict(slug='police-bhawan-dial', title='Police Bhawan, DIAL', owner='Larsen & Toubro Ltd (main contractor)', place='New Delhi [location to confirm]', state='Delhi',
  sector='Building', work='Foundation engineering', tech='Bored cast-in-situ piles', status='Completed', img=[], year='2015–',
  overview='Piling for the Police Bhawan building, carried out for Larsen & Toubro.', challenge='[To be written.]', scope='Piling work. [Quantities to add.]', solution='[To be written.]',
  equip='[To be added]', facts=[('Start', '1 December 2015'), ('Scope', 'Piling work')],
  timeline='Started 1 December 2015 (order list). [Completion date to add. Location to confirm: the order list says Lucknow, the project map says Delhi (DIAL).]', quality='[To be added.]', safety='[To be added.]',
  related=['versace-tower-karol-bagh']),
]
_START = {'mundra-green-pvc':'26 February 2024', 'virat-ramayan-mandir':'16 July 2024 [job register says 21 June 2024]', 'iocl-barauni-refinery':'December 2021',
          'indiabulls-pharmacare-sector-104':'2 December 2025', 'tata-projects-nabinagar':'3 December 2025', 'deepak-chem-tech-dahej':'5 February 2026',
          'hrrl-pachpadra-barmer':'13 February 2021', 'versace-tower-karol-bagh':'4 June 2018'}
for _c in CASES:
    if _c['slug'] in _START and not any(k == 'Start' for k, v in _c['facts']):
        _c['facts'] = [('Start', _START[_c['slug']])] + list(_c['facts'])

# ---------------- PROJECT REGISTER (MAP, 99 records) ----------------
def load_register():
    raw = json.load(open('projects_raw.json'))
    case_map = {1:'hrrl-pachpadra-barmer',2:'virat-ramayan-mandir',59:'versace-tower-karol-bagh',69:'mundra-green-pvc',70:'mundra-green-pvc',
                76:'virat-ramayan-mandir',77:'indiabulls-pharmacare-sector-104',78:'indiabulls-pharmacare-sector-104',79:'indiabulls-nests-sector-104',
                80:'indiabulls-nests-sector-104',81:'indiabulls-nests-sector-104',83:'ntpc-gadarwara',84:'tkil-dahej-diaphragm-wall',85:'tkil-dahej-diaphragm-wall',
                86:'tkil-dahej-diaphragm-wall',87:'tata-projects-nabinagar',89:'deepak-chem-tech-dahej',90:'deepak-chem-tech-dahej',91:'indo-asia-copper',
                92:'indo-asia-copper',93:'indo-asia-copper',94:'indo-asia-copper',98:'experion-sector-151-noida',58:'police-bhawan-dial',71:'dahej-petrochemical-piling',73:'dahej-petrochemical-piling',75:'barauni-hydrogen-nitrogen-plant',82:'hcl-it-city-lucknow',
                7:'iocl-barauni-refinery',12:'iocl-barauni-refinery',23:'iocl-barauni-refinery',27:'iocl-barauni-refinery',4:'iocl-barauni-refinery'}
    clean = {71:'Industrial project, Dahej (package 1)',72:None,73:'Industrial project, Dahej (package 2)',74:None,75:'Hydrogen plant, IOCL Barauni (Air Products)',
             82:'HCL IT City, Lucknow',88:'L&T project, Guwahati',95:'HyCO plant, Dahej (Linde)',96:'3 × 800 MW thermal power project, Pirpainti',
             97:'OSAT facility, Noida',99:'UltraTech ICL Chennai cement works'}
    tech_of = lambda p: ('Sand columns (vibro flotation)' if 'sand column' in p['name'].lower() else
                         'Micro piling' if p['scopeGroup']=='Micro Piling' else 'Sheet piling' if p['scopeGroup']=='Sheet Piling' else
                         'Precast elements' if 'precast' in p['name'].lower() else 'Civil works' if p['scopeGroup']=='Civil Works' else
                         'Piling and civil' if p['scopeGroup']=='Piling & Civil' else 'Piling' if p['scopeGroup']=='Piling' else 'Not recorded')
    work_of = lambda t: ('Ground improvement' if 'Sand' in t else 'Civil works' if t in ('Civil works','Precast elements') else
                         'Foundation and civil' if t=='Piling and civil' else 'Foundation engineering' if t!='Not recorded' else 'Not recorded')
    out, seen = [], set()
    for p in raw:
        i = p['id']
        if i in clean and clean[i] is None: continue
        case = case_map.get(i)
        if case and case in seen: continue
        if case: seen.add(case)
        name = clean.get(i, p['name']).replace('  ', ' ').strip()
        name = re.sub(r'\s*–\s*Patna$', '', name)
        t = tech_of(p); w = work_of(t)
        sector = {'Other':'Other','Gas':'Gas and fertiliser'}.get(p['sectorGroup'], p['sectorGroup'])
        out.append(dict(id=i, name=name, place=re.sub(r'\s*\((per source|per project name|place not matched)\)','',p['place'] or 'Not recorded'),
                        state=p['state'] or 'Not recorded', sector=sector, tech=t, work=w,
                        status='Completed' if p['status']=='completed' else 'In progress', lat=p['lat'], lon=p['lon'], case=case,
                        client=p['client']))
    return out

# ---------------- NEWS (NSE filings and press) ----------------
NEWS = [
 dict(slug='h1-fy27-earnings-call', date='2026-11-25', type='Investor update', title='H1 FY27 earnings call transcript published',
  body='Suntech Infra held its H1 FY27 earnings call on 23 November 2026. Managing Director Gaurav Gupta and CFO Gurcharan Singh discussed execution and the order book. The transcript is filed with NSE.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_25112026143941_Transcript_NSE.pdf', srcname='Transcript filed with NSE'),
 dict(slug='h1-fy27-results', date='2026-11-13', type='Press release', title='Unaudited results for the half year ended 30 September 2026',
  body='The Board approved the unaudited financial results for H1 FY27, with the auditor\'s limited review report and a certificate on use of IPO proceeds.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_13112026175644_Financial_Results_NSE_Submission.pdf', srcname='Results filed with NSE'),
 dict(slug='rs-37-crore-piling-order', date='2026-09-24', type='Order win', title='₹37 crore piling order, for completion in nine months',
  body='Suntech Infra secured a domestic piling work order worth about ₹37 crore, to be executed over nine months.',
  src='https://hdfcsky.com/news/suntech-infra-solutions-secures-rs-37-crore-piling-order-shares-flat', srcname='HDFC Sky report'),
 dict(slug='agm-2026-voting-results', date='2026-08-13', type='Investor update', title='17th AGM held on 12 August 2026',
  body='Shareholders voted on the resolutions at the Annual General Meeting held on 12 August 2026. The scrutiniser\'s report and voting results are filed with NSE.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_13082026130053_Scrutinizer_Report_and_Voting_Results.pdf', srcname='Voting results filed with NSE'),
 dict(slug='q1-fy27-business-update', date='2026-07-22', type='Press release', title='Q1 FY27 business update: order book of ₹185.45 crore',
  body='As on 30 June 2026 the order book stood at ₹185.45 crore, with ₹23 crore of new orders in the quarter and a pipeline of more than ₹700 crore.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_22072026164729_Business_Update_NSE.pdf', srcname='Business update filed with NSE'),
 dict(slug='annual-report-2025-26', date='2026-07-20', type='Investor update', title='Annual Report 2025–26 published',
  body='The Annual Report for FY 2025–26 and the notice of the AGM were filed with NSE and are available to shareholders.',
  src='https://nsearchives.nseindia.com/annual_reports/SME_AR_29913_SUNTECH_2025_2026_A_58613329_20072026190953.pdf', srcname='Annual Report on NSE'),
 dict(slug='fy26-audited-results', date='2026-05-14', type='Press release', title='Audited results for FY 2025–26 approved',
  body='The Board approved the audited financial results for the year ended 31 March 2026.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_14052026194617_Outcome_submitted_to_NSE.pdf', srcname='Board meeting outcome filed with NSE'),
 dict(slug='indo-asia-copper-order', date='2026-03-16', type='Order win', title='Work order from Indo Asia Copper Limited',
  body='Indo Asia Copper Limited awarded a work order for its integrated copper smelter and refining plant in Gujarat.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_16032026172800_Work_Order_Indo_Asia.pdf', srcname='Disclosure filed with NSE'),
 dict(slug='deepak-chem-tech-order', date='2026-02-05', type='Order win', title='Order from Deepak Chem Tech for piling at Dahej',
  body='Suntech Infra received an order for piling works at Deepak Chem Tech\'s complex in Dahej, Gujarat.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_05022026142713_Order_Deepak_Chem.pdf', srcname='Disclosure filed with NSE'),
 dict(slug='first-tata-projects-order', date='2025-11-22', type='Order win', title='First piling contract from Tata Projects',
  body='Tata Projects Limited awarded Suntech Infra a piling works contract, the first order between the two companies.',
  src='https://nsearchives.nseindia.com/corporate/SUNTECH_22112025120854_Work_Order_NSE__1_.pdf', srcname='Disclosure filed with NSE'),
 dict(slug='nse-listing', date='2025-07-02', type='Press release', title='Suntech Infra lists on NSE Emerge',
  body='Shares of Suntech Infra Solutions Limited began trading on the NSE SME platform (NSE Emerge) on 2 July 2025, under the symbol SUNTECH.',
  src='https://nsearchives.nseindia.com/content/circulars/CML68882.pdf', srcname='NSE circular'),
]

# ---------------- INVESTOR DOCUMENTS (all NSE-hosted) ----------------
DOCS = [
 # (category, fy, title, date, url)
 ('Annual reports','FY 2025–26','Annual Report 2025–26','2026-07-20','https://nsearchives.nseindia.com/annual_reports/SME_AR_29913_SUNTECH_2025_2026_A_58613329_20072026190953.pdf'),
 ('Annual reports','FY 2024–25','Annual Report 2024–25','2025-09-06','https://archives.nseindia.com/annual_reports/SME_AR_28769_SUNTECH_2024_2025_A_2426588_06092025164503.pdf'),
 ('Financial results','FY 2026–27','Unaudited results, half year ended 30 Sep 2026','2026-11-13','https://nsearchives.nseindia.com/corporate/SUNTECH_13112026175644_Financial_Results_NSE_Submission.pdf'),
 ('Financial results','FY 2025–26','Revised audited results, year ended 31 Mar 2026','2026-07-16','https://nsearchives.nseindia.com/corporate/SUNTECH_16072026153632_Reply_with_Financial_Results_NSE.pdf'),
 ('Financial results','FY 2025–26','Audited results, year ended 31 Mar 2026','2026-05-14','https://nsearchives.nseindia.com/corporate/SUNTECH_14052026194617_Outcome_submitted_to_NSE.pdf'),
 ('Financial results','FY 2025–26','Revised results, half year ended 30 Sep 2025','2026-01-19','https://nsearchives.nseindia.com/corporate/SUNTECH_19012026162848_Revised_Financial_Results_along_with_clarification_letter.pdf'),
 ('Financial results','FY 2024–25','Audited results, year ended 31 Mar 2025','2025-07-21','https://nsearchives.nseindia.com/corporate/SUNTECH_21072025192837_Outcome_of_Board_Meeting_Suntech.pdf'),
 ('Presentations and calls','FY 2026–27','H1 FY27 earnings call transcript','2026-11-25','https://nsearchives.nseindia.com/corporate/SUNTECH_25112026143941_Transcript_NSE.pdf'),
 ('Presentations and calls','FY 2025–26','H2 FY26 earnings call transcript','2026-05-23','https://nsearchives.nseindia.com/corporate/SUNTECH_23052026142335_Earning_Call_Transcript_NSE_Submission.pdf'),
 ('Presentations and calls','FY 2025–26','H2 FY26 earnings call audio link','2026-05-22','https://nsearchives.nseindia.com/corporate/SUNTECH_22052026142336_Earning_Call_Audio_NSE.pdf'),
 ('Presentations and calls','FY 2025–26','H2 and FY26 investor presentation','2026-05-21','https://nsearchives.nseindia.com/corporate/SUNTECH_21052026114102_Presentation___NSE.pdf'),
 ('Announcements','FY 2026–27','Work order received','2026-08-04','https://nsearchives.nseindia.com/corporate/SUNTECH_04082026142917_Work_Order.pdf'),
 ('Announcements','FY 2026–27','Q1 FY27 business update','2026-07-22','https://nsearchives.nseindia.com/corporate/SUNTECH_22072026164729_Business_Update_NSE.pdf'),
 ('Announcements','FY 2025–26','Work order: Indo Asia Copper','2026-03-16','https://nsearchives.nseindia.com/corporate/SUNTECH_16032026172800_Work_Order_Indo_Asia.pdf'),
 ('Announcements','FY 2025–26','Order: Deepak Chem Tech','2026-02-05','https://nsearchives.nseindia.com/corporate/SUNTECH_05022026142713_Order_Deepak_Chem.pdf'),
 ('Announcements','FY 2025–26','Civil work order','2026-01-08','https://nsearchives.nseindia.com/corporate/SUNTECH_08012026160159_Civil_work_order_NSE.pdf'),
 ('Announcements','FY 2025–26','Work order: The India Cements (piling, ₹8.10 crore)','2025-11-24','https://nsearchives.nseindia.com/corporate/SUNTECH_24112025173113_Work_Order.pdf'),
 ('Announcements','FY 2025–26','Work order: Tata Projects','2025-11-22','https://nsearchives.nseindia.com/corporate/SUNTECH_22112025120854_Work_Order_NSE__1_.pdf'),
 ('Announcements','FY 2025–26','Purchase orders for business expansion','2025-08-05','https://nsearchives.nseindia.com/corporate/SUNTECH_05082025154815_Purchase_Order.pdf'),
 ('Governance','FY 2026–27','Scrutiniser report and AGM voting results','2026-08-13','https://nsearchives.nseindia.com/corporate/SUNTECH_13082026130053_Scrutinizer_Report_and_Voting_Results.pdf'),
 ('Governance','FY 2026–27','Notice of the 17th AGM','2026-07-20','https://nsearchives.nseindia.com/corporate/SUNTECH_20072026185447_Notice_of_AGM_NSE_Submission.pdf'),
 ('Governance','FY 2026–27','Board meeting outcome: appointment of statutory auditors','2026-07-15','https://nsearchives.nseindia.com/corporate/SUNTECH_15072026175120_Outcome_of_BM.pdf'),
]

LEADERS = [('Gaurav Gupta','Chairman and Managing Director','DIN 00548898'),('Gurcharan Singh','Chief Financial Officer',''),
           ('Shravan Jha','Operations Director',''),('Kunal Agor','Director, Business Development and Strategy',''),('Manya Gupta','Marketing Head',''),
           ('Neeraj Sethi','Senior Advisor, former Director, EIL',''),('Sanjay Jain','Senior Advisor, former Director, EIL',''),
           ('Bhawna Kapoor','Company Secretary and Compliance Officer','Membership F12408')]

# Keller-style long-form project stories. Facts from work orders and the company profile;
# [bracketed] text is filled from the PM / RCM interview before publishing.
ARTICLES = {
 'indiabulls-nests-sector-104': dict(
  headline='Proving the pile before four towers rise in Gurugram',
  standfirst='For Indiabulls Nests, Suntech Infra built and load-tested a 1,200 mm trial pile, then began a 417-pile bored foundation for Towers A to D.',
  meta='Suntech Infra built and load-tested a 1,200 mm trial pile, then began a 417-pile bored foundation for four residential towers at Sector 104, Gurugram.',
  solutions=['Foundations for high-rise loads', 'Pile load testing'],
  techniques=[('Bored cast-in-situ piles', 'expertise/foundation-engineering/'), ('Static load testing', 'expertise/foundation-engineering/'), ('Pile integrity testing', 'expertise/foundation-engineering/')],
  sections=[
   ('Two orders, one foundation', [
     'Indiabulls Nests is building four residential towers, A to D, on its SP3 site at Sector 104, Gurugram. Suntech Infra was appointed for the foundation piling in two stages. In March 2026 the developer ordered a trial pile and load test to confirm the pile design. In July 2026 it ordered the production piling: boring, reinforcement cages, concreting, pile head chipping, integrity tests and routine load tests.',
     'The main pile design came from the developer\'s structural consultant. Suntech was responsible for designing the reaction piles and the test method.']),
   ('Testing the design first', [
     'A 1,200 mm trial pile was bored 31 m deep, with four 30 m reaction piles around it to carry the test frame. The piles were bored with hydraulic rotary rigs rated at a minimum of 130 kN·m torque, using bentonite or polymer support fluid, and concreted by tremie. The trial pile used 171 m³ of concrete and 21 tonnes of Fe 550 reinforcement.',
     'The static load test followed IS 2911. The pile is designed for a safe working load of 468 tonnes and was loaded to [confirm: up to 1,200 tonnes], about two and a half times that load, to check capacity and settlement before production piling began.',
     '[From the interview: what the bore logs showed at 31 m, how the reaction frame was set up, how long the test ran, and what the result meant for the production design.]']),
   ('Production piling for Towers A to D', [
     'The foundation for the four towers calls for 417 piles of 1,000 mm diameter: 412 to 35 m and 5 to 30 m. The planned quantities are about 12,577 m³ of M40 concrete and 1,031 tonnes of reinforcement. Suntech has deployed three piling rigs and three service cranes.',
     '[From the interview: the ground conditions across the site, the sequence across the four towers, the best week\'s output, and one problem the team solved.]']),
   ('Checked at every stage', [
     'The scope includes 90 low-strain pile integrity tests and further static load tests on working piles, with materials tested at an NABL-accredited laboratory.',
     '[From the QA register: number of tests completed and results. From the HSE team: any verified safety figures for the site.]']),
   ('Next door to a completed site', [
     'The site sits beside Indiabulls Pharmacare\'s SP2 development, where Suntech completed 450 bored piles of 1,000 mm for three towers in five months. [Confirm with the RCM whether the team, rigs or lessons from SP2 carried over to SP3.]']),
  ],
  quotes=[('[Quote from the project manager, approved in writing]', '[Name], Project Manager, Suntech Infra'),
          ('[Quote from the regional construction manager, approved in writing]', '[Name], Regional Construction Manager, Suntech Infra')],
  facts=[('Owner', 'Indiabulls Nests Limited [name subject to written approval]'), ('Suntech business', 'Foundation engineering'),
         ('Pile design', 'Developer\'s structural consultant (main piles); Suntech (reaction piles and test method)'),
         ('Trial pile', '1,200 mm × 31 m, with 4 reaction piles of 30 m'), ('Production piles', '417 × 1,000 mm (412 at 35 m, 5 at 30 m)'),
         ('Concrete', 'M40, about 12,577 m³ (planned)'), ('Reinforcement', 'About 1,031 t (planned)'),
         ('Testing', 'Static load tests to IS 2911; 90 low-strain integrity tests'), ('Equipment', '3 piling rigs, 3 cranes [models to add]'),
         ('Period', 'Trial pile from April 2026; production piling from July 2026'), ('Status', 'In progress')],
  published='2026-12-10', draft=True),
}

# Social profiles: config/company.json -> social (url null shows a 'link to add' placeholder).
SOCIAL = [(x['name'], x['url']) for x in COMPANY['social']]
