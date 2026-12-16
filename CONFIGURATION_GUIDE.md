# Configuration guide — suntechinfra.com

Every shared value on the website has one home. Change it there, run the build, and every page that uses
it follows. Last updated 15 Dec 2026.

```
config/
  company.json        identity, address, phones, email, listing, social links
  metrics.json        every company figure shown on the site, with its source
  navigation.json     header mega-menu and footer link columns
  seo.json            default titles, home description, sharing image
  settings.json       feature flags and build settings
  tokens.json         design tokens -> generated site/assets/tokens.css
  contracts/
    forms.schema.json the data contract for the four website forms
siteconfig.py         loads + validates config/, helpers (metric, tel, fill, tokens_css)
tools/check_config.py duplication and consistency checks
tools/verify.sh       build + checks + tests + link check in one command
tests/                unit tests (siteconfig) and contract tests (forms, figures)
```

## How to change a value safely

1. Edit the JSON file named in the tables below.
2. Run `sh tools/verify.sh`. It builds the site, validates the config, checks for duplicated values,
   runs the tests and checks every internal link. It stops with a message that names the file and key
   if anything is wrong.
3. Publish the changed files. Changes to tokens, company details, navigation or SEO touch every page,
   so republish all HTML files plus `assets/tokens.css`, `assets/site.css`, `search-index.js` and `sitemap.xml`.

There is no database or server yet, so no value needs a database migration. Every change needs a
rebuild and a publish.

## Ownership

| Area | File | Owner | Approval |
| --- | --- | --- | --- |
| Company identity and contacts | company.json | Marketing (Brand Owner) | Company Secretary for listing data |
| Company figures | metrics.json | Marketing | CFO / management sign-off before publishing |
| Menus and footer | navigation.json | Marketing | Web team review |
| SEO defaults | seo.json | Marketing | — |
| Feature flags, build | settings.json | Web team | — |
| Design tokens | tokens.json | Web team | Brand Owner for colour or font changes (Brand Guidelines v1.1) |
| Form contract | contracts/forms.schema.json | Web team + backend owner | Both sides, together |

## config/company.json

| Key | Type | Current value | Used by |
| --- | --- | --- | --- |
| legal_name | string | Suntech Infra Solutions Limited | Footer, logo alt text, contact and investor pages, JSON-LD |
| short_name | string | Suntech Infra | JSON-LD alternateName, page text |
| descriptor | string | Building foundations to structure solutions provider | Footer tagline |
| founded_year | integer | 2009 | "Since 2009" in the hero, home and About pages, JSON-LD, piles-per-year formula |
| founded_place | string | New Delhi | Who we are page |
| listing.exchange / symbol | string | NSE / SUNTECH | "NSE: SUNTECH" everywhere (hero facts, footer, menus, SEO) |
| listing.board, listed_on | string | NSE Emerge, 2 July 2025 | Who we are page |
| listing.isin | string | INE0SGZ01016 | Footer |
| listing.cin | string or null | null | Footer; null hides it (removed from the footer 15 Dec 2026) |
| listing.quote_url | URL | NSE quote page | JSON-LD sameAs |
| address.street, city, pin, country | strings; pin = 6 digits | Netaji Subhash Place, New Delhi 110034, IN | Footer, contact page, investor contacts, JSON-LD |
| phones.main / phones.plant | string "+91 11 4705 7766" | +91 11 4705 7766 / +91 98110 30939 | Footer, mobile menu, contact, equipment and investor pages; tel: links and JSON-LD are generated from these |
| email | email | info@suntechinfra.com | Footer, contact pages, JSON-LD |
| domain | URL starting https:// | https://www.suntechinfra.com | Canonical URLs, sitemap, JSON-LD |
| social[] | name + url or null | LinkedIn set; YouTube, Instagram null | Footer "Follow" row; null shows "[link to add]" |

## config/metrics.json

Each figure: `value` (whole number), `suffix` ("+"), `unit`, `label`, `round_to`, `source`, and optional `conflicts`.

**Rule (15 Dec 2026):** where two sources disagree, publish the smaller figure, rounded down to
`round_to`. Record the other value under `conflicts`. A conflict with a smaller value must either become
the published value or carry an `ignored` reason; otherwise the build stops.

| Metric | Published | Conflicting values recorded | Shown in |
| --- | --- | --- | --- |
| piles_installed | 200,000+ | — | Hero Track record headline and sentence |
| projects_completed | 200+ | 430 (management, 14 Dec); 68 (map subset, ignored) | Hero Track record, Our work at scale |
| concrete_m3 | 1,050,000+ | 1,800,000 (management, 14 Dec) | Hero Track record, Our work at scale |
| piling_running_m | 1,550,000+ | 41,000 (ignored: not credible) | Our work at scale |
| steel_t | 100,000+ | — | Our work at scale |
| professionals | 650+ | — | Hero facts, home, About, Our people, menu feature, SEO |
| piles_per_year | 11,000+ | derived | Hero Track record |

`piles_per_year` is computed as piles_installed ÷ (settings.copyright_year − company.founded_year),
rounded down to 1,000. `scale_band` lists the figures in the Our work at scale band, in order.
`track_record` sets the hero slide's headline figure and its three stats with their slide labels.

## config/navigation.json

| Key | Type | Notes |
| --- | --- | --- |
| header[] | label, path, columns[], feature | One entry per top menu item, in order |
| header[].columns[].links | list of {label, path, note} | `path` is relative to the site root; `#anchor` allowed |
| `{"$from": "expertise"}` | generator | Fills links from the expertise pages, so a new service appears automatically |
| `{"$from": "case_studies", "limit": 6}` | generator | First six case studies |
| `{"$from": "equipment_categories"}` | generator | Equipment rental categories |
| header[].feature | image, title, text, button, path | The picture panel in each mega-menu |
| footer.tagline, columns, base_links | strings and link lists | Footer |

Text may use `{metric:<id>}`, `{listing}`, `{descriptor}`, `{short_name}`, `{legal_name}` and `{founded}`;
they are filled from the other config files at build time.

## config/seo.json

| Key | Type | Current value |
| --- | --- | --- |
| site_name | string | Suntech Infra |
| home_title | string | Home page title |
| home_description | string with placeholders | Home meta description |
| default_og_image | path | img/fleet-wide.jpg (also the contact page's JSON-LD image) |
| locale | string | en_IN |

Page-specific titles and descriptions stay with each page in `main.py`.

## config/settings.json

| Key | Type | Default | Effect |
| --- | --- | --- | --- |
| feature_flags.immersive_home | boolean | true | Full-screen scroll hero on the home page; false = classic carousel |
| copyright_year | integer | 2026 | Footer © year; also the end year for piles_per_year |
| output_dir | string | site | Must match build.OUT |
| preserved_dirs | list | img, assets, docs | Folders the build keeps when it clears the output |

## config/tokens.json → site/assets/tokens.css

The build writes every token under `css_variables` as a CSS custom property `--<name>` in
`site/assets/tokens.css`, which loads before `site.css`. `site.css` only uses `var(--name)`; it must not
define `:root` variables (the checker fails the build if it does).

| Group | Examples (current value) | Controls |
| --- | --- | --- |
| color | navy-800 #03326e, orange-400 #f5801d, neutral-50 … 900, green, red, yellow | Brand and status palettes |
| semantic | surface, ink, heading, accent, cta, on-cta, link, focus, success, danger | What each colour is for; change these to re-theme |
| typography | font-head / font-body "Manrope", font-num "Barlow Condensed", fw-regular 400, fw-semibold 600, fw-bold 700, fw-h2 750, fw-extrabold 800, lh-body 1.6, lh-h1 1.1, lh-h2 1.15, lh-h3 1.25 | Fonts, weights and line heights site-wide |
| spacing | space-2 8px … space-12 48px; f1–f6 8/13/21/34/55/89px; sec-y, sec-y-tight, gap-split, gap-grid | Spacing scale and section rhythm |
| layout | wrap 1240px, gut 20px | Max content width and side gutter |
| radius | radius-0, radius-md 8px, radius-pill 999px | Corner radii |
| aliases | navy, orange, head, body, r … | Older names kept so existing components keep working; they point at the tokens above |

`responsive_overrides` sets the gutter to 32px from 640px and 40px from 1000px.
`breakpoints` (sm 640, md 720, lg 960, xl 1025, xxl 1280, plus legacy 860/900/1000/1100) and
`aspect_ratios` are reference values: CSS media queries cannot read variables, so the checker warns
about any media query width not on this list.

Verified 15 Dec 2026: changing orange-400, font-head/font-body and wrap in this file changed the CTA
colour, every heading, body and menu font, and the content width on all seven main sections.

## config/contracts/forms.schema.json

JSON Schema (2020-12) for the four forms: quote request, contact message, vendor registration and
equipment availability. Field names, types and required fields are fixed here. `tests/test_contracts.py`
checks every built form against it, so the website and a future backend cannot drift apart. When a
backend is added it should validate incoming requests against this file, keep secrets (mail or CRM keys,
database URLs) in environment variables on the server, and never put them in the website files.

## Checks

| Check | Command | Fails when |
| --- | --- | --- |
| Config validation | runs on every build (`import siteconfig`) | a file is missing, malformed, or a key is missing or the wrong type |
| Duplication | `python3 tools/check_config.py` | site.css redefines tokens, uses an undefined token, tokens.css is stale, or a company detail or figure is hard-coded in the generator |
| Unit tests | `python3 -m unittest discover -s tests` | rounding, derived figures, formatting, validation or token output break |
| Contract tests | same | a form field or required flag differs from the schema; a placeholder leaks; a page figure differs from config |
| Links | `sh tools/verify.sh` | any internal link or image is broken |

## Known exceptions (left in place on purpose)

- 28 colour literals in site.css are not tokens (mostly light greys and orange tints used once in the hero,
  back tab and map). The checker lists them; fold them into tokens when those components are next edited.
- Legacy breakpoints 860, 900, 1000 and 1100px remain in a few components.
- Long-form page copy (case studies, safety pages, equipment specifications) lives in the content modules
  (`data.py`, `safety.py`, `techniques.py`) as structured data, one entry per item; it is content, not
  configuration.
- The Projects menu feature text repeats the Mundra case-study figure (8,941 piles in 8 months); keep the
  two in step if the case study changes.
