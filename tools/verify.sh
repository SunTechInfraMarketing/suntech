#!/bin/sh
# Build the site and run every check. Stops at the first failure.
#   sh tools/verify.sh
set -e
cd "$(dirname "$0")/.."
echo "1/4 build (validates config/*.json first)"; python3 main.py
echo "2/4 configuration and duplication checks";   python3 tools/check_config.py
echo "3/4 unit and contract tests";               python3 -m unittest discover -s tests
echo "4/4 internal links"
python3 - <<'PY'
import os, re, html, sys
bad = 0
for d, _, fs in os.walk('site'):
    for f in fs:
        if not f.endswith('.html'): continue
        s = open(os.path.join(d, f), encoding='utf-8').read()
        for u in re.findall(r'(?:href|src)="([^"#?]+)', s):
            if u.startswith(('http', 'mailto:', 'tel:', 'data:', '//', 'javascript')): continue
            if not os.path.exists(os.path.normpath(os.path.join(d, html.unescape(u)))):
                bad += 1; print('broken link', os.path.join(d, f), u)
print(f'{bad} broken links'); sys.exit(1 if bad else 0)
PY
echo "All checks passed."
