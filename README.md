# Spilwerk · Tender Intelligence

Overdrachtsdocument voor deze repository. Lees dit eerst als je het project overneemt, zonder eerdere chatgeschiedenis.

Actuele productregels staan hier, in [`AGENTS.md`](./AGENTS.md) en in [`ICP.md`](./ICP.md). Oudere mappen in de root (`CLAUDE.md`, `business/`, `marketing/`, `leadgen/`, `templates/`, `seo/`, `inbox/`, `verkenning-mkb-2026-09/`) horen bij een **eerdere** positionering. Gebruik die niet als bron voor het huidige aanbod of de live site.

## Wat is Spilwerk · Tender Intelligence?

**Spilwerk · Tender Intelligence** is een persoonlijke wekelijkse Bid/No-Bid voorselectie van Nederlandse overheidsaanbestedingen (via TenderNed) voor zelfstandige MKB-installatiebedrijven in:

- E-techniek
- W-techniek
- klimaat / HVAC
- brandmeld / beveiliging

**Waardepropositie:** elke maandagochtend een kort, beslisgericht rapport op bedrijfsprofiel. Per relevante tender staat het label **Inschrijven**, **Controleren** of **Overslaan**. Directie en calculatie hoeven daardoor geen uren te besteden aan kansloze of niet-passende bestekken.

De live site noemt dit: *de externe aanbestedingsanalist voor MKB-installatiebedrijven*.

## Positionering & Tarief (vastgesteld dec 2026)

| Onderdeel | Afspraak |
|---|---|
| Product | **Spilwerk Pro** |
| Prijs | **€99 per maand excl. btw** |
| Opzeggen | Maandelijks opzegbaar |
| Instap | Eerste proefrapport op eigen bedrijfsprofiel is **gratis en vrijblijvend** |
| Buiten het abonnement | Schrijven en indienen van inschrijvingen. Dit is zuivere voorselectie en geschiktheidscheck. |

**Geparkeerde zijsporen** (niet bouwen, niet op de site zetten, niet verkopen):

- Batterij Calculator
- Omgevingsvergunningen-leadfeed

Die blijven geparkeerd totdat de eerste betalende Tender Intelligence-klanten zijn gevalideerd.

Toon naar klanten: Nederlands B2B, direct en feitelijk, zonder AI-buzzwords. De live site spreekt bezoekers aan met **u**.

## Doelgroep (ICP) & Pilot

Volledige kwalificatie- en afvalregels staan in [`ICP.md`](./ICP.md). Lees dat bestand vóór prospecting, outreach of Bid/No-Bid-rapporten.

**Ideaal klantprofiel:** zelfstandige Nederlandse MKB-installatiebedrijven in de zakelijke markt / utiliteitsbouw. Disciplines: E, W (werktuigbouw / klimaat / HVAC / koeltechniek), totaalinstallateurs (E+W), of aangrenzend (brandmeld / beveiliging / duurzame energie) met utiliteits- of overheidservaring. Indicatief ~5–150 medewerkers, zonder eigen fulltime tendermanager. Beslissers: directie / eigenaar, bedrijfsleider of hoofd calculatie / werkvoorbereiding. Fase 1: primair Oost- en Midden-Nederland (Overijssel, Gelderland, Utrecht, Flevoland).

**Afvalcriteria (kort):** geen dochters van grote installatieconcerns of PE-groepen (altijd een openbare overnamecheck); geen pure particuliere eenpitters; certificeringen en 24/7-storingsdienst alleen overnemen als ze openbaar vermeld staan, anders markeren als “niet gevonden op website, navragen”.

**Pilot cohort 1 (dec 2026):** vijf geselecteerde bedrijven, nog geen betalende klanten. Het eerste proefrapport is gratis en vrijblijvend. Verzending van de eerste outreach plus 3-pagina Bid/No-Bid-rapporten is gepland voor **maandag 28 december 2026 om 08:30 CET**. Bedrijfsnamen, plaats/regio, discipline en algemeen profiel staan in [`ICP.md`](./ICP.md). E-mailadressen en contactpersonen blijven buiten deze publieke repo.

## Website & Hosting (`site/`)

- Statische site, gehost via GitHub Pages op [https://spilwerk.nl](https://spilwerk.nl) (custom domain + Enforce HTTPS).
- [`.github/workflows/pages.yml`](./.github/workflows/pages.yml) publiceert automatisch de map `site/` bij elke push naar `main`. Wijzig dit workflow-bestand niet zonder expliciete vraag.
- Geen build-step. HTML met inline CSS.

Bestanden in `site/`:

| Bestand | Rol |
|---|---|
| `index.html` | Enkele landingspagina. Kleuren: donkerblauw `#0F172A`, accent `#0D9488`, lichtgrijs `#F8FAFC`. |
| `privacy.html` | Privacyverklaring |
| `CNAME` | `spilwerk.nl` plus afsluitende newline. Nodig voor het custom domain. |
| `robots.txt` | Crawlers + sitemap-verwijzing |
| `sitemap.xml` | Publieke URL’s: `/` en `/privacy.html` |

Contact op de site:

- Emmanuel Tekle
- `emmanueltekle@gmail.com`
- `06-87433537`

Houd `site/` schoon en zelfstandig. Voeg geen nep-reviews, nep-klantlogo’s, ongeverifieerde claims of geparkeerde zijprojecten toe.

## Kwaliteitsregels voor Bid/No-Bid rapporten

Deze regels gelden voor elk proefrapport, pilot-rapport en later wekelijks klantrapport.

1. **Alleen echte, openstaande tenders.** Gebruik uitsluitend verifieerbare, actuele openstaande TenderNed-publicaties. Nooit verlopen of verzonnen tenders.
2. **Zelfstandigheids-/overnamecheck.** Controleer of het doelbedrijf zelfstandig MKB is. Benader geen dochterbedrijven van grote installatieconcerns als “zelfstandig MKB”.
3. **Harde knock-outs eerst.** Controleer in de aanbestedingsdocumenten altijd:
   - certificeringen: VCA\*\*, ISO 9001/14001, NEN 3140, InstallQ, BRL
   - verplichte 24/7-responstijden (bijvoorbeeld ≤2 uur of ≤0,5 uur)
   - regio / locaties / aanrijtijd
4. **Geen verzonnen scores.** Als opdrachtwaarde of gunningscriteria onbekend zijn, verzin geen score zoals 60/100. Schrijf expliciet: **Onbekend / niet vermeld in publicatie**.
5. **Externe platforms eerlijk markeren.** Zitten documenten achter Mercell of een ander platform zonder openbaar bestek, markeer dat als: **Documentatie via Mercell — eerst opvragen/controleren**.
6. **NVI / vragen-deadline.** Neem de Nota van Inlichtingen- of vragen-deadline altijd op wanneer die bekend is. Vermeld ook de inschrijfdeadline.

Harde eisen gaan altijd vóór een samenvattende score. Staat informatie niet openbaar, label de tender als **Controleren** in plaats van een aanname te doen.

## Huidige status (25 december 2026)

- [https://spilwerk.nl](https://spilwerk.nl) is live op GitHub Pages met HTTPS.
- De eerste 5 pilot-outreachmails plus gepersonaliseerde Bid/No-Bid rapporten van 3 pagina’s zijn voorbereid en gepland voor **maandag 28 december 2026 om 08:30 CET**.
- De vijf pilotbedrijven (naam, plaats/regio, discipline, algemeen profiel) staan in [`ICP.md`](./ICP.md). E-mailadressen van leads, contactpersonen, straatadressen, telefoonnummers van prospects en concept-ID’s horen **niet** in deze publieke repository.

## Volgende stappen

Na de eerste pilotreacties:

1. Wekelijkse TenderNed-inname en PDF-generatie automatiseren.
2. Zo nodig een licht intake-/onboardingformulier toevoegen.
3. Het rapportformaat bijstellen op basis van de eerste klantreacties.

## Privacy van deze repository

Deze repository is **publiek**. Het ICP en de pilotbedrijfsnamen/profielen (zoals in [`ICP.md`](./ICP.md)) mogen hier staan. Commit nooit:

- e-mailadressen van prospects of pilotbedrijven
- persoonlijke namen van contactpersonen, directeuren of medewerkers van prospects
- straatadressen of telefoonnummers van prospects
- API-sleutels, tokens of andere secrets
- Gmail-concept-ID’s of andere mailbox-metadata
- privé-outreachcorrespondentie

Klant- en offertedata blijft lokaal (`offertes/`, `boekhouding/` staan in `.gitignore`).

## Voor AI-agents

Lees [`AGENTS.md`](./AGENTS.md) en [`ICP.md`](./ICP.md) voordat je iets wijzigt. Gebruik `ICP.md` vóór prospecting, outreach of Bid/No-Bid-rapporten.
