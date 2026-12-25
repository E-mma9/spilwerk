"""Druk een beoordeelde selectie af. Geen externe fonts, scripts of netwerkverkeer."""

from collections import Counter
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

import reportlab
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, PageTemplate, Paragraph, Spacer, Table, TableStyle,
)

from .beoordeling import ADVIEZEN, ONBEKEND
from .bron import lokaal

NAVY, TEAL, INKT, GRIJS = "#0F172A", "#0D9488", "#334155", "#475569"
KLEUR = {"Inschrijven": "#047857", "Controleren": "#A34A00", "Overslaan": "#475569"}
W, H = A4
MARGE = 38
BREEDTE = W - 2 * MARGE
MAANDEN = "jan feb mrt apr mei jun jul aug sep okt nov dec".split()


def datum(dt):
    return f"{dt.day} {MAANDEN[dt.month - 1]} {dt.year}"


def termijn(tekst, nu):
    if not tekst:
        return "Onbekend"
    dt = lokaal(tekst)
    return f"{datum(dt)} · {dt:%H.%M}" + (" (verstreken)" if dt <= nu else "")


def p(tekst, grootte=10, kleur=INKT, vet=False, rechts=False):
    stijl = ParagraphStyle("tekst", fontName="VeraBold" if vet else "Vera",
                           fontSize=grootte, leading=grootte * 1.36, textColor=HexColor(kleur),
                           alignment=TA_RIGHT if rechts else 0)
    return Paragraph(escape(tekst), stijl)


def tabel(rijen, breedtes, stijl, marge=5):
    return Table(rijen, colWidths=breedtes, style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), marge),
        ("BOTTOMPADDING", (0, 0), (-1, -1), marge),
        *stijl,
    ]))


def kaart(nummer, item, nu):
    status = item["advies"]
    accent = KLEUR[status]
    kop = f"{nummer:02d}   /   {item['opdrachtgever']}"
    if item["soort"] == "REC":
        kop += "   ·   Rectificatie"
    blok = [
        tabel([[p(kop, 9.5, NAVY, True), p(status.upper(), 9.5, accent, True, True)]],
              [BREEDTE - 134, 134], [
                  ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F1F5F9")),
                  ("LINEBEFORE", (0, 0), (0, 0), 3, HexColor(accent))], 7),
        Spacer(1, 7), p(item["titel"], 13, NAVY, True), Spacer(1, 6),
        tabel([[p("VRAGEN TOT", 8, GRIJS, True), p("INSCHRIJVEN TOT", 8, GRIJS, True)],
               [p(termijn(item["vragen_tot"], nu), 10, NAVY, True),
                p(termijn(item["inschrijven_tot"], nu), 10, NAVY, True)]],
              [BREEDTE / 2] * 2, [
                  ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F8FAFC")),
                  ("BOTTOMPADDING", (0, 0), (-1, 0), 0)], 4),
    ]
    velden = [("Waarde", item["waarde"] or ONBEKEND), ("Gunning", item["gunning"] or ONBEKEND),
              ("Harde eisen", item["eisen"] or "Nog te controleren in de stukken"),
              ("Reistijd en service", item["afstand_en_aanrijtijd"] or "Nog te controleren")]
    if not item["stukken_gecontroleerd"]:
        via = " via " + item["platform"] if item["platform"] else ""
        velden.append(("Stukken", f"Documentatie{via} — eerst opvragen/controleren"))
    if item["bronstuk"]:
        velden.append(("Onderbouwing", item["bronstuk"]))
    velden.append(("Volgende stap", item["actie"]))
    rijen = [[p(k, 9, GRIJS, True), p(v, 9.5, INKT)] for k, v in velden]
    blok.append(tabel(rijen, [133, BREEDTE - 133], [
        ("BACKGROUND", (0, -1), (-1, -1), HexColor("#E6F7F5"))], 3))
    # De URL en het nummer komen uit de bron, nooit uit vrij ingevulde rapporttekst.
    link = Paragraph(f'<link href="{item["url"]}">Open TenderNed   /   {item["id"]}</link>',
                     ParagraphStyle("bron", fontName="VeraBold", fontSize=9,
                                    textColor=HexColor("#08746C"), leading=13))
    blok.extend([Spacer(1, 6), link, Spacer(1, 12)])
    return KeepTogether(blok)


def maak_pdf(profiel, items, nu, intern=False):
    fonts = Path(reportlab.__file__).parent / "fonts"
    pdfmetrics.registerFont(TTFont("Vera", str(fonts / "Vera.ttf")))
    pdfmetrics.registerFont(TTFont("VeraBold", str(fonts / "VeraBd.ttf")))
    buffer = BytesIO()
    titel = "Interne proefselectie" if intern else "Persoonlijke voorselectie"
    doc = BaseDocTemplate(buffer, pagesize=A4, title=titel, author="Spilwerk")
    frame = Frame(MARGE, 53, BREEDTE, H - 132, leftPadding=0, rightPadding=0,
                  topPadding=0, bottomPadding=0)

    def pagina(c, doc):
        c.setFillColor(HexColor(NAVY))
        c.rect(0, H - 57, W, 57, fill=1, stroke=0)
        c.setFont("VeraBold", 12)
        c.setFillColorRGB(1, 1, 1)
        c.drawString(MARGE, H - 34, "SPILWERK")
        c.setFillColor(HexColor("#5EEAD4"))
        c.setFont("VeraBold", 8)
        c.drawString(MARGE + 88, H - 33, "TENDER INTELLIGENCE")
        c.drawRightString(W - MARGE, H - 33, datum(nu))
        c.setStrokeColor(HexColor("#CBD5E1"))
        c.line(MARGE, 44, W - MARGE, 44)
        c.setFont("Vera", 8)
        c.setFillColor(HexColor(GRIJS))
        c.drawString(MARGE, 27, "spilwerk.nl   /   " + (
            "Interne steekproef · geen klantadvies" if intern else "Voorselectie · controleer de laatste stukken op TenderNed"))
        c.drawRightString(W - MARGE, 27, f"{doc.page:02d}")

    doc.addPageTemplates(PageTemplate(id="week", frames=[frame], onPage=pagina))
    telling = Counter(i["advies"] for i in items)
    inhoud = [p(titel, 21, NAVY, True), Spacer(1, 4)]
    if not intern:
        inhoud.extend([p(profiel["bedrijf"], 12, NAVY, True), Spacer(1, 4)])
    inhoud.extend([
        p("Steekproef van TenderNed. Controleer de laatste stukken en het bedrijfsprofiel." if intern
          else profiel["vakgebied_en_regio"], 10, GRIJS),
        Spacer(1, 13),
        tabel([[p(f"{telling[a]}   {a}", 10, KLEUR[a], True) for a in ADVIEZEN]],
              [BREEDTE / 3] * 3, [("LINEABOVE", (0, 0), (-1, 0), 1.5, HexColor(TEAL))], 7),
        Spacer(1, 8),
    ])
    inhoud.extend(kaart(i, item, nu) for i, item in enumerate(items, 1))
    doc.build(inhoud)
    return buffer.getvalue()
