"""Offline regressietests. Alle voorbeelden hieronder zijn uitsluitend testinvoer."""

import io
import json
import unittest
from argparse import Namespace
from datetime import timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from .__main__ import uitvoeren
from .beoordeling import CONTROLES, ONBEKEND, advies, beoordeel, invulblad
from .bron import lokaal, selecteer, week
from .rapport import maak_pdf, termijn

NU = lokaal("2026-12-25T10:00")
DAG = NU.date().isoformat()


def rij(nummer=1, **wijzigingen):
    return {
        "publicatieId": str(nummer), "kenmerk": 1, "publicatieDatum": DAG,
        "typePublicatie": {"code": "AAO"}, "publicatiestatus": {"code": "PUB"},
        "isVroegtijdigeBeeindiging": False, "aanbestedingNaam": "E&W <test>",
        "opdrachtgeverNaam": "Test", "sluitingsDatum": "2027-01-19T12:00:00",
        **wijzigingen,
    }


def pagina(n, *items):
    return {"number": n, "numberOfElements": len(items), "content": items, "last": False}


class Inname(unittest.TestCase):
    def test_verlichting_en_zonnestroom_zijn_kandidaten(self):
        for tekst in ("Terreinverlichtingsinstallaties", "Verkeersregelinstallaties",
                      "Solarcarports", "solar carports", "PV-installatie", "zonnepanelen"):
            with self.subTest(tekst=tekst):
                invoer = rij(aanbestedingNaam="Onderhoud", opdrachtBeschrijving=tekst)
                self.assertEqual(len(selecteer([invoer], NU)), 1)
        self.assertFalse(selecteer([rij(aanbestedingNaam="Verlichting van de werkdruk")], NU))

    def test_gehele_grensdag(self):
        grens = NU.date() - timedelta(days=6)
        paginas = [pagina(0, rij(), rij(2, publicatieDatum="2026-12-19")),
                    pagina(1, rij(3, publicatieDatum="2026-12-19"),
                           rij(4, publicatieDatum="2026-12-18"))]
        with patch("tenderweek.bron.time.sleep"):
            self.assertEqual(len(list(week(grens, paginas.__getitem__))), 3)

    def test_afgebroken_inname_is_geen_week(self):
        for fout in [pagina(2, rij()), pagina(0), dict(pagina(0, rij()), numberOfElements=2)]:
            with self.assertRaises(ValueError):
                list(week(NU.date(), lambda n: fout))

    def test_alleen_open_opdrachten_en_techniek(self):
        for wijziging in [{"typePublicatie": {"code": "AGO"}},
                          {"typePublicatie": {"code": "MAC"}},
                          {"publicatiestatus": {"code": "ING"}},
                          {"isVroegtijdigeBeeindiging": True},
                          {"sluitingsDatum": None}, {"sluitingsDatum": "2026-12-25T09:00Z"},
                          {"publicatieDatum": "2026-12-18"}, {"publicatieDatum": "2026-12-26"},
                          {"aanbestedingNaam": "Kantoormeubilair"}]:
            with self.subTest(wijziging=wijziging):
                self.assertEqual(selecteer([rij(**wijziging)], NU), [])

    def test_rectificatie_en_intrekking_gaan_voor(self):
        nieuw = rij(2, typePublicatie={"code": "REC"}, sluitingsDatum="2027-02-01T11:00")
        self.assertEqual(selecteer([nieuw, rij()], NU)[0]["id"], "2")
        for einde in (rij(3, isVroegtijdigeBeeindiging=True), rij(3, typePublicatie={"code": "AGO"})):
            self.assertEqual(selecteer([rij(), einde, nieuw], NU), [])

    def test_tijdzone(self):
        self.assertEqual(lokaal("2027-06-01T09:00Z").hour, 11)
        self.assertEqual(lokaal("2027-01-01T09:00Z").hour, 10)
        self.assertIn("verstreken", termijn("2026-12-25T09:00", NU))
        with self.assertRaises(ValueError):
            lokaal("2027-01-01")


class Beoordeling(unittest.TestCase):
    def setUp(self):
        self.bron = selecteer([rij(tsenderNaam="Mercell")], NU)
        self.blad = invulblad(self.bron)
        self.blad["profiel"].update(bedrijf="Test", vakgebied_en_regio="E&W",
                                    zelfstandigheid_gecheckt_op=DAG, zelfstandig_mkb=True,
                                    bron_zelfstandigheid="Testcontrole")
        self.item = self.blad["opdrachten"][0]
        self.item.update(opnemen=True, open_gecheckt_op=DAG, actie="Controleer de planning.")

    def compleet(self):
        self.item.update(stukken_gecontroleerd=True, gunning="Prijs", waarde="€ 1",
                         eisen="Test", bronstuk="Test", afstand_en_aanrijtijd="Test",
                         controles=dict.fromkeys(CONTROLES, "voldoet"))

    def test_harde_eis_en_ontbrekende_bron(self):
        self.assertEqual(advies(self.item), "Controleren")
        self.compleet()
        self.assertEqual(advies(self.item), "Inschrijven")
        self.item["controles"]["storingsdienst"] = "voldoet niet"
        self.assertEqual(advies(self.item), "Overslaan")
        self.item["bronstuk"] = ""
        self.assertEqual(advies(self.item), "Controleren")

    def test_onbekend_blokkeert_groen(self):
        for veld, waarde in [("waarde", ""), ("waarde", ONBEKEND), ("gunning", "Onbekend"),
                             ("stukken_gecontroleerd", False), ("afstand_en_aanrijtijd", "")]:
            self.compleet()
            self.item[veld] = waarde
            self.assertEqual(advies(self.item), "Controleren")
        self.compleet()
        self.item["controles"]["certificaten"] = "onbekend"
        self.assertEqual(advies(self.item), "Controleren")

    def test_onbevestigde_zelfstandigheid(self):
        self.blad["profiel"]["zelfstandig_mkb"] = False
        with self.assertRaises(ValueError):
            beoordeel(self.bron, self.blad, NU)

    def test_ongeldige_beoordeling(self):
        for veld, waarde in [("vragen_tot", "2027-02-01T09:00"), ("actie", ""),
                             ("id", "2"), ("opnemen", False), ("open_gecheckt_op", ""),
                             ("controles", {})]:
            with self.subTest(veld=veld), self.assertRaises(ValueError):
                blad = dict(self.blad, opdrachten=[dict(self.item, **{veld: waarde})])
                beoordeel(self.bron, blad, NU)

    def test_sluiting_nogmaals_controleren(self):
        self.bron[0]["inschrijven_tot"] = NU.isoformat()
        with self.assertRaises(ValueError):
            beoordeel(self.bron, self.blad, NU)

    def test_bronvelden_zijn_leidend(self):
        self.item.update(titel="Anders", url="fout", inschrijven_tot="2099-01-01T00:00")
        selectie = beoordeel(self.bron, self.blad, NU)
        for veld in ("titel", "url", "inschrijven_tot"):
            self.assertEqual(selectie[0][veld], self.bron[0][veld])
        pdf = maak_pdf(self.blad["profiel"], selectie, NU)
        self.assertTrue(pdf.startswith(b"%PDF-"))
        self.assertIn(self.bron[0]["url"].encode(), pdf)

    def test_proef_geeft_nooit_inschrijfadvies(self):
        self.compleet()
        self.assertEqual(beoordeel(self.bron, self.blad, NU, intern=True)[0]["advies"], "Controleren")

    def test_steekproef_blijft_intern(self):
        with TemporaryDirectory() as pad:
            bestand = Path(pad) / "invoer.json"
            bestand.write_text(json.dumps(pagina(0, rij())))
            args = Namespace(taak="ophalen", map=Path(pad) / "privé", bron=bestand)
            uitvoeren(args, NU)
            with self.assertRaises(FileExistsError):
                uitvoeren(args, NU)
            args.taak = "rapport"
            with self.assertRaisesRegex(ValueError, "steekproef"):
                uitvoeren(args, NU)
            with self.assertRaisesRegex(ValueError, "verouderd"):
                uitvoeren(args, NU + timedelta(days=1))
            self.assertFalse((args.map / "voorselectie.pdf").exists())

    def test_twee_paginas_tot_klant_pdf(self):
        eerste = pagina(0, rij(), rij(2, kenmerk=2, typePublicatie={"code": "AGO"}))
        tweede = pagina(1, rij(3, kenmerk=3, publicatieDatum="2026-12-17"))
        antwoorden = [io.BytesIO(json.dumps(d).encode()) for d in (eerste, tweede)]
        with TemporaryDirectory() as pad, patch("tenderweek.bron.time.sleep"), \
                patch("tenderweek.bron.urlopen", side_effect=antwoorden) as web:
            args = Namespace(taak="ophalen", map=Path(pad) / "privé", bron=None)
            uitvoeren(args, NU)
            self.assertEqual(web.call_count, 2)
            self.assertIn("page=1&size=20", web.call_args.args[0].full_url)
            invulpad = args.map / "beoordeling.json"
            blad = json.loads(invulpad.read_text())
            self.assertEqual(len(blad["opdrachten"]), 1)
            blad["profiel"] = self.blad["profiel"]
            blad["opdrachten"][0].update(opnemen=True, open_gecheckt_op=DAG,
                                        actie="Bevestig de eisen voor de storingsdienst.")
            invulpad.write_text(json.dumps(blad))
            args.taak = "rapport"
            uitvoeren(args, NU)
            self.assertTrue((args.map / "voorselectie.pdf").read_bytes().startswith(b"%PDF-"))
            self.assertEqual(web.call_count, 2)

    def test_geen_uitvoer_in_repository(self):
        with self.assertRaisesRegex(ValueError, "buiten de repository"):
            uitvoeren(Namespace(map=Path(__file__).parent, taak="ophalen"), NU)
