"""Voer uit met python -m tenderweek --help."""

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path

from reportlab.platypus.doctemplate import LayoutError

from .beoordeling import beoordeel, invulblad
from .bron import NL, selecteer, week
from .rapport import maak_pdf


def lees(pad):
    return json.loads(pad.read_text(encoding="utf-8-sig"))


def bewaar(pad, inhoud):
    with pad.open("xb") as bestand:
        bestand.write(inhoud)


def uitvoeren(args, nu):
    mapje = args.map.expanduser().resolve()
    if (mapje.is_relative_to(Path(__file__).resolve().parents[1])
            or any((pad / ".git").is_file() or (pad / ".git" / "HEAD").is_file()
                   for pad in (mapje, *mapje.parents))):
        raise ValueError("Gebruik een privémap buiten de repository.")
    if args.taak == "ophalen":
        if args.bron:
            rijen = lees(args.bron)["content"]
        else:
            rijen = week(nu.date() - timedelta(days=6))
        bron = selecteer(rijen, nu)
        if not bron:
            print("Geen nieuwe kandidaten gevonden. Er is geen rapport gemaakt.")
            return
        mapje.mkdir(mode=0o700, parents=True, exist_ok=False)
        data = {"datum": nu.date().isoformat(), "steekproef": bool(args.bron), "publicaties": bron}
        for naam, inhoud in [("bron.json", data), ("beoordeling.json", invulblad(bron))]:
            bewaar(mapje / naam, json.dumps(inhoud, ensure_ascii=False, indent=2).encode())
        print(f"Kandidaten: {len(bron)}. Vul {mapje / 'beoordeling.json'} in.")
        return

    data = lees(mapje / "bron.json")
    blad = lees(mapje / "beoordeling.json")
    bron = data["publicaties"]
    if data["datum"] != nu.date().isoformat():
        raise ValueError("Bronbestand is verouderd. Haal de week opnieuw op.")
    intern = args.taak == "proef"
    if not intern and data["steekproef"] is not False:
        raise ValueError("Een steekproef is alleen geschikt voor de interne proef.")
    items = beoordeel(bron, blad, nu, intern)
    pad = mapje / ("proef.pdf" if intern else "voorselectie.pdf")
    bewaar(pad, maak_pdf(blad["profiel"], items, nu, intern))
    print(f"Opdrachten: {len(items)}. Bestand opgeslagen in {pad}")


def main():
    parser = argparse.ArgumentParser(description="Wekelijkse voorselectie voor installateurs")
    parser.add_argument("taak", choices=["ophalen", "proef", "rapport"])
    parser.add_argument("map", type=Path, help="Privémap voor deze week en dit profiel")
    parser.add_argument("--bron", type=Path, help="Lokale TNS-pagina voor een interne proef")
    args = parser.parse_args()
    if args.bron and args.taak != "ophalen":
        parser.error("--bron hoort alleen bij ophalen.")
    try:
        uitvoeren(args, datetime.now(NL))
    except FileExistsError:
        parser.error("Bestaat al. Bewaar het origineel of kies een nieuwe locatie.")
    except (ValueError, KeyError, TypeError, AttributeError, OSError, LayoutError) as fout:
        parser.error(f"Niet voltooid. Controleer bron en invoer. {fout}")


if __name__ == "__main__":
    main()
