"""Houd openbare bronvelden apart van de beoordeling door de analist."""

from .bron import LINK, lokaal

ONBEKEND = "Onbekend / niet vermeld in publicatie"
CONTROLES = ("vakgebied", "certificaten", "referenties", "storingsdienst", "werkgebied_en_reistijd")
ADVIEZEN = ("Inschrijven", "Controleren", "Overslaan")


def invulblad(bron):
    return {
        "profiel": {"bedrijf": "", "vakgebied_en_regio": "", "zelfstandigheid_gecheckt_op": "",
                    "bron_zelfstandigheid": "", "zelfstandig_mkb": False},
        "opdrachten": [{
            "id": item["id"], "titel": item["titel"], "url": item["url"],
            "opnemen": False, "open_gecheckt_op": "", "vragen_tot": "",
            "waarde": "", "gunning": "", "stukken_gecontroleerd": False,
            "bronstuk": "", "eisen": "", "afstand_en_aanrijtijd": "",
            "controles": dict.fromkeys(CONTROLES, "onbekend"), "actie": "",
        } for item in bron],
    }


def ingevuld(tekst):
    waarde = tekst.strip().casefold()
    return bool(waarde) and not waarde.startswith(("onbekend", "niet vermeld", "?", "nog te"))


def advies(item):
    checks = item["controles"]
    if (set(checks) != set(CONTROLES)
            or not set(checks.values()) <= {"voldoet", "onbekend", "voldoet niet"}):
        raise ValueError("Ongeldige of ontbrekende controle voor " + item["id"])
    if "voldoet niet" in checks.values() and ingevuld(item["bronstuk"]):
        return "Overslaan"
    if (item["stukken_gecontroleerd"] is True
            and all(v == "voldoet" for v in checks.values())
            and all(ingevuld(item[k]) for k in ("waarde", "gunning", "bronstuk", "eisen",
                                               "afstand_en_aanrijtijd"))):
        return "Inschrijven"
    return "Controleren"


def beoordeel(bron, blad, nu, intern=False):
    vandaag = nu.date().isoformat()
    profiel = blad["profiel"]
    if not intern and (profiel["zelfstandig_mkb"] is not True
            or profiel["zelfstandigheid_gecheckt_op"] != vandaag
            or not all(ingevuld(profiel[k]) for k in ("bedrijf", "vakgebied_en_regio",
                                                      "bron_zelfstandigheid"))):
        raise ValueError("Vul het profiel in en bevestig vandaag de zelfstandigheid met bron.")
    index = {x["id"]: x for x in bron}
    gezien = set()
    selectie = []
    for invoer in blad["opdrachten"]:
        if invoer["opnemen"] is not True:
            continue
        nr = invoer["id"]
        if not nr.isdecimal() or nr not in index or nr in gezien or index[nr]["url"] != LINK + nr:
            raise ValueError(f"Dubbele of ontbrekende publicatie {nr}. Haal de bron opnieuw op.")
        gezien.add(nr)
        item = {**invoer, **index[nr]}
        einde = lokaal(item["inschrijven_tot"])
        if einde <= nu or (not intern and item["open_gecheckt_op"] != vandaag):
            raise ValueError(f"Controleer de actuele publicatie en sluiting van {nr} op TenderNed.")
        if item["vragen_tot"] and lokaal(item["vragen_tot"]) > einde:
            raise ValueError(f"De vragenronde van {nr} ligt na de sluiting.")
        if intern and not item["actie"].strip():
            item["actie"] = "Controleer de actuele leidraad en alle wijzigingen."
        if not ingevuld(item["actie"]):
            raise ValueError(f"Vul een concrete vervolgactie in bij {nr}.")
        item["advies"] = "Controleren" if intern else advies(item)
        selectie.append(item)
    if not selectie:
        raise ValueError("Zet opnemen op true bij de te controleren opdrachten.")
    return selectie
