# Suntech Infra website: handoff to IT

Prepared 15 Dec 2026. This package holds the complete front end of suntechinfra.com:
- **103 pages**, ready to deploy as static files.
- **The generator** that builds them.
- **The data contract** the backend must follow.

The site needs no server code to run. The backend is only needed for the forms.

## 1. What is in this package

```
suntech-website/
  site/                  THE WEBSITE. Upload this folder to the web server as-is.
    index.html, */index.html   103 pages
    assets/                    site.css, tokens.css (generated), site.js, search-index.js, fonts/
    img/                       photos, logos, client logos, favicons
    docs/                      PDFs offered for download (posters, equipment catalogue)
    robots.txt, sitemap.xml, 404.html
  config/                SINGLE SOURCE OF TRUTH: every value you may want to change
    company.json         name, address, phones, email, listing, social links
    metrics.json         every company figure on the site, with its source
    navigation.json      header menus and footer
    seo.json             default titles and descriptions
    settings.json        feature flags, build settings, FORM ENDPOINT
    tokens.json          colours, fonts, spacing, sizes (writes assets/tokens.css)
    contracts/forms.schema.json   the backend data contract (section 4)
  siteconfig.py          loads and validates config/
  main.py, build.py, pages.py, pages2.py, data.py, safety.py, safety_ours.py, techniques.py
                         the generator (page templates and content)
  projects_raw.json, INDIA_*.json, profile.txt   source data used by the build
  tools/verify.sh        build + all checks in one command
  tools/check_config.py  catches duplicated or hard-coded values
  tests/                 unit tests and form-contract tests
  CONFIGURATION_GUIDE.md every config key, its type, default and what uses it
  PLACEHOLDERS.csv       168 places where content is still missing (55 pages)
```

**Confidential:** `projects_raw.json` contains client names that are **not approved for publication**. The build hides them, so they never appear in `site/`. Never upload this file to the web server.

## 2. Build and check

Requirements:
- Python 3.11 or newer.
- No packages to install; the generator uses only the standard library.

```
cd suntech-website
sh tools/verify.sh
```

`verify.sh` runs four steps and stops at the first failure:
1. **Build:** validates config/*.json and writes all pages to site/.
2. **Configuration checks:** catches duplicated or hard-coded values.
3. **Unit and contract tests:** 21 tests.
4. **Link check:** every internal link and image.

**Workflow:** never edit files inside `site/` by hand; the next build overwrites them. Change the config or the generator, then rebuild.

### Changing a value

Edit one file in `config/` and run `sh tools/verify.sh`. For example:
- **A figure:** change `"value"` in `config/metrics.json`. The home page hero and the "Our work at scale" band both update. Tested on 15 Dec 2026.
- **The phone number:** change `config/company.json`. All 101 pages that show it update. Tested.
- **The accent colour or font:** change `config/tokens.json`. Every page updates. Tested.

`CONFIGURATION_GUIDE.md` lists every key.

## 3. Deploy

`site/` is plain HTML, CSS, JavaScript and images. It runs on any static host: Nginx, Apache, IIS, AWS S3 + CloudFront, Azure Static Web Apps, Netlify or Cloudflare Pages.

| Setting | Value |
| --- | --- |
| Document root | the `site/` folder |
| Directory index | `index.html` (pages live at /expertise/, /company/contact/ …) |
| Not-found page | `/404.html` with HTTP status 404 |
| HTTPS | required; redirect http → https and the bare domain → www |
| Canonical domain | https://www.suntechinfra.com: set in `config/company.json` → `domain`, used by canonical tags, sitemap and structured data |
| Compression | gzip or brotli for .html, .css, .js, .svg, .json |
| Caching | images and fonts: 30 days. site.css, tokens.css, site.js: 1 hour, or add a version query string on each release. HTML: no-cache. |
| Security headers | Strict-Transport-Security, X-Content-Type-Options: nosniff, Referrer-Policy: strict-origin-when-cross-origin, a Content-Security-Policy that allows self + the form endpoint (connect-src) |
| Old URLs | map the current suntechinfra.com URLs to the new ones with 301 redirects before launch (list not included) |

Notes:
- Internal links are relative, so the site also works from a sub-folder or a test server.
- The site makes no third-party requests: fonts (Manrope, Barlow Condensed) are self-hosted.
- There are no analytics or cookies. If you add analytics, add a cookie notice and update the privacy policy.

## 4. Backend to build: the forms

The site has four forms. Today they run in **preview mode**: they check the fields, then show "Preview: this form is not connected yet." Nothing is sent anywhere.

| Form | Page(s) | Form name |
| --- | --- | --- |
| Request a quote | /request-a-quote/ | `quote_request` |
| Contact us | /company/contact/ | `contact_message` |
| Register as a vendor | /company/vendor-registration/ | `vendor_registration` |
| Check equipment availability | every /equipment-rentals/… page | `equipment_availability` |

**The contract:**
- Field names, types and required fields are defined in `config/contracts/forms.schema.json` (JSON Schema 2020-12).
- `tests/test_contracts.py` fails the build if a form on the site stops matching that file, so the two sides cannot drift apart.

**What the backend must do:**
1. Accept `POST <endpoint>/<form name>` as `multipart/form-data`. This is a plain HTML form post, so file uploads work: the quote form has an optional `files` field and the vendor form an optional `profile` field.
2. Validate every request against `forms.schema.json`.
   - Reject anything that does not match with HTTP 400.
   - An empty file field arrives as an empty string; treat it as "no file".
3. Protect against spam: rate limiting per IP, plus a CAPTCHA or honeypot. Turnstile and reCAPTCHA both need one extra hidden field in the form; we can add it in `build.py` → `form()`.
4. Limit uploads, for example PDF, DOCX, XLSX, JPG and PNG up to 10 MB, and scan them for viruses.
5. Store each submission, then notify the right team by email or CRM:
   - quotes and availability → sales
   - vendor registrations → purchase
   - contact messages → info@
6. Reply with HTTP 200 and a JSON body; any 2xx counts as success. On any other status the site tells the visitor it could not send, and shows the company email.
7. If the backend is on another domain, send CORS headers allowing https://www.suntechinfra.com.
8. Keep every secret (SMTP or CRM keys, database URL) in server environment variables. **Nothing secret goes in `config/`**, because that data ends up in the public website.

**Connecting the forms once the backend is live:**
1. Set the endpoint in `config/settings.json`:
   ```json
   "forms": { "endpoint": "https://api.suntechinfra.com/forms", ... }
   ```
2. Run `sh tools/verify.sh` and redeploy `site/`.

Each form then posts to, for example, `https://api.suntechinfra.com/forms/quote_request`. The sending code is already in `assets/site.js` and was tested end to end on 15 Dec 2026 against a test server. The quote form sent:
- name, company, phone, email, service, location, scope, files

**Other features:**
- **Search** runs in the browser from `assets/search-index.js`; no backend needed.
- **Downloads** (catalogue, posters) are static PDFs in `site/docs/`.

## 5. Quality checks done (15 Dec 2026)

- **W3C Nu HTML checker** (the engine behind validator.w3.org), all pages: 0 errors. 56 advisory notes remain ("section has no heading").
- **html-validate:** 0 errors. Style notes only: inline styles, unquoted attribute values, lowercase doctype, 12 titles over 70 characters.
- **CSS:** valid in csstree (current specs). The W3C checker's own CSS rules are out of date and flag `vector-effect`, `container-type` and container-query units, which all current browsers support.
- **Overlap and layout check** of every page at 1440, 1024, 768 and 390 px: no overlapping text, clipped text or sideways scrolling.
- **Links:** 0 broken internal links.
- **Accessibility built in:**
  - keyboard focus rings
  - a skip link
  - reduced-motion support for every animation
  - form errors announced to screen readers
  - contrast checked for buttons and highlights

## 6. Before launch (content, not code)

- **168 placeholders** on 55 pages: see `PLACEHOLDERS.csv`. They show on the site as highlighted [square-bracket] notes.
- **Client names and logos:** written permission from each client (Brand Guidelines).
- **Photos of workers:** written consent before launch.
- **Figures:** management sign-off on `config/metrics.json`. Where sources disagree, the site shows the smaller figure; the other value is recorded under "conflicts".
- **CIN:** removed from the footer on request. Ask the Company Secretary whether the Companies Act s.12(3)(c) requires it on the website.
- **Logo:** a vector master of the S|S logo (AI, EPS, SVG or PDF) is needed for print; the website uses the PNG supplied.
- **Policies:** the Drug & Alcohol and Environmental Policy PDFs can now be hosted, if wanted.
