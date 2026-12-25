# Tenderweek

Lokale proefversie voor de analist. Deze opdracht leest de afgelopen zeven kalenderdagen
in de tijdzone Europe/Amsterdam, maakt een invulblad en genereert na beoordeling een pdf.
Er draait geen server of tijdschema. De software verstuurt geen e-mail.

## Installatie

Gebruik vanuit de projectroot Python 3.11 of nieuwer. De website heeft deze installatie niet nodig.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tenderweek/requirements.txt
python -m unittest -v tenderweek.test_tenderweek
```

## Wekelijkse uitvoering

Kies per profiel en per ronde een nieuwe privémap buiten Git. Bewaar het profiel en de
pdf op een beveiligde locatie. De opdrachten hieronder gebruiken dezelfde lokale map.

```sh
werk="$HOME/.spilwerk/$(date +%Y-%m-%d)/profiel-01"
python -m tenderweek ophalen "$werk"
```

De [openbare TNS-feed](https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties?page=0&size=20)
levert pagina’s van twintig publicaties. De inname stopt na de volledige grensdag.
Per kenmerk telt de nieuwste publicatie, bij gelijke datum het hoogste publicatienummer.
Alleen gepubliceerde opdrachten en rectificaties met een toekomstige sluiting komen in
aanmerking. Een intrekking of gunning als nieuwste publicatie verwijdert een eerdere kans.
Het woordfilter kijkt in titel en omschrijving. Controleer de dekking tijdens de pilot.
Oudere, ongewijzigde open opdrachten vallen buiten het weekvenster.

### Beoordelen

Laat `bron.json` intact. Bewerk alleen `beoordeling.json` in een teksteditor.

1. Vul bij `profiel` het bedrijf, vakgebied en werkgebied in. Controleer de actuele
   eigendomssituatie. Noteer de bron, vul de controledatum in als `YYYY-MM-DD` en zet
   `zelfstandig_mkb` alleen bij bevestiging op `true`. De bron blijft intern.
2. Open per kandidaat de TenderNed-link. Controleer de laatste rectificaties, de
   vragenrondes, nota’s van inlichtingen en de sluiting. Haal bij een wijziging de
   publicaties opnieuw op in een nieuwe map. Vul `open_gecheckt_op` in met de datum
   van vandaag. Zet `opnemen` op `true` bij relevante opdrachten. Zet ze in de
   gewenste volgorde, met de belangrijkste regionale kans bovenaan.
3. Vul `vragen_tot` in als `YYYY-MM-DDTHH:MM` (Nederlandse tijd) wanneer bekend.
   Bij een verstreken termijn zet het rapport dat erbij. Laat onbekende velden leeg.
   Onderscheid bij `waarde` de raming, het plafond en eventuele percelen.
4. Vul bij `controles` elk onderdeel in met `voldoet`, `voldoet niet` of `onbekend`.
   Controleer vakgebied, certificaatniveau, referenties, storingsdienst en per locatie
   de feitelijke reistijd. Bereikbaarheid alleen bewijst geen tijdige aanwezigheid.
   Vermeld de eisen, de bereikbaarheid en het bronstuk met paragraaf. Benoem bij
   `actie` de concrete reden en de eerstvolgende stap. Deze teksten komen in de pdf.
5. Zet `stukken_gecontroleerd` pas op `true` na inzage in alle relevante stukken,
   ook op een extern platform. Beperk de tekst per veld tot enkele korte zinnen.

```sh
python -m tenderweek proef "$werk"
python -m tenderweek rapport "$werk"
```

- `proef.pdf` is een interne controle zonder profielblok. Alle adviezen staan op **Controleren**.
- `voorselectie.pdf` vereist bron en profielcontrole van vandaag en een nog open
  inschrijving. **Overslaan** vereist een vastgestelde blokkade met bron.
  **Inschrijven** vereist vijf bevestigde controles, gecontroleerde stukken en ingevulde
  waarde, gunning, eisen, reistijd en onderbouwing. Anders volgt **Controleren**.
- De analist blijft verantwoordelijk voor de juistheid van de invoer. Controleer de
  werkelijke bereikbaarheid, termijnen, tekst en bronlinks vóór handmatige levering.
  Bestanden worden nooit overschreven. Verplaats een oude pdf eerst naar een privéarchief.

## Alleen één opgeslagen pagina proberen

Sla de JSON van de TNS-feed lokaal op. De invoer moet de lijst `content` bevatten.
Ook voor deze proef geldt het actuele weekvenster.

```sh
proef="$HOME/.spilwerk/$(date +%Y-%m-%d)/steekproef"
python -m tenderweek ophalen "$proef" --bron "$HOME/Downloads/pagina.json"
# Zet in beoordeling.json opnemen op true bij de te controleren publicaties.
python -m tenderweek proef "$proef"
```

De software blokkeert een klantversie uit zo’n steekproef. Bij een netwerkfout of een
onvolledige paginareeks stopt de volledige inname. Probeer dan opnieuw in een nieuwe map.
