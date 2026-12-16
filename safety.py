# Safety management system: one page per element, under how-we-work/safety/<slug>/
# Content basis: research report "Construction safety subpage standards" (12 Dec 2026).
# Only verified references are cited. Suntech-specific facts are placeholders (TODO) until the HSE team confirms them.
from build import *

TODO = lambda s: f'<span class="todo">[{s}]</span>'

PRS_RULES = 'https://prsindia.org/files/bills_acts/bills_parliament/2026/Occupational_Safety_Rules,%202026.pdf'
PRS_CODE = 'https://prsindia.org/files/bills_acts/bills_parliament/2020/Occupational%20Safety,%20Health%20And%20Working%20Conditions%20Code,%202020.pdf'
R = {
 'code': ('Occupational Safety, Health and Working Conditions Code, 2020', PRS_CODE),
 'rules': ('OSH (Central) Rules, 2026 (G.S.R. 345(E), 8 May 2026)', PRS_RULES),
 'rules-sum': ('OSH (Central) Rules, 2026: summary of key provisions (PRS)', 'https://prsindia.org/billtrack/the-occupational-safety-health-and-working-conditions-central-rules-2026'),
 'rules-scc': ('OSH (Central) Rules, 2026: key highlights (SCC Online)', 'https://www.scconline.com/blog/post/2026/05/13/osh-central-rules-2026-key-highlights-and-compliance-guide/'),
 'iso45001': ('ISO 45001:2018, Occupational health and safety management systems', 'https://www.iso.org/standard/63787.html'),
 'is45001': ('IS/ISO 45001:2018 (BIS adoption, identical)', 'https://www.services.bis.gov.in/php/BIS_2.0/bisconnect/knowyourstandards/Indian_standards/isdetails/MjMxODI='),
 'is14489': ('IS 14489:2018, Occupational health and safety audit: code of practice', 'https://www.services.bis.gov.in/php/BIS_2.0/bisconnect/knowyourstandards/Indian_standards/isdetails/NjM5NA=='),
 'is3786': ('IS 3786:1983, Computation of frequency and severity rates for industrial injuries', 'https://law.resource.org/pub/in/bis/S02/is.3786.1983.pdf'),
 'is5121': ('IS 5121:1969, Safety code for piling and other deep foundations', 'https://archive.org/stream/gov.in.is.5121.1969/is.5121.1969_djvu.txt'),
 'is15656': ('IS 15656:2006, Hazard identification and risk analysis: code of practice', 'https://law.resource.org/pub/in/bis/S02/is.15656.2006.pdf'),
 'is17893': ('IS 17893:2023, Work permit system: code of practice', 'https://www.services.bis.gov.in/php/BIS_2.0/bisconnect/knowyourstandards/Indian_standards/isdetails/MjkwMDM='),
 'is13367': ('IS 13367 (Part 1):1992, Safe use of cranes: code of practice, general', 'https://law.resource.org/pub/in/bis/S08/is.13367.1.1992.pdf'),
 'is3521': ('IS 3521:1999, Industrial safety belts and harnesses', 'https://law.resource.org/pub/in/bis/S02/is.3521.1999.pdf'),
 'is15809': ('IS 15809:2017, High visibility warning clothes (BIS certification)', 'https://services.bis.gov.in/tmp/PMrev2-15809_19032019.pdf'),
 'qco-foot': ('PPE Footwear (Quality Control) Order, 2020, S.O. 3857(E)', 'https://www.intertek.com/consumer/insight-bulletins/india-2020-footwear-quality-control-orders-approved'),
 'fire': ('BIS standards on fire extinguishers (IS 2190, IS 15683, IS 16018) and the 2023 Quality Control Order', 'https://www.services.bis.gov.in/php/BIS_2.0/BISBlog/standards-on-fire-extinguishers/'),
 'oisd192': ('OISD-GDN-192, Safety practices during construction (2nd edition, April 2016)', 'https://www.tenderfiles.com/tenderdocuments/92022/22/f615329f-00ad-4142-87cd-c0bfa19bb7dd?FileName=SafetyInstructionasperOISD.pdf'),
 'ntpc': ('NTPC Safety Rules (contractor sites)', 'https://ntpctender.ntpc.co.in/Heading/NTPC_Safety_Rules.pdf'),
 'osha3071': ('OSHA 3071, Job hazard analysis', 'https://www.osha.gov/sites/default/files/publications/osha3071.pdf'),
 'osha1412': ('OSHA 29 CFR 1926.1412, Crane inspections (US comparison)', 'https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.1412'),
 'osha603': ('OSHA 29 CFR 1926.603, Pile driving equipment (US comparison)', 'https://www.osha.gov/index%2Ephp/laws-regs/regulations/standardnumber/1926/1926.603'),
 'hsg250': ('UK HSE HSG250, Guidance on permit-to-work systems', 'https://hse.gov.uk/Pubns/books/hsg250.htm'),
 'hse-induct': ('UK HSE, Site rules and induction', 'https://www.hse.gov.uk/construction/safetytopics/site-rules-induction.htm'),
 'hse-tbt': ('UK HSE, Toolbox talks', 'https://www.hse.gov.uk/Construction/resources/toolboxtalks.htm'),
 'fps': ('Federation of Piling Specialists, Working platforms', 'https://www.fps.org.uk/position-papers/working-platforms/'),
 'en16228': ('EN 16228 series, Drilling and foundation equipment: safety (BSI)', 'https://knowledge.bsigroup.com/products/drilling-and-foundation-equipment-safety-foundation-equipment'),
 'ilo': ('ILO World Day for Safety and Health at Work, 28 April', 'https://www.ilo.org/safeday'),
 'heat': ('Ministry of Labour heatwave advisory for workers, 28 April 2026', 'https://www.newsonair.gov.in/government-issues-nationwide-heatwave-advisory-to-safeguard-workers-from-rising-temperatures/'),
}

# slug, name, card text (on the Safety page), definition, what it involves on a piling site, on our sites (placeholders), references [(key, what it requires)]
SAFETY = [
 dict(slug='hse-policy-and-manual', name='HSE policy and manual',
  card='Our signed OH&amp;S Policy and 53-section HSE manual apply on every project, led by our Chairman and Managing Director.',
  lede='The HSE policy is a short, signed statement of what the company commits to on health, safety and the environment. The HSE manual turns those commitments into responsibilities, procedures and records.',
  involves=[('A signed, dated policy on display','At the site office and welfare areas, in Hindi or English and the language most workers understand.'),
   ('Duties at every level','From the managing director and project manager to the rig operator, rigger, banksman and subcontractor.'),
   ('A project HSE plan for each contract','Prepared to the client’s HSE specification for refinery, power or building work: targets, responsibilities, applicable rules, drills and permits.'),
   ('Revision when things change','A new rig type or method, a serious incident, a new client specification or a change in law triggers a review.'),
   ('Controlled documents','Every procedure and form carries a revision number, date and approver.')],
  ours=['Policy title, signatory, date and revision; whether it can be published in full','HSE manual title and revision; corporate or per project','Whether a project HSE plan is prepared for each client specification','Any ISO 45001 certificate: number, certifying body, scope and validity (if none, the site will not imply certification)'],
  refs=[('code','Section 6(1)(a): the employer keeps the workplace free from hazards that cause or are likely to cause injury or occupational disease. Section 23: the employer is responsible for health, safety and working conditions. Section 33: registers and records.'),
   ('iso45001','Requirements for an OH&S management system built on Plan–Do–Check–Act, starting from leadership commitment and a documented policy. Current edition 2018, with Amendment 1:2024.'),
   ('is45001','The Indian Standard adoption of ISO 45001, identical to the international text.')]),
 dict(slug='safety-management-system', name='Safety management system',
  card='Standardised practices across all projects, statistics records and reporting systems, with SOP monitoring.',
  lede='A safety management system is the cycle that puts the policy into practice: identify hazards, set controls, check performance and improve.',
  involves=[('Hazard registers and task analyses','A site hazard register feeds job safety analyses for rig, lifting and concreting work, which in turn feed method statements, lift plans and permits.'),
   ('A legal register','The OSH Code, central or state rules, and each client’s HSE specification.'),
   ('Worker consultation','A site safety committee, toolbox talks and a clear way for anyone to stop unsafe work.'),
   ('Control of subcontractors','Subcontractors and rented-equipment crews work to the same rules and checks.'),
   ('Checking and review','Inspections and audits, and a management review of incident trends and leading indicators.'),
   ('Statutory roles','Qualified safety officers on construction sites with 250 or more workers, and a safety committee where the rules require one.')],
  ours=['Head of HSE and reporting line to the Managing Director and Board','Whether each site has a safety committee and how often it meets','Internal audit programme and management review frequency','Prequalification of subcontractors and rental crews'],
  refs=[('code','Section 22: the government may require a safety committee; safety officers are required in building or construction work employing 250 or more workers.'),
   ('rules-sum','Safety committees in establishments with 500 or more workers, with employer and worker members; the employer acts on recommendations within 15 days.'),
   ('rules','Rule 19: duties of safety officers, including campaigns, competitions and training programmes.'),
   ('iso45001','Leadership, worker participation, hazard identification and risk assessment, legal compliance, emergency planning, incident investigation and continual improvement.'),
   ('is14489','The Indian code of practice for occupational health and safety audits.')]),
 dict(slug='site-inductions', name='Site inductions',
  card='Every worker, visitor and subcontractor is inducted on site hazards, rules, PPE and emergency arrangements before starting work.',
  lede='A site induction is the mandatory, site-specific briefing every person receives before starting work, with a shorter version for visitors. It covers site rules, the main hazards and controls, emergencies, welfare, PPE and how to report.',
  involves=[('No induction, no work','A record is kept for every person, and the induction is given in the workers’ languages.'),
   ('Piling hazards explained','Rig exclusion zones and swing radius, rotating kelly bar and auger, open bores, spoil handling, cage lifting, tremie concreting, and buried and overhead services.'),
   ('Emergency arrangements','Alarm, assembly point, evacuation routes, first-aid locations and emergency numbers.'),
   ('Safe routes','Pedestrian and vehicle routes around rigs, cranes and truck mixers.'),
   ('Two layers on plant sites','On refinery and power-plant sites the client’s gate-pass and plant induction comes first, then the contractor’s site induction, including how permits work.')],
  ours=['Who delivers inductions, how long they take and in which languages','Material used (pictorial, video) and how understanding is checked','Induction card or helmet sticker; visitor induction','Whether the Safety Park shown in our site photos is the induction venue'],
  refs=[('iso45001','Workers are made aware of the policy, the hazards and risks relevant to them, the consequences of not following the system, and their right to remove themselves from imminent and serious danger.'),
   ('rules','Rule 73: notices displayed in English or Hindi and the local language.'),
   ('hse-induct','Every worker gets a site-specific induction flagging the particular risks and their controls; visitors get an induction scaled to their visit (UK reference).')]),
 dict(slug='safety-training-programmes', name='Safety training programmes',
  card='Training and development sessions on site; see training and practices below.',
  lede='Safety training gives every worker, supervisor and specialist the skills to do the job safely, from general awareness to task-specific and certified competence, with refreshers.',
  involves=[('A tiered programme','Induction, then in-house training based on a training-needs analysis, task-specific modules, refreshers and external specialist courses.'),
   ('Piling modules','Rig operation and signalling, rigging and tandem cage lifts, work near open bores, hot work, excavation and confined spaces, first aid, fire-fighting and the client’s permit system.'),
   ('Authorised operators only','Crane and rig operators and riggers are trained and authorised; a trained rigger is present for lifts on refinery sites.'),
   ('First aid across the workforce','At least a third of workers trained in first aid, refreshed every three years.'),
   ('Seasonal training','Recognising and preventing heat stress before summer work.'),
   ('Records and review','Training records are kept and reviewed; delivery mixes classroom, field coaching and peer learning.')],
  ours=['Trainers (in-house or external)','Certification scheme for rig and crane operators','Training-record system and any training hours approved for publication'],
  refs=[('rules','Rule 19(j): safety officers design and run training programmes. Rule 54(iv): at least 33% of workers trained in first aid, refreshed every three years. Rule 31: heat-stress training.'),
   ('oisd192','Clause 6.9.1: only trained operators and riggers, with a trained rigger present during lifting. Clause 5.1.2: training on the limitations of PPE.'),
   ('iso45001','Competence and awareness requirements for everyone working under the organisation’s control.')]),
 dict(slug='awareness-programmes', name='Awareness programmes',
  card='Safety posters, yearly hazard-communication refreshers, signage at every work front and monthly safety awards.',
  lede='Awareness programmes keep safety visible between formal training: campaigns, safety weeks, posters and display boards, competitions and recognition.',
  involves=[('National Safety Day and Week','Activities around 4 March: pledges, poster and slogan contests, drills and workshops.'),
   ('Campaigns from real site data','Themes picked from site incident and near-miss trends, for example dropped objects from the mast or hand injuries during cage handling.'),
   ('Bilingual boards and announcements','Display boards, posters and announcements at the gate, the rig area and welfare areas.'),
   ('Recognition','Recognising safe behaviour and the reporting of near misses and hazards.'),
   ('Regular focus campaigns','Monthly or quarterly themes run by the safety officer.')],
  ours=['Which observances we run (National Safety Week, World Day for Safety and Health at Work, Road Safety)','Recognition schemes, such as a safe worker of the month','Display board languages','Photographs we can publish as evidence'],
  refs=[('rules','Rule 19(i): safety officers organise campaigns, competitions, contests and other activities. Rule 73: notices in English or Hindi and the local language.'),
   ('ilo','The ILO’s annual World Day for Safety and Health at Work.'),
   ('iso45001','Awareness and communication requirements for workers and contractors.')]),
 dict(slug='toolbox-talks', name='Toolbox talks',
  card='A 10 to 15 minute talk at the work front every day before the shift, on that site’s hazards and controls.',
  lede='A toolbox talk is a short briefing at the work front, led by the supervisor, on one safety topic tied to the day’s work.',
  involves=[('At the rig, before the shift','Led by the supervisor or foreman where the work will happen.'),
   ('Topics from the day’s work','Taken from the day’s job safety analysis or permit: cage lifting, the tremie pour, lowering the mast, slurry handling.'),
   ('Recent, local lessons','A near miss or observation from this site, not an unrelated story from elsewhere.'),
   ('Two-way','The crew asks questions and raises concerns; the crew is re-briefed if the task or conditions change.'),
   ('Recorded','Date, time, topic and attendees on a sign-off sheet, with catch-up for anyone absent.')],
  ours=['Frequency (daily or each shift) and who leads','Where topics come from','Sign-off sheets and how long they are kept','Languages used'],
  refs=[('hse-tbt','A toolbox talk is a short presentation to the workforce on a single aspect of health and safety (UK reference with ready-made talks).'),
   ('iso45001','Worker participation and awareness requirements.')]),
 dict(slug='standard-operating-procedures', name='Standard operating procedures',
  card='Six written SOPs, for piling, lifting, work at height, hot work, excavation and rig moves, applied on every site.',
  lede='A standard operating procedure, or method statement, is the approved step-by-step way to do a recurring task safely: who does what, in what order, with which checks, hold points and equipment.',
  involves=[('Procedures for each piling activity','Rig mobilisation and working-platform acceptance, boring with bentonite or polymer, cage fabrication and lifting, tremie concreting, protecting and backfilling open bores, driven and vibro piling, micro piling, diaphragm-wall grabs, crane lifts, and work near overhead lines and buried services.'),
   ('A standard template','Scope, references, roles, prerequisites (JSA, permits, platform check, services clearance, equipment certificates), steps with hold points, hazards and controls, PPE, emergency actions, records and revision.'),
   ('Competent supervision','A competent foreman in charge of all piling operations.'),
   ('Open bores and access','Unattended bores covered or fenced; ladder access to rig platforms; piles slung so they cannot swing, controlled with a tag line.'),
   ('Services and platforms','Clearance from overhead lines; live buried cables located before work; the working platform treated as a critical control.')],
  ours=['List of written SOPs and method statements, numbering and approval','Working-platform acceptance practice','How underground services are cleared (permit, cable locator, trial pits)','Overhead-line clearance practice'],
  refs=[('is5121','A competent foreman in charge; at least 100 lux for night work; live underground cables located first; no pile driver near electric conductors; ladder access; piling equipment inspected by a competent engineer at least every three months; unattended holes covered or fenced.'),
   ('oisd192','Construction safety practices that refinery owners apply to contractors, including lifting and reinforcement work.'),
   ('fps','Working platforms must be designed, properly constructed, regularly inspected and maintained; about a third of dangerous occurrences reported by FPS members relate to platforms (UK reference).'),
   ('en16228','The European safety standards that piling-rig manufacturers design to.'),
   ('osha603','Pile driving equipment requirements.')]),
 dict(slug='job-safety-analysis', name='Job safety analysis',
  card='A job safety analysis before every task, rating risks on a 5 × 5 matrix and setting controls in order.',
  lede='A job safety analysis breaks a task into steps, identifies what could go wrong at each step, and sets the controls before work starts. The site hazard register (HIRA) is the wider list it draws from.',
  involves=[('One for each activity','Boring, cage lifting, concreting, casing handling, slurry handling, raising and lowering the mast, and before any non-routine task.'),
   ('Hazards step by step','Rig stability, entanglement with the kelly or auger, open bores, two-crane lifts, tremie pipe joints, reversing truck mixers, slurry contact, service strikes, noise and vibration, hot work, night lighting.'),
   ('Rated and controlled','Risk rated by likelihood and severity; controls chosen in order: eliminate, substitute, engineer, organise, then PPE; residual risk recorded.'),
   ('Made with the crew','Prepared with the crew, approved by the supervisor or engineer, signed by everyone doing the work.'),
   ('Stop and update','Work stops and the analysis is revised if conditions or scope change.')],
  ours=['JSA and HIRA format and risk matrix','Who prepares, approves and reviews','Daily pre-task check used on site','What triggers a review'],
  refs=[('is15656','The Indian code of practice for hazard identification and risk analysis (written mainly for process plants).'),
   ('osha3071','Involve employees, review incident history, list the steps, identify hazards at each step, set controls (engineering, then administrative, then PPE) and review periodically.'),
   ('iso45001','Hazard identification and risk assessment, with workers taking part.')]),
 dict(slug='permit-to-work', name='Permit to work (PTW) System',
  card='Permits for hot work, excavation and confined spaces, gas testing before hot work, and positive isolation.',
  lede='A permit to work is a written authorisation for high-risk or non-routine work. It confirms that hazards are isolated, the area is tested and controls are in place before work starts, and that the area is handed back safely afterwards.',
  involves=[('Permit receiver on plant sites','On refinery and power-plant sites the owner issues permits and the piling contractor normally receives them.'),
   ('Permits piling work needs','Hot work (cage welding, gas cutting), excavation (every bore in a running plant), work at height (the rig mast), confined space, electrical isolation and lockout, heavy lifts, and vehicle entry into hazardous areas.'),
   ('The permit lifecycle','Request; joint site inspection with the JSA attached; isolation and lockout; gas test by an authorised tester; issue and countersignature; permit displayed at the workplace; crew briefing; revalidation; suspension if conditions change; closure and handback.'),
   ('Personal locks','Each person applies their own lock; no one relies on someone else’s.')],
  ours=['Our role as permit receiver at each client site and the permits we routinely take','Whether we run our own permit system on non-plant sites','Gas testers and detectors (ours or the client’s)','Lockout and tagout practice'],
  refs=[('is17893','The Indian code of practice for work permit systems.'),
   ('oisd192','Construction safety practices on oil and gas sites, applied by refinery owners alongside their work permit procedures.'),
   ('hsg250','How permit-to-work systems should be designed and run in petroleum, chemical and allied industries (UK reference).')]),
 dict(slug='equipment-inspections', name='Equipment inspections',
  card='Third-party certified cranes and lifting gear, daily pre-start checks and out-of-service tagging.',
  lede='Equipment inspection is the layered set of checks that keeps rigs, cranes, lifting gear and access equipment safe, from the operator’s pre-use check to periodic inspection and independent thorough examination.',
  involves=[('Pre-shift checks by the operator','Rig: mast, kelly bar, ropes, hydraulics, tracks, safety devices. Crane: hook and latch, rope, load-moment indicator. Man lift: controls and emergency lowering. Boom placer: outriggers, pipes and couplings.'),
   ('Periodic inspection','Documented inspection by a competent plant engineer; IS 5121 sets no more than three months for piling equipment.'),
   ('Thorough examination of lifting equipment','Cranes and lifting gear examined at least every 12 months and load-tested at least every 5 years: the long-standing statutory benchmark and a usual client requirement.'),
   ('Certificates on site','Valid third-party certificates and safe working load marked on cranes and tackle, with copies at the site office.'),
   ('Out of service means out of service','Defective equipment is tagged or locked out until repaired and re-inspected.'),
   ('Authorised operators','Trained, authorised operators aged 18 or over; riggers and signallers clearly identified.')],
  ours=['Inspection frequencies and checklists for each machine type','Third-party inspection agency','Operator licensing scheme','Tagging system for defective equipment'],
  refs=[('is5121','Clause 3.6: piling equipment inspected by a competent engineer at intervals of not more than three months, with records kept on site.'),
   ('is13367','The Indian code of practice for the safe use of cranes.'),
   ('oisd192','Clause 6.9.1: lifting equipment examined by a competent person, certificates checked before use, safe working load marked, trained operators and riggers, booms kept more than 3 m from overhead lines.'),
   ('ntpc','Valid certificates or thorough-examination records; operator inspection before use; rigging inspected before each shift.'),
   ('osha1412','Inspections each shift, monthly and annually; equipment with a hazardous deficiency is taken out of service.')]),
 dict(slug='ppe-standards', name='PPE standards',
  card='Helmet, safety shoes, coverall and eye protection as standard, task-specific PPE and colour-coded helmets.',
  lede='Personal protective equipment is the last line of defence. It is worn alongside engineering and procedural controls, never instead of them.',
  involves=[('Baseline for everyone','Helmet, safety shoes and a high-visibility jacket.'),
   ('Rig crew','Hearing protection near rigs and vibro hammers, gloves and eye protection; banksmen and signallers in a distinct colour.'),
   ('Cage work and concreting','Cut-resistant gloves, chin-strap helmet and goggles, and a harness at height on the cage; waterproof boots for tremie concreting.'),
   ('Welding and refinery work','Fire-retardant clothing, welding shield and leather gloves; gas monitors and FR clothing where the client requires them.'),
   ('Work at height','A full-body harness clipped to the basket anchor on man lifts and boom placers.'),
   ('Certified and recorded','BIS-certified where a Quality Control Order applies; issue, inspection and replacement recorded.')],
  ours=['PPE matrix by role','BIS-certified purchasing policy','Issue, inspection and replacement policy, including harness checks','Colour coding of helmets or vests by role'],
  refs=[('qco-foot','BIS certification is mandatory for safety, protective and occupational footwear to IS 15298 Parts 2, 3 and 4.'),
   ('is15809','High-visibility warning clothing, under BIS certification.'),
   ('is3521','Industrial safety belts and harnesses.'),
   ('oisd192','Clauses 5.1.2, 6.3.3 and 6.5.1: PPE for construction, reinforcement and welding work, including fire-retardant clothing for welders.'),
   ('ntpc','Helmet, safety shoes and reflective jacket mandatory; all PPE to ISI standards with valid test certificates.')]),
 dict(slug='health-monitoring', name='Health monitoring',
  card='Fitness for duty, zero tolerance on drugs and alcohol, heat-stress controls and fatigue monitoring.',
  lede='Health monitoring checks that people are fit for their jobs and catches early signs of work-related ill health. It covers medicals, exposure to noise, dust and heat, and confidential records.',
  involves=[('Annual medicals','A free annual medical for construction workers aged 40 and over, with the certificate given to the worker and the employer.'),
   ('Fitness for critical roles','Checks before employment and periodically for crane and rig operators and people working at height, typically vision, hearing and blood pressure.'),
   ('Noise and vibration','Hearing protection and hearing tests where exposure is high around impact and vibro piling; attention to whole-body vibration for rig operators.'),
   ('Dust','Cement dust and silica from spoil and pile-head chipping kept as low as reasonably practicable.'),
   ('Heat','Water, shade, work–rest cycles and acclimatisation for summer work.'),
   ('Fitness for duty','Rules on fatigue and impairment; notification of occupational disease; records kept confidential.')],
  ours=['Pre-employment tests and periodic examination frequency','Tests for operators (vision, hearing)','Partner hospitals and clinics','Heat-season measures','Fitness-for-duty and drug and alcohol policy'],
  refs=[('rules','Rule 5: free annual medical examination for building and construction workers aged 40 and over, certified in Form VIII. Rule 31: heat-stress measures and work–rest cycles in shade. Rule 32: dust kept as low as reasonably practicable.'),
   ('code','Section 12: notice of certain occupational diseases.'),
   ('heat','Drinking water, rest areas, cooling and health check-ups for workers during heatwaves, with construction workers a priority group.')]),
 dict(slug='emergency-response', name='Emergency response',
  card='A site emergency team, rescue plans for piling scenarios and exercises at every operating site.',
  lede='Emergency response is the planned and rehearsed set of actions for when something goes wrong: raising the alarm, rescue, first aid, evacuation, getting casualties to hospital, and learning from drills and real events.',
  involves=[('Piling scenarios planned for','Rig or crane overturning, a person falling into an open bore, bore or trench collapse, a person stranded at height on the mast, hydraulic oil fire, contact with overhead lines or buried services, heat stroke, and gas alarms on refinery sites.'),
   ('Joined up with the client','Alarms, muster points and permit suspension integrated with the owner’s emergency plan on refinery and power-plant sites.'),
   ('Drills','Mock drills every quarter, reviewed for corrective actions.'),
   ('First aid and transport','First-aid boxes, trained first-aiders, transport to hospital, preferably by ambulance; a medical room with a doctor and nurse on sites above 500 workers.'),
   ('Information on display','Emergency contacts, a site map with assembly points, and a head count after evacuation.'),
   ('Fire equipment','BIS-marked extinguishers suited to the fire class, inspected and maintained.')],
  ours=['Drill frequency and types','First-aiders per site','Ambulance and hospital arrangements at each site','How we integrate with each client’s emergency plan'],
  refs=[('rules','Rule 54: first-aid boxes, at least 33% of workers trained in first aid and transport preferably by ambulance. Rule 55: ambulance room where more than 500 workers are employed. Rule 59: mock drills every quarter on building and construction sites.'),
   ('code','Section 11: notice of dangerous occurrences.'),
   ('iso45001','Plan the response including first aid, train people, test and exercise the plan periodically, and revise it after tests and real events.'),
   ('fire','Selection, installation and maintenance of fire extinguishers, and the mandatory BIS mark.')]),
 dict(slug='incident-reporting-and-prevention', name='Incident reporting and prevention',
  card='Every incident and near miss reported, investigated for root cause and closed out with corrective action.',
  lede='Incident reporting and prevention is how every injury, near miss and dangerous occurrence is captured, notified on time, investigated without blame, and closed out so it does not happen again.',
  involves=[('Report everything','Injuries, first-aid cases, near misses, unsafe acts and conditions, dangerous occurrences, damage and spills.'),
   ('Notify on time','Deaths, serious injuries and dangerous occurrences notified within the legal time limits, the client told immediately, and the scene left undisturbed.'),
   ('Piling dangerous occurrences','Rig or crane overturning, wire-rope failure, bore or excavation collapse, objects falling from the mast or kelly.'),
   ('Investigate for causes, not blame','Supervisor-level review for minor events; a committee with independent root-cause analysis for serious ones, looking at planning, fatigue and equipment as well as behaviour.'),
   ('Close the loop','Corrective actions tracked to closure and lessons shared across sites.'),
   ('Measure both ways','Lagging indicators, such as lost-time injury frequency per million hours, with the base stated; leading indicators such as near-miss reports, inspections and leadership site visits.')],
  ours=['Reporting tool (near-miss card or app) and internal timelines','Investigation tiers and root-cause method','How lessons are shared; stop-work authority','Indicators tracked and any figures approved for publication, with period and hours base'],
  refs=[('code','Section 10: notice of accidents causing death or injury that keeps a person off work for 48 hours or more. Section 11: dangerous occurrences. Section 12: occupational diseases.'),
   ('rules-scc','Deaths notified immediately; injuries causing 48 hours or more of incapacity, and dangerous occurrences, within 12 hours (summary of the 2026 Rules).'),
   ('is3786','Defines a lost-time injury; frequency rate = lost-time injuries × 1,000,000 ÷ man-hours worked; severity rate = man-days lost × 1,000,000 ÷ man-hours.'),
   ('iso45001','Incident investigation, corrective action and continual improvement, with workers told about relevant incidents and outcomes.')]),
 dict(slug='safety-infrastructure', name='Safety infrastructure',
  card='Barricades, welfare facilities, Safety Parks, safety display boards and medical rooms on site.',
  lede='Safety infrastructure is the physical set-up that makes safe work and decent welfare possible: barricades and exclusion zones, signs and display boards, training areas, medical rooms, rest shelters, water, toilets, canteens, crèches and accommodation.',
  involves=[('Barricades and exclusion zones','Hard barricading around rig and crane swing radii, open bores, pile-testing areas and excavation edges, with separate routes for vehicles and people.'),
   ('Display boards','Statutory notices, the safety policy, emergency contacts and assembly-point maps, in English or Hindi and the local language.'),
   ('HSE park or training area','A space on site for inductions and demonstrations of PPE, harnesses and extinguishers.'),
   ('Welfare','Shaded rest shelters, drinking water, toilets including mobile units, and washing facilities.'),
   ('Scaled to the workforce','A first-aid or ambulance room by headcount, a canteen at 100 or more workers, a crèche above 50 workers, and free temporary accommodation at remote sites.'),
   ('Lighting','Adequate lighting for night piling.')],
  ours=['What our Safety Parks contain and where','Barricade types used','Labour camp, canteen and crèche provision per site','Lighting for night piling'],
  refs=[('rules','Rule 44: drinking water. Rule 47: one latrine per 25 men and per 15 women, with mobile toilets for construction. Rule 53: canteen at 100 or more workers. Rule 56: rest shelters. Rule 58: crèche above 50 workers. Rule 62: temporary accommodation at remote sites. Rule 73: notices in English or Hindi and the local language.'),
   ('is5121','Unattended holes covered or fenced; at least 100 lux for night work.'),
   ('fps','Working platforms designed, constructed, inspected and maintained for the plant using them (UK reference).')]),
]
SBY = {s['slug']: s for s in SAFETY}
# order on the Safety page
ORDER = ['hse-policy-and-manual','safety-management-system','site-inductions','safety-training-programmes','awareness-programmes','toolbox-talks',
         'standard-operating-procedures','job-safety-analysis','permit-to-work','equipment-inspections','ppe-standards','health-monitoring',
         'emergency-response','incident-reporting-and-prevention','safety-infrastructure']

def sms_grid(p):
    """Cards for the Safety page: each opens its own sub-page."""
    out = ''
    for k in ORDER:
        s = SBY[k]
        out += f'<div class="sms"><h3><a href="{p.u("how-we-work/safety/"+k+"/")}">{esc(s["name"])}</a></h3><p>{s["card"]}</p><span class="sms__go" aria-hidden="true">{ARW}</span></div>'
    return out

from safety_ours import OURS, POLICY_TEXT

def ours_block(s, kind='element'):
    o = OURS.get(s['slug'])
    if not o:
        return f'<p class="lede" style="margin-top:14px">Details are being confirmed with our HSE team.</p><ul class="ticks ticks--todo">' + ''.join(f'<li>{TODO(x)}</li>' for x in s['ours']) + '</ul>'
    items = ''.join(f'<li><b>{esc(t)}</b><span>{esc(d)}</span></li>' for t, d in o['items'])
    todo = ''.join(f'<li>{TODO(x)}</li>' for x in o['todo'])
    return (f'<p class="lede" style="margin-top:14px">From our own HSE system.</p><ul class="ticks">{items}</ul>'
            f'<p class="fine" style="margin-top:14px">Source: {esc("; ".join(o["src"]))}.</p>'
            + (f'<ul class="ticks ticks--todo" style="margin-top:10px">{todo}</ul>' if todo else ''))

def policy_quote(s):
    if s['slug'] != 'hse-policy-and-manual': return ''
    return (f'<section class="sec sec--tight"><div class="wrap"><div class="policy"><h2>Our Occupational Health and Safety Policy</h2>'
            f'<blockquote><p>{esc(POLICY_TEXT)}</p><footer>Gaurav Gupta, Chairman and Managing Director. 31 January 2025.</footer></blockquote>'
            f'<p class="fine">Our policy is aligned with ISO 45001:2018. Our Drug and Alcohol Policy and Environmental Policy were approved on 2 March 2026. Copies of the signed policies are available on request.</p></div></div></section>')

POSTERS = [('poster-life-saving-rules.jpg', 'Suntech-10-Life-Saving-Rules-poster.pdf', '10 Life Saving Rules',
            'Ten rules every employee, contractor and visitor follows, from stopping unsafe work to reporting near misses. Displayed at site entrances, offices and work fronts.',
            'Suntech 10 Life Saving Rules poster: stop unsafe work, never stand under a suspended load, lift only with certified equipment, use the right PPE, protect yourself from falls, control electrical energy, stay clear of moving plant, control hot work, work only if competent and authorised, report and learn'),
           ('poster-safe-man.jpg', 'Suntech-Safe-Man-poster.pdf', 'The Suntech Safe Man',
            'What a safe worker thinks and does, from head to feet: the right PPE, permits, lifting, energy isolation, health and a daily commitment to zero harm.',
            'Suntech Safe Man poster: a worker in PPE with the safe behaviours expected at each part of the body, and a daily commitment to zero harm')]

def onsite_display(p, s):
    if s['slug'] != 'safety-training-programmes': return ''
    root = '../' * p.depth
    cards = ''.join(f'<figure class="poster"><a href="{root}docs/{pdf}" target="_blank" rel="noopener"><img src="{p.img(img)}" alt="{esc(alt)}" loading="lazy" decoding="async"></a>'
                    f'<figcaption><b>{esc(t)}</b><span>{esc(d)}</span><a class="tlink" href="{root}docs/{pdf}" target="_blank" rel="noopener" download>Download the poster (PDF, A1) {ARW}</a></figcaption></figure>'
                    for img, pdf, t, d, alt in POSTERS)
    return (f'<section class="sec sec--tight" id="onsite-display" aria-labelledby="onsite-h"><div class="wrap"><h2 id="onsite-h">On-site display</h2>'
            f'<p class="lede" style="margin-top:12px;max-width:62ch">Training continues after the classroom. These posters are displayed across our sites and repeat the rules taught at induction and in toolbox talks.</p>'
            f'<div class="posters">{cards}</div></div></section>')

def safety_element(p, s):
    i = ORDER.index(s['slug'])
    prev_, next_ = SBY[ORDER[i-1]] if i else None, SBY[ORDER[i+1]] if i < len(ORDER)-1 else None
    inv = ''.join(f'<li><b>{esc(t)}</b><span>{esc(d)}</span></li>' for t, d in s['involves'])
    ours = ''.join(f'<li>{TODO(x)}</li>' for x in s['ours'])
    rows = ''.join(f'<tr><th scope="row"><a href="{R[k][1]}" target="_blank" rel="noopener">{esc(R[k][0])}</a></th><td>{esc(d)}</td></tr>' for k, d in s['refs'])
    nav = ''
    if prev_: nav += f'<a class="snav snav--prev" href="{p.u("how-we-work/safety/"+prev_["slug"]+"/")}"><small>Previous element</small>{esc(prev_["name"])}</a>'
    else: nav += '<span></span>'
    if next_: nav += f'<a class="snav snav--next" href="{p.u("how-we-work/safety/"+next_["slug"]+"/")}"><small>Next element</small>{esc(next_["name"])}</a>'
    head = pagehead(p, [('How We Work','how-we-work/'),('Safety and training','how-we-work/safety/'),(s['name'],None)], s['name'], s['lede'],
                    btns=f'<p class="fine" style="margin-top:14px">Element {i+1} of {len(ORDER)} in our safety management system.</p>')
    return head + f'''
<section class="sec"><div class="wrap split split--top"><div><h2>What it involves on the site</h2><ul class="ticks">{inv}</ul></div>
<div><h2>On our sites</h2>{ours_block(s)}</div></div></section>
{policy_quote(s)}
{onsite_display(p, s)}
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>Standards and references</h2><p class="lede">Current Indian law, standards and client codes, with international references for comparison.</p></div></div>
<div class="scroll"><table class="reg reg--refs"><thead><tr><th scope="col">Reference</th><th scope="col">What it requires</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="fine" style="margin-top:16px">Indian construction safety law changed in 2025–26. The OSH Code 2020 has been in force since 21 November 2025 and replaced the BOCW Act 1996; the OSH (Central) Rules 2026 came into force on 8 May 2026. Requirements on a given site also depend on the applicable state rules and the client’s contract conditions. Last reviewed December 2026.</p></div></section>
<section class="sec"><div class="wrap"><nav class="snavs" aria-label="Safety elements">{nav}</nav>
<p style="margin-top:24px"><a class="btn btn--line" href="{p.u("how-we-work/safety/")}">All safety elements {ARW}</a></p></div></section>
{band(p, 'Ask for our HSE documents', 'We share our HSE manual, policies and SOPs with tender submissions.')}'''

# ---------- Training and practices: two practices without their own element page ----------
EXTRA = [
 dict(slug='safety-walkthroughs', name='Safety walkthroughs',
  lede='A safety walkthrough is a planned visit to the work front by managers, engineers or the safety team to watch the work, talk with the crew, recognise good practice and put hazards right on the spot.',
  involves=[('Planned and regular','A schedule by role, so site leadership, engineers and the safety team each walk the work front, not only when something has gone wrong.'),
   ('Conversations, not just checklists','Talking with the crew about the task in hand: what could go wrong, what would make it safer, what gets in the way.'),
   ('What to look at on the site','Rig exclusion zones, covers and barriers on open bores, the condition of the working platform, tags and certificates on lifting gear, permits on display, PPE and housekeeping.'),
   ('Recognise good practice','Safe work is acknowledged on the spot, in front of the crew.'),
   ('Fix and record','Hazards are corrected immediately where possible, or logged with an owner and a date, and closed out.'),
   ('A leading indicator','The number and quality of walkthroughs is tracked as an early signal, alongside incident figures.')],
  ours=['Who walks the site and how often','Walkthrough checklist or observation card','How findings are tracked to closure','How good practice found on walkthroughs is recognised'],
  photos=[('adani-management-visit.jpg','Client visit and safety walk'),('site-review.jpg','Site review at the work front')],
  refs=[('iso45001','Top management demonstrates leadership and commitment, and workers take part in hazard identification and in improving the system.'),
   ('is14489','The Indian code of practice for occupational health and safety audits, the formal counterpart to routine walkthroughs.'),
   ('code','Section 6: the employer’s duty to keep the workplace free from hazards, which walkthroughs help verify day to day.')]),
 dict(slug='motivational-programmes', name='Motivational programmes',
  lede='Motivational programmes recognise the people and crews who work safely and speak up, so that safe behaviour is noticed and repeated.',
  involves=[('Recognise promptly','Appreciation given soon after the safe act, while it still means something to the crew.'),
   ('Reward the right things','Safe behaviour, hazard and near-miss reporting, and stopping unsafe work, rather than injury-free days alone, which can discourage people from reporting.'),
   ('Individuals and crews','Safe worker and safe crew awards, certificates handed over at site assemblies.'),
   ('Contests','Slogan, poster and quiz contests, often during National Safety Week.'),
   ('Leaders take part','Site and company leaders present awards and explain why safety matters to them.'),
   ('Fair and open criteria','Everyone knows how awards are decided.')],
  ours=['Recognition schemes we run and how often','Award criteria','Who presents awards','Photographs and dates of recent programmes'],
  photos=[('motivational-programme.jpg','Motivational programme on site'),('award-presentation.jpg','Appreciation for the ground team'),('toolbox-talk.jpg','Monthly HSE motivation programme with the full site team, Dahej')],
  refs=[('rules','Rule 19(i): safety officers organise campaigns, competitions, contests and other activities to develop and maintain workers’ interest in safety.'),
   ('iso45001','Worker participation and awareness, including encouraging people to report hazards and incidents.')]),
]
XBY = {s['slug']: s for s in EXTRA}
# Training and practices cards: (title, text, target slug)
TRAINING_CARDS = [
 ('Training and development','On-site sessions for crews, supervisors and operators.','safety-training-programmes'),
 ('Toolbox talks','Short talks at the work front on the day’s hazards.','toolbox-talks'),
 ('Safety walkthroughs','Good practices recognised during walkthroughs.','safety-walkthroughs'),
 ('Motivational programmes','Appreciation for crews who work safely.','motivational-programmes'),
 ('Safety weeks and campaigns','Safety week and road safety campaign at the Indiabulls sites.','awareness-programmes'),
 ('SOP documentation','Six written SOPs, numbered SISL/HSEM/46 to 51, for piling, lifting, height, hot work, excavation and rig moves.','standard-operating-procedures'),
]

def training_grid(p):
    return ''.join(f'<div class="sms"><h3><a href="{p.u("how-we-work/safety/"+k+"/")}">{esc(t)}</a></h3><p>{d}</p><span class="sms__go" aria-hidden="true">{ARW}</span></div>' for t, d, k in TRAINING_CARDS)

def training_element(p, s):
    from pages2 import photos
    inv = ''.join(f'<li><b>{esc(t)}</b><span>{esc(d)}</span></li>' for t, d in s['involves'])
    ours = ''.join(f'<li>{TODO(x)}</li>' for x in s['ours'])
    rows = ''.join(f'<tr><th scope="row"><a href="{R[k][1]}" target="_blank" rel="noopener">{esc(R[k][0])}</a></th><td>{esc(d)}</td></tr>' for k, d in s['refs'])
    related = ''.join(f'<a class="snav" href="{p.u("how-we-work/safety/"+k+"/")}"><small>Related</small>{esc(SBY[k]["name"])}</a>' for k in (['awareness-programmes','toolbox-talks'] if s['slug']=='motivational-programmes' else ['incident-reporting-and-prevention','safety-management-system']))
    head = pagehead(p, [('How We Work','how-we-work/'),('Safety and training','how-we-work/safety/'),(s['name'],None)], s['name'], s['lede'],
                    btns='<p class="fine" style="margin-top:14px">Part of our training and practices.</p>')
    return head + f'''
<section class="sec"><div class="wrap split split--top"><div><h2>What it involves on the site</h2><ul class="ticks">{inv}</ul></div>
<div><h2>On our sites</h2>{ours_block(s)}</div></div></section>
<section class="sec sec--grey"><div class="wrap"><div class="head"><div><h2>From our sites</h2></div></div>{photos(p, s['photos'])}</div></section>
<section class="sec"><div class="wrap"><div class="head"><div><h2>Standards and references</h2><p class="lede">Current Indian law and standards.</p></div></div>
<div class="scroll"><table class="reg reg--refs"><thead><tr><th scope="col">Reference</th><th scope="col">What it requires</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="fine" style="margin-top:16px">The OSH Code 2020 has been in force since 21 November 2025 and the OSH (Central) Rules 2026 since 8 May 2026. Requirements on a given site also depend on the applicable state rules and the client’s contract conditions. Last reviewed December 2026.</p></div></section>
<section class="sec sec--grey"><div class="wrap"><nav class="snavs" aria-label="Related safety elements">{related}</nav>
<p style="margin-top:24px"><a class="btn btn--line" href="{p.u("how-we-work/safety/")}#training">All training and practices {ARW}</a></p></div></section>
{band(p, 'Ask for our HSE documents', 'We share our HSE manual, policies and SOPs with tender submissions.')}'''
