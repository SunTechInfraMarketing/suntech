"""Contract tests: every form in the built site must match config/contracts/forms.schema.json.
Run after the build: python3 main.py && python3 -m unittest discover tests"""
import glob, json, os, re, unittest


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
SCHEMA = json.load(open(os.path.join(ROOT, 'config', 'contracts', 'forms.schema.json'), encoding='utf-8'))
BASE = SCHEMA['$defs']['contact_person']


def form_fields(path):
    html = read(path)
    fields = {}
    for m in re.finditer(r'<(input|select|textarea)\b([^>]*)>', html):
        a = m.group(2)
        n = re.search(r'name="([^"]+)"', a)
        if n:
            fields[n.group(1)] = bool(re.search(r'\brequired\b', a))
    return fields


def expected(form):
    spec = SCHEMA['forms'][form]
    props = {**BASE['properties'], **spec['properties']}
    req = set(BASE['required']) | set(spec['required'])
    return props, req


class Forms(unittest.TestCase):
    def check(self, form, path):
        props, req = expected(form)
        got = form_fields(path)
        self.assertEqual(set(got), set(props), f'{form}: fields differ from the contract in {os.path.relpath(path, SITE)}')
        self.assertEqual({k for k, r in got.items() if r}, req, f'{form}: required fields differ from the contract')

    def test_quote_request(self):
        self.check('quote_request', os.path.join(SITE, 'request-a-quote', 'index.html'))

    def test_contact_message(self):
        self.check('contact_message', os.path.join(SITE, 'company', 'contact', 'index.html'))

    def test_vendor_registration(self):
        self.check('vendor_registration', os.path.join(SITE, 'company', 'vendor-registration', 'index.html'))

    def test_every_equipment_availability_form(self):
        pages = [p for p in glob.glob(os.path.join(SITE, 'equipment-rentals', '*', 'index.html')) if 'name="equipment"' in read(p)]
        self.assertGreater(len(pages), 5)
        for p in pages:
            self.check('equipment_availability', p)


class Data(unittest.TestCase):
    def test_no_placeholder_braces_leak_into_pages(self):
        for p in glob.glob(os.path.join(SITE, '**', '*.html'), recursive=True):
            self.assertNotRegex(read(p), r'\{(metric:[a-z_]+|listing|descriptor|founded)\}', p)

    def test_figures_on_pages_match_config(self):
        import sys; sys.path.insert(0, ROOT)
        import siteconfig as cfg
        home = read(os.path.join(SITE, 'index.html'))
        for mid in ['piles_installed', 'projects_completed', 'concrete_m3', 'professionals']:
            self.assertIn(cfg.metric(mid)['number'], home, mid)


if __name__ == '__main__':
    unittest.main()
