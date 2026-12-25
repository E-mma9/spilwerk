# AGENTS.md — Spilwerk · Tender Intelligence

Instructions for any AI coding agent or assistant working in this repository. Read this file, [`README.md`](./README.md), and [`ICP.md`](./ICP.md) before changing anything. Do not rely on prior chat context. Read `ICP.md` before prospecting, outreach, or Bid/No-Bid report generation.

## What this repo is now

**Spilwerk · Tender Intelligence** is a weekly Bid/No-Bid preselection of Dutch public tenders (TenderNed) for independent SME installation companies: electrical (E), mechanical/plumbing (W), climate/HVAC, and fire-alarm/security.

The live product site is `https://spilwerk.nl`. Owner/operator: Emmanuel Tekle.

`CLAUDE.md` and folders such as `business/`, `marketing/`, `leadgen/`, `templates/`, `seo/`, `inbox/`, and `verkenning-mkb-2026-09/` describe an **older** positioning. Treat them as historical leftovers. Current product, pricing, site, ICP, and report rules live in this file, `README.md`, and `ICP.md`.

## Repo layout

| Path | Role |
|---|---|
| `site/` | Live GitHub Pages root. Only this folder is published. |
| `site/index.html` | Single landing page with inline CSS. |
| `site/privacy.html` | Privacy page. |
| `site/CNAME` | Must stay exactly `spilwerk.nl` + trailing newline. |
| `site/robots.txt` | Keep intact. |
| `site/sitemap.xml` | Keep intact (`/` and `/privacy.html`). |
| `.github/workflows/pages.yml` | Deploys `site/` on push to `main`. Do not break or casually edit this file. |
| `README.md` | Dutch product and business overview. |
| `AGENTS.md` | This file. |
| `ICP.md` | Ideal Customer Profile, qualification/disqualification rules, and the current 5 pilot companies (names, city/region, discipline, general profile only). Read this before prospecting, outreach, or Bid/No-Bid report generation. |

A leftover root `CNAME` exists and is **not** the Pages source of truth. The published custom-domain file is `site/CNAME`.

There is no build step, no npm, and no framework unless someone explicitly asks for one.

## Rules for modifying the site

- Keep `site/` clean and self-contained. Do not add a build step unless explicitly requested.
- Keep `site/CNAME` (`spilwerk.nl\n`), `site/privacy.html`, `site/robots.txt`, and `site/sitemap.xml` intact.
- Do not restore the old multi-page IT-help site into `site/`.
- Never add fake testimonials, fake client logos, unverified claims, or parked side-projects to `spilwerk.nl`. That includes Batterij Calculator and Omgevingsvergunningen / Vergunningen lead feeds.
- Keep the current visual system unless asked to change it: navy `#0F172A`, teal accent `#0D9488`, light grey `#F8FAFC`.
- Public site copy is Dutch B2B, formal **u**, direct and factual, zero AI buzzwords.
- Contact details currently on the site: Emmanuel Tekle, `emmanueltekle@gmail.com`, `06-87433537`.
- After **any** UI edit, visually verify:
  - desktop **1440px**
  - mobile **390px** and **320px**
  - **zero horizontal overflow** on those mobile widths
- If you change forms, tracking, cookies, or third-party scripts, update `site/privacy.html` in the same change. The current site states that it uses no tracking cookies and no analytics.

## Product & business guardrails

Do not change these without an explicit owner decision:

- Price: **€99 per month excl. btw**
- **Maandelijks opzegbaar**
- First trial report on the company’s own profile is **free and without obligation**
- Bid writing and bid submission are **excluded** from the subscription
- Scope is preselection and suitability check only
- Parked until first paying Tender Intelligence customers are validated: Batterij Calculator, Omgevingsvergunningen-leadfeed

Do not invent extra packages, guarantees of winning a tender, or 24/7 availability claims.

## Bid/No-Bid report quality rules

Every report, including trial and pilot reports, must follow these rules:

1. Use only verifiable, currently open TenderNed publications. Never use expired or invented tenders.
2. Always run an independence / acquisition check on target companies. Do not approach subsidiaries of large installation groups as “independent SME”.
3. Always check hard knock-outs in the tender documents:
   - certifications such as VCA\*\*, ISO 9001/14001, NEN 3140, InstallQ, BRL
   - mandatory 24/7 response times (for example ≤2 hours or ≤0.5 hours)
   - region / locations / travel time
4. Never invent a score such as 60/100 when contract value or award criteria are unknown. Write **Onbekend / niet vermeld in publicatie**.
5. If documents sit behind Mercell or another external platform without a public specification, mark that honestly: **Documentatie via Mercell — eerst opvragen/controleren**.
6. Always include the Nota van Inlichtingen (NVI) / questions deadline when it is known, plus the submission deadline.

Hard requirements outrank any summary score. If a fact is not public, label the tender **Controleren** instead of guessing.

Advice labels:

- **Inschrijven** — known requirements match the company profile
- **Controleren** — something still needs checking, documents are incomplete, or a partner may be needed
- **Overslaan** — not realistic on distance, response time, or requirements

## Security & privacy guardrails

This repository is **public**.

The public repo may list the ICP and pilot company names/profiles (as in `ICP.md`): company name, city/region, discipline, and general public profile only.

Never commit:

- prospect or pilot-company email addresses
- personal names of contacts, directors, or employees of prospects
- street addresses or phone numbers of prospects
- Gmail draft IDs or other mailbox metadata
- private outreach correspondence
- API keys, tokens, passwords, or other secrets
- confidential third-party or customer files

Do not mention unrelated employers or confidential third-party projects in repo docs or site copy.

`.gitignore` already keeps `offertes/`, `boekhouding/`, `.env`, and `leadgen/output/` out of git. Do not weaken those rules.

## Current status (25 December 2026)

- `https://spilwerk.nl` is live on GitHub Pages with HTTPS.
- The first 5 pilot outreach emails and personalized 3-page PDF Bid/No-Bid reports are prepared and scheduled for **Monday 28 December 2026 at 08:30 CET**.
- The five pilot companies (name, city/region, discipline, general profile) are listed in [`ICP.md`](./ICP.md). They are not yet paying customers; the first trial report is free and without obligation.
- Prospect email addresses, personal contact names, street addresses, phone numbers, Gmail draft IDs, and private outreach correspondence are intentionally **not** stored in this public repo.

## Next priorities

After the first pilot feedback:

1. Automate weekly TenderNed ingestion and the PDF generation pipeline.
2. Add a lightweight onboarding/intake form if needed.
3. Iterate on the report format based on the first customer replies.

Do not start the parked side-projects before paying Tender Intelligence customers are validated.

## What not to do without asking

- Do not change pricing, cancellation terms, or the “bid writing excluded” boundary.
- Do not put parked products on the website.
- Do not add analytics, tracking cookies, or a new backend unless asked.
- Do not rewrite `.github/workflows/pages.yml` unless the Pages deploy is actually broken and the owner asked for a fix.
- Do not treat historical `CLAUDE.md` instructions as current product truth.
