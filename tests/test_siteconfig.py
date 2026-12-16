"""Unit tests for the shared configuration logic.  Run: python3 -m unittest discover tests"""
import copy, json, os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import siteconfig as cfg


class Metrics(unittest.TestCase):
    def test_round_down_never_rounds_up(self):
        self.assertEqual(cfg.round_down(11764, 1000), 11000)
        self.assertEqual(cfg.round_down(1999, 1000), 1000)
        self.assertEqual(cfg.round_down(650, 50), 650)

    def test_piles_per_year_is_derived_from_total_and_years(self):
        expected = cfg.round_down(cfg.metric_value('piles_installed') // cfg.years_operating(), 1000)
        self.assertEqual(cfg.metric_value('piles_per_year'), expected)

    def test_conflicting_figures_publish_the_smaller_value(self):
        for mid, d in cfg.METRICS['metrics'].items():
            for c in d.get('conflicts', []):
                if c.get('ignored'):
                    continue
                self.assertLessEqual(cfg.metric_value(mid), c['value'], f'{mid} should publish the smaller figure')

    def test_display_text(self):
        self.assertEqual(cfg.metric_text('professionals'), f"{cfg.metric_value('professionals'):,}+")


class Formatting(unittest.TestCase):
    def test_phone_links(self):
        self.assertEqual(cfg.tel('+91 11 4705 7766'), 'tel:+911147057766')
        self.assertEqual(cfg.ld_phone('+91 11 4705 7766'), '+91-11-47057766')

    def test_fill_placeholders(self):
        out = cfg.fill('{metric:professionals} people, {listing}, since {founded}')
        self.assertNotIn('{', out)
        self.assertIn(cfg.listing(), out)


class Tokens(unittest.TestCase):
    def test_every_token_is_written_to_css(self):
        css = cfg.tokens_css()
        for vals in cfg.TOKENS['css_variables'].values():
            for k, v in vals.items():
                self.assertIn(f'--{k}: {v};', css)

    def test_responsive_gutter(self):
        self.assertIn('@media (min-width:1000px){:root{--gut:40px;}}', cfg.tokens_css())


class Validation(unittest.TestCase):
    def _broken(self, attr, mutate):
        saved = getattr(cfg, attr)
        try:
            data = copy.deepcopy(saved); mutate(data); setattr(cfg, attr, data)
            with self.assertRaises(cfg.ConfigError):
                cfg.validate()
        finally:
            setattr(cfg, attr, saved)

    def test_missing_phone_fails(self):
        self._broken('COMPANY', lambda d: d['phones'].pop('main'))

    def test_bad_pin_fails(self):
        self._broken('COMPANY', lambda d: d['address'].update(pin='1100'))

    def test_metric_must_be_positive_integer(self):
        self._broken('METRICS', lambda d: d['metrics']['professionals'].update(value='650'))

    def test_undefined_metric_reference_fails(self):
        self._broken('METRICS', lambda d: d['scale_band'].append('no_such_metric'))

    def test_token_reference_must_exist(self):
        self._broken('TOKENS', lambda d: d['css_variables']['semantic'].update(ink='var(--does-not-exist)'))

    def test_flag_must_be_boolean(self):
        self._broken('SETTINGS', lambda d: d['feature_flags'].update(immersive_home='yes'))

    def test_current_config_is_valid(self):
        self.assertTrue(cfg.validate())


if __name__ == '__main__':
    unittest.main()
