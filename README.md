# Suntech Infra website

Static website for Suntech Infra. The ready-to-serve website is in `site/` and can be deployed to any static host, including Vercel.

## Preview locally

From this folder, run:

```powershell
py -m http.server 8000 --directory site
```

Open [http://localhost:8000](http://localhost:8000). Leave the terminal open while previewing; press `Ctrl+C` to stop the server.

## Update the generated website

Requires Python 3.11 or newer; no packages need to be installed. Run:

```powershell
py main.py
```

The generator uses `projects_raw.json`, which contains client names that are not approved for publication. That file is intentionally excluded from Git. Keep it local, do not force-add it, and do not upload it to a public hosting service. To publish an update, generate the site locally and commit the resulting `site/` changes.

## Deploy with Vercel

Import this repository into Vercel and set:

- Framework Preset: **Other**
- Build Command: leave empty (the generated files are committed under `site/`)
- Output Directory: `site`

The site is static; Vercel will serve its HTML, CSS, JavaScript and assets. The forms are in preview mode and need a separate backend before they can accept submissions.

## Forms

The forms currently validate fields in the browser and display a preview-mode message. They do not send or store submissions. Configure a backend endpoint in `config/settings.json` only when that backend is ready.
