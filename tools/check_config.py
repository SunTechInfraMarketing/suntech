"""Configuration and duplication checks for the Suntech Infra website.

    python3 tools/check_config.py          # errors stop with exit code 1; warnings are listed

ERRORS (the build must not ship):
  - any config/*.json fails validation (siteconfig.validate)
  - site.css defines :root custom properties (token values belong in config/tokens.json)
  - site.css uses var(--x) for a token that is not defined
  - assets/tokens.css is out of date with config/tokens.json
  - a company detail or figure from config is hard-coded in the generator source
WARNINGS (tidy over time):
  - colour literals in site.css that are not tokens
  - media queries using widths outside config/tokens.json -> breakpoints
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.chdir(ROOT)

errors, warnings = [], []
try:
    import siteconfig as cfg
except Exception as e:  # ConfigError or JSON error: stop here, nothing else is meaningful
    print(f'ERROR  {e}')
    sys.exit(1)

css_path = os.path.join(ROOT, 'site', 'assets', 'site.css')
css = open(css_path, encoding='utf-8').read()
css_nocomment = re.sub(r'/\*.*?\*/', '', css, flags=re.S)

# 1. no :root redefinitions in site.css
for m in re.finditer(r':root\s*\{', css_nocomment):
    line = css_nocomment[:m.start()].count('\n') + 1
    errors.append(f'site.css line ~{line}: defines :root variables; move them to config/tokens.json')

# 2. every var(--x) used is defined in tokens (or locally on a component)
defined = {k for g in cfg.TOKENS['css_variables'].values() for k in g}
local = set(re.findall(r'(?<![\w-])--([a-z][\w-]*)\s*:', css_nocomment))
js = open(os.path.join(ROOT, 'site', 'assets', 'site.js'), encoding='utf-8').read()
js_set = set(re.findall(r"setProperty\('--([\w-]+)'", js))
# variables set inline by the generator (style="--n:4"), so they are local to that element
for f in ('build.py', 'pages.py', 'pages2.py'):
    js_set |= set(re.findall(r'--([a-z][\w-]*):\{', open(os.path.join(ROOT, f), encoding='utf-8').read()))
for name in sorted(set(re.findall(r'var\(--([\w-]+)', css_nocomment))):
    if name not in defined and name not in local and name not in js_set:
        errors.append(f'site.css uses var(--{name}) but it is not defined in config/tokens.json')

# 3. tokens.css matches the JSON
tok_path = os.path.join(ROOT, 'site', 'assets', 'tokens.css')
if not os.path.exists(tok_path) or open(tok_path, encoding='utf-8').read() != cfg.tokens_css():
    errors.append('site/assets/tokens.css is out of date: run python3 main.py')

# 4. hard-coded company values and figures in the generator source
src_files = ['build.py', 'data.py', 'pages.py', 'pages2.py', 'main.py', 'techniques.py', 'safety.py', 'safety_ours.py']
C = cfg.COMPANY
needles = {
    C['phones']['main']: 'company.phones.main', C['phones']['plant']: 'company.phones.plant',
    cfg.tel(C['phones']['main'])[4:]: 'company.phones.main (tel: form)', cfg.tel(C['phones']['plant'])[4:]: 'company.phones.plant (tel: form)',
    C['email']: 'company.email', C['listing']['isin']: 'company.listing.isin', cfg.listing(): 'company.listing',
    C['address']['street']: 'company.address.street',
}
for mid, d in cfg.METRICS['metrics'].items():
    m = cfg.metric(mid)
    if m['value'] >= 1000:
        needles[m['number']] = f'metrics.{mid}'
    needles[m['text'] + ' ' + d['label'].split()[0]] = f'metrics.{mid}'
for f in src_files:
    path = os.path.join(ROOT, f)
    if not os.path.exists(path):
        continue
    for n, line in enumerate(open(path, encoding='utf-8'), 1):
        if line.lstrip().startswith('#'):
            continue
        for needle, owner in needles.items():
            if needle in line:
                errors.append(f'{f}:{n}: hard-coded "{needle}" duplicates {owner}; read it from config')

# 5. warnings: colour literals and off-scale breakpoints
tok_values = {v.lower() for g in cfg.TOKENS['css_variables'].values() for v in g.values()}
lits = {}
for h in re.findall(r'#[0-9a-fA-F]{6}\b', css_nocomment):
    lits[h.lower()] = lits.get(h.lower(), 0) + 1
for h, n in sorted(lits.items(), key=lambda x: -x[1]):
    note = 'equals a token value, use the token' if h in tok_values else 'not a token'
    warnings.append(f'site.css colour {h} used {n}x ({note})')
bp = cfg.TOKENS['breakpoints']
allowed = {v for k, v in bp.items() if isinstance(v, int)} | set(bp.get('legacy', []))
allowed |= {v - 1 for v in allowed}  # max-width:(min-1) pairs
for w in sorted({int(x) for x in re.findall(r'@media[^{]*?(?:min|max)-width:\s*(\d+)px', css_nocomment)}):
    if w not in allowed:
        warnings.append(f'site.css media query at {w}px is not in config/tokens.json breakpoints')

for w in warnings:
    print('WARN  ', w)
for e in errors:
    print('ERROR ', e)
print(f'{len(errors)} errors, {len(warnings)} warnings')
sys.exit(1 if errors else 0)
