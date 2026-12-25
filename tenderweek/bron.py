"""Lees alleen openbare publicaties. Deel nooit een bedrijfsprofiel met TenderNed."""

import json
import re
import time
from datetime import date, datetime, timedelta
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

NL = ZoneInfo("Europe/Amsterdam")
API = "https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties"
LINK = "https://www.tenderned.nl/aankondigingen/overzicht/"
TERMEN = re.compile(
    r"elektro(?:techn|nische beveilig)|elektrische installatie|werktuigbouwkund|"
    r"\b[ew][ -](?:installatie|onderhoud)|\be\s*[&+/]\s*w\b|\be en w\b|installatietechn|"
    r"ventilatie|luchtbehandel|klimaatinstall|klimaatbeheers|warmtepomp|koelinstall|"
    r"\bhvac\b|\bcv[ -]|sanitair|loodgieter|verwarmingsinstall|walstroom|"
    r"brandmeld|ontruimingsalarm|beveiligingsinstall|inbraakdetect|noodverlichting|"
    r"verlichtingsinstallatie|terreinverlichting|verkeersregelinstallatie|"
    r"zonnepanelen|\bpv[ -]?installatie|\bsolar[ -]?carport",
    re.I,
)


def lokaal(tekst):
    if not isinstance(tekst, str) or not re.match(r"^\d{4}-\d\d-\d\d[T ]\d\d:\d\d", tekst):
        raise ValueError(f"Ongeldig tijdstip {tekst!r}. Gebruik YYYY-MM-DDTHH:MM.")
    tijd = datetime.fromisoformat(tekst)
    return tijd.astimezone(NL) if tijd.tzinfo else tijd.replace(tzinfo=NL)


def pagina(nummer):
    query = urlencode({"page": nummer, "size": 20})
    req = Request(f"{API}?{query}", headers={"Accept": "application/json",
                                            "User-Agent": "Spilwerk-Tenderweek/1.0"})
    for poging in range(3):
        try:
            with urlopen(req, timeout=25) as antwoord:
                return json.load(antwoord)
        except HTTPError as exc:
            if poging == 2 or exc.code not in (429, 500, 502, 503, 504):
                raise
        except (URLError, TimeoutError):
            if poging == 2:
                raise
        time.sleep(2 ** (poging + 1))


def week(vanaf, ophalen=pagina):
    """Stop pas na de hele grensdag. Publicaties staan per dag, niet per ID."""
    vorig = date.max
    gezien = set()
    for nr in range(250):
        data = ophalen(nr)
        rijen = data["content"]
        if (data["number"] != nr or not isinstance(data["last"], bool)
                or len(rijen) != data["numberOfElements"] or not rijen):
            raise ValueError("Onvolledige TenderNed-pagina. Probeer het opnieuw.")
        for rij in rijen:
            dag = date.fromisoformat(rij["publicatieDatum"])
            if dag > vorig or rij["publicatieId"] in gezien:
                raise ValueError("De paginavolgorde is gewijzigd. Haal de week opnieuw op.")
            gezien.add(rij["publicatieId"])
            vorig = dag
            if dag >= vanaf:
                yield rij
        if data["last"] or vorig < vanaf:
            return
        time.sleep(0.25)
    raise ValueError("Te veel pagina’s. De week is niet volledig ingelezen.")


def selecteer(rijen, nu, termen=TERMEN):
    """Kies eerst de laatste publicatie per kenmerk, filter daarna op status."""
    vanaf = nu.date() - timedelta(days=6)
    laatste = {}
    for rij in rijen:
        dag = date.fromisoformat(rij["publicatieDatum"])
        if not vanaf <= dag <= nu.date():
            continue
        nummer = str(rij["publicatieId"])
        kenmerk = str(rij["kenmerk"])
        if not nummer.isdecimal() or not kenmerk.isdecimal():
            raise ValueError("TenderNed-nummer of kenmerk ontbreekt.")
        versie = (dag, int(nummer))
        if kenmerk not in laatste or versie > laatste[kenmerk][0]:
            laatste[kenmerk] = (versie, rij)

    resultaat = []
    for kenmerk, (_, rij) in laatste.items():
        soort = rij["typePublicatie"]["code"]
        if (soort not in {"AAO", "REC"} or rij["publicatiestatus"]["code"] != "PUB"
                or rij.get("isVroegtijdigeBeeindiging") is not False
                or not rij.get("sluitingsDatum")):
            continue
        einde = lokaal(rij["sluitingsDatum"])
        titel = rij["aanbestedingNaam"]
        if einde <= nu or not termen.search(titel + " " + (rij.get("opdrachtBeschrijving") or "")):
            continue
        nummer = str(rij["publicatieId"])
        resultaat.append({
            "id": nummer, "kenmerk": kenmerk, "publicatiedatum": rij["publicatieDatum"],
            "soort": soort, "titel": titel, "opdrachtgever": rij["opdrachtgeverNaam"],
            "inschrijven_tot": einde.isoformat(), "platform": rij.get("tsenderNaam") or "",
            "url": LINK + nummer,
        })
    return sorted(resultaat, key=lambda x: lokaal(x["inschrijven_tot"]))
