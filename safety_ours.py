# Suntech's own HSE system, from company documents supplied on 12 Dec 2026:
#  - Occupational Health and Safety Policy (signed by the Chairman & Managing Director, 31 Jan 2025)
#  - Drug & Alcohol Policy and Environmental Policy (approved by the Managing Director, 2 Mar 2026)
#  - Occupational Health and Safety Manual (Document No. 02, Rev R0)
#  - SOPs SISL/HSEM/46 Piling operation, 47 Lifting operation, 48 Work at height, 49 Hot work,
#    50 Excavation, 51 Mobilisation and demobilisation of piling rig (all Rev R0)
MANUAL = 'Occupational Health and Safety Manual (Doc. 02, Rev R0)'
SOPS = [('SISL/HSEM/46','Piling operation'),('SISL/HSEM/47','Lifting operation'),('SISL/HSEM/48','Work at height'),
        ('SISL/HSEM/49','Hot work'),('SISL/HSEM/50','Excavation'),('SISL/HSEM/51','Mobilisation and demobilisation of piling rig')]
SOP = dict(SOPS)

POLICY_TEXT = ('We, in Suntech Infra Solutions are committed to execute projects by preventing injury and ill health to our employees, '
  'workers and other people affected by our work, complying with applicable legal and other requirements related to occupational health and safety, '
  'eliminating hazards and reducing OH&S risks, and shall review the occupational health and safety objectives to ensure continual improvement '
  'in line with ISO 45001:2018, and facilitate consultation and participation of workers and, where they exist, workers’ representatives.')

# slug -> items [(title, text)], sources [str], still to confirm [str]
OURS = {
 'hse-policy-and-manual': dict(items=[
   ('Occupational Health and Safety Policy','Signed by Gaurav Gupta, Chairman and Managing Director, on 31 January 2025. Commitments: prevent injury and ill health, comply with legal and other requirements, eliminate hazards and reduce OH&S risks, review objectives for continual improvement in line with ISO 45001:2018, and consult workers and their representatives.'),
   ('Policy commitments in practice','Protect the environment from adverse impact, train the workforce in safe methods, encourage communication and consultation, and maintain an emergency response plan.'),
   ('Drug and Alcohol Policy','Zero tolerance at every workplace, project site and facility; disclosure of medication that may impair safety-critical work; testing where permitted by law, contract and client requirements; applies to employees, contractors, subcontractors, consultants, trainees and visitors. Approved 2 March 2026.'),
   ('Environmental Policy','Comply with environmental law, client specifications and relevant ISO 14001 standards; control dust, noise, emissions, waste and water use; prevent pollution; protect land, soil and water. Approved 2 March 2026.'),
   ('Occupational Health and Safety Manual','Applies to the head office and every operational site. 53 sections, from roles and risk management to piling, excavation, lifting, emergency response, incident management, heat stress and the safety motivation programme.'),
   ('Safe operating procedures','Six task SOPs sit under the manual: piling operation, lifting, work at height, hot work, excavation, and rig mobilisation and demobilisation.')],
  src=['OH&S Policy (31 Jan 2025)','Drug & Alcohol Policy (2 Mar 2026)','Environmental Policy (2 Mar 2026)',MANUAL],
  todo=['Any ISO 45001 certificate: number, body, scope and validity (the policy is aligned with ISO 45001; certification is not claimed)']),
 'safety-management-system': dict(items=[
   ('The goal of zero incidents','Zero injuries to workers, zero occupational illness, 100% legal compliance and zero unplanned releases.'),
   ('Clear roles','Project Manager, Project Engineers, HSE Manager, HSE Officer, Project Supervisors and the workforce each have written HSE responsibilities, from planning and method statements to daily supervision and reporting.'),
   ('Risk management','Hazards are identified for work locations, positions and project start-up, rated on a 5 × 5 matrix, and controlled in the order elimination, substitution, engineering, administrative, then PPE.'),
   ('What we measure','Lost-time injuries, legal compliance issues, non-conformities, training hours, safe man-hours, and the number of inspections and audits. Compliance obligations are evaluated monthly.'),
   ('Audits','An annual audit schedule covers internal self-audits and external audits, each with interviews, observation and document review; findings are tracked to closure and reviewed with senior management.'),
   ('Subcontractors','Selected for expertise and their record on incidents, customer complaints and legal compliance, and held to the same site rules.')],
  src=[MANUAL+', sections 5–11, 19, 34–35'],
  todo=['Site safety committee arrangements and meeting frequency']),
 'site-inductions': dict(items=[
   ('Induction for every new joiner','The site induction introduces site management, first-aiders and the rescue team, site-specific hazards and rules, housekeeping, incident reporting, PPE, toolbox talks, emergency procedures, inspections, and where to find fire extinguishers, first-aid kits and eyewash stations.'),
   ('Hazard communication','Every employee, including office staff, gets an overview of hazard communication at induction and at least once a year after that.'),
   ('Supervisors check','The Project Manager verifies that everyone under their supervision has received the initial safety induction.'),
   ('Visitors','Visitors enter the piling area only after site induction and authorisation, and under supervision.'),
   ('Spoken communication','Most site communication is spoken, as most workers do not use email, so policy, hazards, procedures and incident lessons are shared by the site manager in person.')],
  src=[MANUAL+', sections 5, 12, 13, 44', 'SOP '+'SISL/HSEM/46'],
  todo=['Induction duration and languages used','Whether the Safety Park is the induction venue']),
 'safety-training-programmes': dict(items=[
   ('Training topics','PPE, hot work, confined space, firefighting and first aid, among others.'),
   ('Task-specific training','The SOPs require excavation safety, permit-to-work, underground utility awareness, emergency response and rescue, work-at-height and competent-person training for the people doing that work.'),
   ('Competence before work','Operators, riggers, banksmen and supervisors are confirmed competent and authorised before piling starts; no one operates equipment they are not qualified for.'),
   ('Heat-stress training','Workers are trained on heat stress and how to prevent it before the hot season.'),
   ('In-house training','One hour of classroom training every week, plus 15 to 20 minutes of on-the-job training every day.'),
   ('Records','Training records, competency assessments and certifications are kept and made available for inspections and audits.')],
  src=[MANUAL+', sections 12, 20, 46','SOPs SISL/HSEM/46, 48, 50','Suntech HSE team (training schedule)'],
  todo=[]),
 'awareness-programmes': dict(items=[
   ('Safety posters','Do’s and don’ts posters on site, including electrical safety.'),
   ('Hazard communication','A yearly refresher on hazard communication for every employee.'),
   ('Monthly motivation programme','Monthly recognition of the best safety observation, best safety performer and best driver or operator.'),
   ('Signage at every work front','Warning, mandatory and prohibition signs displayed at each piling location.')],
  src=[MANUAL+', sections 23, 44, 53','SOP SISL/HSEM/46'],
  todo=['The awareness calendar (National Safety Week, Road Safety Week)']),
 'toolbox-talks': dict(items=[
   ('10 to 15 minutes, every day','Each crew holds a 10 to 15 minute toolbox talk every day before the shift starts, discussing the hazards on that site and how the risks will be managed, along with the controls and work sequence.'),
   ('Run by supervisors','Supervisors consult the crew directly on work methods through the toolbox talk, and project managers hold toolbox meetings.'),
   ('Before critical lifts','A pre-lift coordination meeting and toolbox talk make sure everyone knows the lifting sequence, their role, signals and stop-work criteria.')],
  src=['SOPs SISL/HSEM/46, 47, 50',MANUAL+', section 5','Suntech HSE team (toolbox talk schedule)'],
  todo=[]),
 'standard-operating-procedures': dict(items=[
   ('Six SOPs','SISL/HSEM/46 Piling operation, 47 Lifting operation, 48 Work at height, 49 Hot work, 50 Excavation, and 51 Mobilisation and demobilisation of piling rig.'),
   ('Engineered working platform','The rig and cranes mobilise only on a platform with a Working Platform Certificate showing a ground bearing capacity of at least 200 kN/m² (or as calculated for the machine), verified by plate load test. No rig movement on slopes steeper than 1 in 10 without a separate task risk assessment.'),
   ('Overhead lines','Minimum mast clearance of 3.0 m up to 11 kV, 4.0 m for 11–33 kV, 5.5 m for 33–132 kV and 6.5 m above 132 kV, with a dedicated spotter whenever the rig is within 10 m of an overhead line.'),
   ('Bore stability','Bentonite slurry tested at regular intervals: density 1.03–1.10 g/ml fresh, viscosity 30–40 seconds, pH 9.5–11.5, sand content below 1% (below 4% at the base before concreting). Slurry channels covered with mesh and pits guarded with double rigid guardrails.'),
   ('Cage lifting','Certified lifting gear with a 5:1 factor of safety; a spreader beam for cages longer than 12 m; an exclusion zone of 1.5 times the cage height; tag lines to control rotation.'),
   ('Tremie concreting','Watertight tremie pipes with a travel plug; slump 150–200 mm; the tremie kept 2–6 m inside the fresh concrete at all times.'),
   ('Stop work authority','Every employee can and must stop work that presents imminent danger. Work restarts only once controls are in place and the supervisor authorises it.')],
  src=['SOP SISL/HSEM/46, sections 8–10','SOPs SISL/HSEM/47–51'],
  todo=[]),
 'job-safety-analysis': dict(items=[
   ('Before every piling job','A job safety analysis and toolbox talk with everyone involved before work starts; all personnel must understand the approved risk assessment and JSA.'),
   ('A 5 × 5 risk matrix','Consequence (from negligible to very high, covering safety, health and environment) multiplied by likelihood (from once in ten years to once a month) gives the risk rating.'),
   ('Controls in order','Elimination, substitution, engineering, administrative, then PPE. High risks need more than one control.'),
   ('Formal hazard assessments','Carried out for work locations, positions and project start-up, producing a list of critical tasks.'),
   ('Method statements','Work method statements and JSAs are developed with the client and submitted for approval with the risk assessment.')],
  src=[MANUAL+', sections 5, 7–11, 25','SOP SISL/HSEM/46'],
  todo=[]),
 'permit-to-work': dict(items=[
   ('Work within the permit system','Hot work, excavation and confined space entry need a permit, and ground disturbance or work near high-voltage equipment needs prior authorisation; on client sites we work within the client’s permit-to-work system.'),
   ('Defined roles','A Permit Issuer, usually an authorised HSE engineer, inspects and signs; the Permit Receiver, the frontline supervisor, applies the controls; a dedicated Fire Watcher does nothing else while hot work is under way.'),
   ('Gas testing for hot work','Oxygen between 19.5% and 23.5%, flammable gas below 10% of the lower explosive limit, toxic gases below exposure limits.'),
   ('Hot-work controls','An 11 m hazard zone cleared of combustibles or protected with fire-retardant blankets, flashback arrestors on cylinders, and a 30-minute fire watch after the work ends.'),
   ('Permit to excavate','Requires utility drawings and service clearance, a GPR or equivalent survey where applicable, and trial pits or hand digging to confirm buried services.'),
   ('Isolation','Hazardous energy is positively isolated, locked and tagged before work starts.')],
  src=['SOP SISL/HSEM/49, sections 5–6','SOP SISL/HSEM/50, section 10',MANUAL+', sections 15, 23'],
  todo=['Permit types we routinely receive at each client site']),
 'equipment-inspections': dict(items=[
   ('Third-party certification','Cranes, hoisting equipment and lifting tackle are certified by a third-party inspector before use; slings, chains and hooks are not used unless tested and certified.'),
   ('Marked on every appliance','Manufacturer’s plate, unique ID, safe working load, and the inspection date and next due date.'),
   ('Daily pre-start checks','Operators complete a daily crane inspection checklist before use; the rig, lifting accessories, tools and safety devices are inspected before each piling shift.'),
   ('Out of service','Defective tools and equipment are tagged “Out of Service” and made inoperable until repaired by qualified maintenance staff.'),
   ('Wind limits','Lifting is monitored with a calibrated anemometer and suspended above 32 km/h (9 m/s), or a lower manufacturer limit.'),
   ('Critical lifts','A lift is critical above 75% of rated capacity, for tandem lifts, near live overhead lines, over occupied areas, at night or blind. Critical lifts need a lift plan and written approval from the Project Manager and Site HSE Manager.')],
  src=[MANUAL+', sections 18, 20, 21, 31, 47, 48','SOPs SISL/HSEM/46, 47'],
  todo=['Name of the third-party inspection agency']),
 'ppe-standards': dict(items=[
   ('Minimum PPE','Approved hard hat, safety glasses and steel-toed safety footwear for all hands-on work, and a full-sleeve coverall at the workplace.'),
   ('Helmet colours','White for managers, engineers and supervisors; green for HSE staff; blue for foremen and operators; red for electricians; yellow for workers.'),
   ('By task','Hearing protection in posted areas and with pneumatic equipment; harness and lifeline for work at 1.8 m or more; gloves against cement and wet concrete; eye protection for grinding, splashes and welding.'),
   ('Approved PPE only','PPE is selected from the hazard assessment and safety data sheets and approved by HSE and Operations before it is bought or used.'),
   ('Full-body harnesses','Harnesses, lanyards and anchors are inspected before use, with anchors rated for fall-arrest loads.')],
  src=[MANUAL+', sections 16, 52','SOP SISL/HSEM/48'],
  todo=[]),
 'health-monitoring': dict(items=[
   ('Fit for duty','Anyone with a medical, emotional or physical condition that could affect safe work tells their supervisor so a lower-risk task can be assigned.'),
   ('Drug and alcohol','Zero tolerance; disclosure of medication that may impair safety-critical work; testing where permitted by law, contract and client requirements.'),
   ('Heat-stress programme','Cool water close to the work (at least one pint an hour), adjusted schedules with rest in shade, gradual acclimatisation for new or returning workers, and a named person monitoring those at risk.'),
   ('Fatigue','Workers are monitored for fatigue, especially on night shifts.'),
   ('Medical fitness for height work','Work at height only by people assessed as medically fit, with records kept.')],
  src=['Drug & Alcohol Policy (2 Mar 2026)',MANUAL+', sections 15, 25, 46','SOP SISL/HSEM/48'],
  todo=['Pre-employment and periodic medical examination scope and frequency']),
 'emergency-response': dict(items=[
   ('Emergency organisation','A site controller in overall charge, an HSE advisor, a firefighting squad, a first-aid squad and a communication in-charge who also tallies the head count.'),
   ('Aligned with the client','Each project’s emergency response plan works under the client’s plan; the assembly point is agreed with the client.'),
   ('Piling scenarios','Rig instability, bore collapse, equipment failure, fire, medical emergency, contact with underground services or overhead lines, and severe weather, each with set actions.'),
   ('Rescue plans','Rescue arrangements for rig collapse, entrapment, falls into boreholes, confined spaces and suspension after a fall from height.'),
   ('Equipment ready','First-aid kits and trained first-aiders on site; fire extinguishers near rigs, DG sets and welding areas.'),
   ('Exercises','Emergency plans are tested through training exercises, with at least one exercise a year at each operating site; significant findings are used to improve the plans.')],
  src=[MANUAL+', sections 25, 33–34','SOPs SISL/HSEM/46, 48'],
  todo=['Drill frequency on each site (the OSH Rules 2026 require quarterly mock drills on construction sites)']),
 'incident-reporting-and-prevention': dict(items=[
   ('Report everything','All injuries, however minor, and all incidents with or without loss, including near misses, are reported to the supervisor immediately.'),
   ('Classification','First aid, medical treatment, restricted work, lost time and fatality cases; environmental incidents include spills of more than 20 litres from primary containment.'),
   ('Investigation team','Sized to the severity: project manager, worker representative and an HSE member, with outside expertise if needed.'),
   ('Root cause analysis','Why-why, fishbone and brainstorming methods, looking past unsafe acts and conditions to gaps in programmes and standards.'),
   ('Corrective and preventive action','Actions are tracked to completion and checked for effectiveness; lessons from other sites’ incidents are applied too.'),
   ('Notification','The project manager informs head office and the client (principal employer) for regulatory reporting.')],
  src=[MANUAL+', sections 4, 36–41'],
  todo=['Safety statistics we can publish, with the period and man-hours base']),
 'safety-infrastructure': dict(items=[
   ('Barricades and exclusion zones','Piling areas barricaded with warning signs, reflective tape and lights; exclusion zones around rigs and suspended loads.'),
   ('Welfare','Rest shelters, safe drinking water and sanitation on site; toilets cleaned daily; designated places to eat and rest.'),
   ('Lighting','Adequate lighting for all night operations.'),
   ('Fuel and spills','Diesel is not stored on site; it is brought in by diesel bowser; drip trays, secondary containment and spill kits at DG sets and machinery.'),
   ('Access control','Project ID cards, gate registers for visitors and vehicles, material gate passes and manned entry points.'),
   ('Housekeeping','Daily clean-up and a monthly housekeeping inspection covering every area of the site.')],
  src=[MANUAL+', sections 25, 42, 43, 51','SOP SISL/HSEM/46'],
  todo=['What our Safety Parks contain']),
 'safety-walkthroughs': dict(items=[
   ('Scheduled and unscheduled','Project managers inspect work areas on a schedule and unannounced, are visible on site, and acknowledge good HSE performance.'),
   ('Workers take part','Employees and subcontractors are included in inspections and asked for their input on corrective measures.'),
   ('Stop if severe','Severe deficiencies stop the affected work immediately until the hazard is removed or minimised.'),
   ('Documented','Findings and corrective measures are recorded, shared with the workforce and kept on file until at least site completion.')],
  src=[MANUAL+', sections 5, 18'],
  todo=['Walkthrough checklist or observation card']),
 'motivational-programmes': dict(items=[
   ('Monthly safety rewards','Management recognises the best performers every month.'),
   ('Three categories','Best Safety Observation (one supervisor), Best Safety Performer (one worker) and Best Driver or Operator.')],
  src=[MANUAL+', section 53'],
  todo=['Photographs and dates of recent award presentations']),
}
