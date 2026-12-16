"""Single source of truth for the Suntech Infra website build.

Every shared value lives in config/*.json. This module loads those files once, validates them, and
exposes them to the generator (build.py, pages*.py, main.py). Nothing else should hard-code a company
detail, a figure or a design token. See CONFIGURATION_GUIDE.md.

The build stops with a ConfigError (naming the file and key) when a required value is missing or has
the wrong type, so a broken configuration never reaches the published site.
"""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
CONFIG_DIR = os.path.join(ROOT, 'config')


class ConfigError(Exception):
    pass


def _load(name):
    path = os.path.join(CONFIG_DIR, name)
    if not os.path.exists(path):
        raise ConfigError(f'config/{name} is missing')
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        raise ConfigError(f'config/{name} is not valid JSON: {e}') from None


def _need(obj, key, typ, where):
    if key not in obj:
        raise ConfigError(f'{where}: "{key}" is required')
    val = obj[key]
    if typ is not None and not isinstance(val, typ):
        names = typ.__name__ if isinstance(typ, type) else ' or '.join(t.__name__ for t in typ)
        raise ConfigError(f'{where}: "{key}" must be {names}, got {type(val).__name__}')
    return val


# ---------------------------------------------------------------- load + validate
COMPANY = _load('company.json')
METRICS = _load('metrics.json')
NAVIGATION = _load('navigation.json')
SEO = _load('seo.json')
SETTINGS = _load('settings.json')
TOKENS = _load('tokens.json')

_PHONE = re.compile(r'^\+\d{2} [\d ]{6,}$')


def validate():
    """Check every config file. Raises ConfigError on the first problem."""
    c, w = COMPANY, 'config/company.json'
    for k in ('legal_name', 'short_name', 'descriptor', 'email', 'domain'):
        if not _need(c, k, str, w).strip():
            raise ConfigError(f'{w}: "{k}" is empty')
    if not 1900 < _need(c, 'founded_year', int, w) < 2100:
        raise ConfigError(f'{w}: "founded_year" out of range')
    lst = _need(c, 'listing', dict, w)
    for k in ('exchange', 'symbol', 'isin'):
        _need(lst, k, str, w + ' listing')
    _need(lst, 'cin', (str, type(None)), w + ' listing')
    addr = _need(c, 'address', dict, w)
    for k in ('street', 'city', 'pin', 'country'):
        _need(addr, k, str, w + ' address')
    if not re.fullmatch(r'\d{6}', addr['pin']):
        raise ConfigError(f'{w}: address.pin must be a 6-digit PIN code')
    phones = _need(c, 'phones', dict, w)
    for k in ('main', 'plant'):
        if not _PHONE.match(_need(phones, k, str, w + ' phones')):
            raise ConfigError(f'{w}: phones.{k} must look like "+91 11 4705 7766"')
    if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[a-z]{2,}', c['email']):
        raise ConfigError(f'{w}: "email" is not an email address')
    if not c['domain'].startswith('https://'):
        raise ConfigError(f'{w}: "domain" must start with https://')
    for i, s in enumerate(_need(c, 'social', list, w)):
        _need(s, 'name', str, f'{w} social[{i}]')
        _need(s, 'url', (str, type(None)), f'{w} social[{i}]')

    m, w = METRICS, 'config/metrics.json'
    defs = _need(m, 'metrics', dict, w)
    for mid, d in defs.items():
        where = f'{w} metrics.{mid}'
        if 'derived' in d:
            _need(d, 'derived', str, where)
        else:
            if _need(d, 'value', int, where) <= 0:
                raise ConfigError(f'{where}: "value" must be a positive whole number')
        _need(d, 'suffix', str, where); _need(d, 'unit', str, where)
        _need(d, 'label', str, where); _need(d, 'source', str, where)
        if _need(d, 'round_to', int, where) < 1:
            raise ConfigError(f'{where}: "round_to" must be 1 or more')
        for cf in d.get('conflicts', []):
            _need(cf, 'value', int, where + ' conflicts'); _need(cf, 'source', str, where + ' conflicts')
            if not cf.get('ignored') and cf['value'] < d.get('value', 0):
                raise ConfigError(f'{where}: a source reports a smaller figure ({cf["value"]:,}); publish the smaller figure or give a reason under "ignored"')
    tr = _need(m, 'track_record', dict, w)
    for st in _need(tr, 'stats', list, w + ' track_record'):
        _need(st, 'metric', str, w + ' track_record.stats'); _need(st, 'label', str, w + ' track_record.stats')
    for mid in _need(m, 'scale_band', list, w) + [_need(tr, 'hero', str, w + ' track_record')] + [st['metric'] for st in tr['stats']]:
        if mid not in defs:
            raise ConfigError(f'{w}: "{mid}" is used but not defined under metrics')

    w = 'config/navigation.json'
    for i, item in enumerate(_need(NAVIGATION, 'header', list, w)):
        where = f'{w} header[{i}]'
        _need(item, 'label', str, where); _need(item, 'path', str, where)
        for col in _need(item, 'columns', list, where):
            _need(col, 'heading', str, where)
        f = _need(item, 'feature', dict, where)
        for k in ('image', 'title', 'text', 'button', 'path'):
            _need(f, k, str, where + ' feature')
    foot = _need(NAVIGATION, 'footer', dict, w)
    _need(foot, 'columns', list, w + ' footer'); _need(foot, 'base_links', list, w + ' footer')

    for k in ('site_name', 'home_title', 'home_description', 'default_og_image'):
        _need(SEO, k, str, 'config/seo.json')
    flags = _need(SETTINGS, 'feature_flags', dict, 'config/settings.json')
    for k, v in flags.items():
        if not isinstance(v, bool):
            raise ConfigError(f'config/settings.json: feature_flags.{k} must be true or false')
    _need(SETTINGS, 'copyright_year', int, 'config/settings.json')

    w = 'config/tokens.json'
    groups = _need(TOKENS, 'css_variables', dict, w)
    seen = {}
    for g, vals in groups.items():
        for k, v in vals.items():
            if not re.fullmatch(r'[a-z][a-z0-9-]*', k):
                raise ConfigError(f'{w}: token name "{k}" must be lower-case letters, digits and hyphens')
            if not isinstance(v, str) or not v.strip():
                raise ConfigError(f'{w}: token "{k}" must be a non-empty string')
            if k in seen:
                raise ConfigError(f'{w}: token "{k}" is defined in both "{seen[k]}" and "{g}"')
            seen[k] = g
    for g, vals in groups.items():
        for k, v in vals.items():
            for ref in re.findall(r'var\(--([a-z0-9-]+)', v):
                if ref not in seen:
                    raise ConfigError(f'{w}: token "{k}" refers to --{ref}, which is not defined')
    return True


validate()


# ---------------------------------------------------------------- helpers used by the generator
def round_down(value, step):
    return (value // step) * step


def years_operating():
    return SETTINGS['copyright_year'] - COMPANY['founded_year']


def metric_value(mid):
    d = METRICS['metrics'][mid]
    if 'derived' in d:
        if d['derived'] != 'piles_installed / years_operating':
            raise ConfigError(f'config/metrics.json: unknown formula "{d["derived"]}" for {mid}')
        raw = metric_value('piles_installed') // years_operating()
    else:
        raw = d['value']
    return round_down(raw, d['round_to'])


def metric(mid):
    """Full metric record with the computed display value."""
    d = dict(METRICS['metrics'][mid])
    d['id'] = mid
    d['value'] = metric_value(mid)
    d['number'] = f'{d["value"]:,}'
    d['text'] = d['number'] + d['suffix']
    return d


def metric_text(mid):
    """'650+' style display text."""
    return metric(mid)['text']


def listing():
    return f'{COMPANY["listing"]["exchange"]}: {COMPANY["listing"]["symbol"]}'


def tel(phone):
    """'+91 11 4705 7766' -> 'tel:+911147057766'"""
    return 'tel:' + re.sub(r'[^\d+]', '', phone)


def ld_phone(phone):
    """'+91 11 4705 7766' -> '+91-11-47057766' (schema.org format)"""
    p = phone.split()
    return f'{p[0]}-{p[1]}-{"".join(p[2:])}'


def fill(text):
    """Resolve {metric:id}, {listing}, {descriptor}, {short_name}, {founded} placeholders in config text."""
    text = re.sub(r'\{metric:([a-z_]+)\}', lambda m: metric_text(m.group(1)), text)
    return (text.replace('{listing}', listing()).replace('{descriptor}', COMPANY['descriptor'])
                .replace('{short_name}', COMPANY['short_name']).replace('{legal_name}', COMPANY['legal_name']).replace('{founded}', str(COMPANY['founded_year'])))


def flag(name):
    return SETTINGS['feature_flags'][name]


def tokens_css():
    """CSS custom properties generated from config/tokens.json."""
    lines = ['/* GENERATED by siteconfig.py from config/tokens.json. Do not edit; change the JSON and rebuild. */', ':root{']
    for g, vals in TOKENS['css_variables'].items():
        lines.append(f'  /* {g} */')
        lines += [f'  --{k}: {v};' for k, v in vals.items()]
    lines.append('}')
    for o in TOKENS.get('responsive_overrides', []):
        body = ''.join(f'--{k}:{v};' for k, v in o['css_variables'].items())
        lines.append(f'@media (min-width:{o["min_width"]}px){{:root{{{body}}}}}')
    return '\n'.join(lines) + '\n'


def write_tokens_css(out_dir):
    path = os.path.join(out_dir, 'assets', 'tokens.css')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(tokens_css())
    return path
