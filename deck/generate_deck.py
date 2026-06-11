#!/usr/bin/env python3
"""Génère le deck CIBYN — Diagnostic conversion & plan d'action (v1)."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# Palette inspirée de la marque (bandana rouge / écru / encre)
CREAM = RGBColor(0xFA, 0xF6, 0xEF)
RED = RGBColor(0xC0, 0x1E, 0x2E)
INK = RGBColor(0x1F, 0x1B, 0x16)
GREY = RGBColor(0x6E, 0x66, 0x5C)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

SW, SH = Inches(13.333), Inches(7.5)

prs = Presentation()
prs.slide_width = SW
prs.slide_height = SH
BLANK = prs.slide_layouts[6]


def add_slide(bg=CREAM):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = bg
    return s


def txt(slide, left, top, width, height, lines, size=16, color=INK, bold=False,
        align=PP_ALIGN.LEFT, space_after=6, font="Georgia"):
    """lines: str ou liste de (texte, opts dict)."""
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    if isinstance(lines, str):
        lines = [(lines, {})]
    first = True
    for text, opts in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = opts.get("align", align)
        p.space_after = Pt(opts.get("space_after", space_after))
        p.level = opts.get("level", 0)
        r = p.add_run()
        r.text = text
        f = r.font
        f.size = Pt(opts.get("size", size))
        f.bold = opts.get("bold", bold)
        f.color.rgb = opts.get("color", color)
        f.name = opts.get("font", font)
    return box


def band(slide, top=Inches(0.55), label=""):
    """Bandeau rouge fin + titre de slide."""
    bar = slide.shapes.add_shape(1, Inches(0.6), top + Inches(0.62), Inches(0.85), Pt(4))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RED
    bar.line.fill.background()
    txt(slide, Inches(0.6), top, Inches(12), Inches(0.7), label, size=27, bold=True,
        color=INK, font="Georgia")


def table(slide, left, top, width, rows, col_widths=None, header_bg=RED,
          size=13, header_size=13):
    n_rows, n_cols = len(rows), len(rows[0])
    shape = slide.shapes.add_table(n_rows, n_cols, left, top, width, Inches(0.4 * n_rows))
    t = shape.table
    if col_widths:
        total = sum(col_widths)
        for i, w in enumerate(col_widths):
            t.columns[i].width = Emu(int(width * w / total))
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = t.cell(ri, ci)
            cell.text = str(val)
            cell.fill.solid()
            cell.fill.fore_color.rgb = header_bg if ri == 0 else WHITE
            for p in cell.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(header_size if ri == 0 else size)
                    r.font.bold = ri == 0
                    r.font.color.rgb = WHITE if ri == 0 else INK
                    r.font.name = "Calibri"
    return t


def bullets(items, size=16, gap=8):
    out = []
    for it in items:
        if isinstance(it, tuple):
            head, body = it
            out.append(("●  " + head, {"size": size, "bold": True, "space_after": 2}))
            if body:
                out.append((body, {"size": size - 2, "color": GREY, "space_after": gap,
                                   "font": "Calibri"}))
        else:
            out.append(("●  " + it, {"size": size, "space_after": gap}))
    return out


# ---------------------------------------------------------------- 1. Cover
s = add_slide()
shape = s.shapes.add_shape(1, 0, 0, SW, Inches(0.35))
shape.fill.solid(); shape.fill.fore_color.rgb = RED; shape.line.fill.background()
shape = s.shapes.add_shape(1, 0, SH - Inches(0.35), SW, Inches(0.35))
shape.fill.solid(); shape.fill.fore_color.rgb = RED; shape.line.fill.background()
txt(s, Inches(1), Inches(2.1), Inches(11.3), Inches(1.2),
    "CALL IT BY YOUR NAME", size=46, bold=True, align=PP_ALIGN.CENTER)
txt(s, Inches(1), Inches(3.25), Inches(11.3), Inches(0.8),
    "Conversion e-shop : diagnostic & plan d'action", size=26, color=RED,
    align=PP_ALIGN.CENTER, bold=True)
txt(s, Inches(1), Inches(4.4), Inches(11.3), Inches(1.2), [
    ("Suite à notre échange du 29 avril — best practices Shopify, sans bullshit.",
     {"size": 16, "color": GREY, "align": PP_ALIGN.CENTER, "font": "Calibri"}),
    ("Tom Benabou — juin 2026", {"size": 14, "color": GREY, "align": PP_ALIGN.CENTER,
                                 "font": "Calibri"}),
])

# ---------------------------------------------------------------- 2. TL;DR
s = add_slide()
band(s, label="L'essentiel en 5 points")
txt(s, Inches(0.7), Inches(1.6), Inches(12), Inches(5.5), bullets([
    ("Le problème est concentré au checkout, pas en amont.",
     "Finalisation paiement : 34 % (2025) → 28 % (2026). Trafic et mise au panier tiennent. "
     "Manque à gagner : ~1 650 commandes soit ≈ 400 k€ sur janvier–avril."),
    ("La cause n°1 : les frais découverts trop tard, avec un seuil de gratuité hors de portée.",
     "US : 35 $ + taxes révélés à la saisie de l'adresse ; livraison offerte à 450 $ pour un "
     "panier moyen de 300 $ (1,5×) — le seuil n'incite plus, il décourage."),
    ("Les plus gros leviers ne nécessitent PAS Shopify Plus.",
     "Transparence des frais, jauge panier, seuil recalibré, réassurance, Alma/Klarna visibles : "
     "tout se fait sur votre plan actuel, dans le thème."),
    ("Rien ne se pilote tant que GA4 n'est pas réparé.",
     "Funnel par device/pays impossible aujourd'hui ; chaque débat (Plus, prix US, Global-e) "
     "reste idéologique sans source de vérité."),
    ("Shopify Plus, prix US, Global-e : des équations à tester, pas des religions.",
     "Break-even Plus ≈ +0,2 pt de finalisation ; prix US à tester par segment ; Global-e à "
     "garder mais sous pression, dossier de décision avant octobre."),
], size=17, gap=12))

# ---------------------------------------------------------------- 3. Chiffres clés
s = add_slide()
band(s, label="Vos chiffres (janvier → 28 avril, vs 2025)")
table(s, Inches(0.7), Inches(1.7), Inches(8.4), [
    ["Métrique", "2025", "2026 YTD", "Δ"],
    ["Conversion visiteur → achat", "1,05 %", "0,92 %", "−12 %"],
    ["Visiteur → checkout atteint", "~3,3 %", "~3,3 %", "stable"],
    ["Checkout atteint → payé", "34 %", "28 %", "−6 pts"],
    ["Volume YTD", "—", "26 540 → 7 455", "—"],
], col_widths=[3.4, 1.1, 1.4, 1.1])
txt(s, Inches(9.4), Inches(1.75), Inches(3.4), Inches(3.5), [
    ("Contexte", {"size": 15, "bold": True, "color": RED}),
    ("80 % du trafic est mobile, dont 90 % iPhone.", {"size": 13, "font": "Calibri",
                                                      "space_after": 8}),
    ("Refonte site (mars) très DA, peu UX ; Global-e depuis octobre ; nouveau presta "
     "acquisition depuis novembre.", {"size": 13, "font": "Calibri", "space_after": 8}),
    ("CA ~3–3,5 M€ en 2025, 2026 en forte croissance (mars : ~900 k€ avec les −20 % "
     "anniversaire).", {"size": 13, "font": "Calibri"}),
])
txt(s, Inches(0.7), Inches(4.6), Inches(11.9), Inches(2.2), [
    ("La lecture qui compte", {"size": 18, "bold": True, "color": RED, "space_after": 6}),
    ("Les clientes arrivent, ajoutent au panier et entrent dans le checkout comme avant. "
     "C'est entre « checkout atteint » et « payé » que 6 points se sont évaporés — le moment "
     "exact où les frais, les taxes et le manque de réassurance deviennent visibles.",
     {"size": 16, "font": "Calibri"}),
])

# ---------------------------------------------------------------- 4. Par pays
s = add_slide()
band(s, label="Par pays : une baisse généralisée — donc des causes transverses")
table(s, Inches(0.7), Inches(1.7), Inches(8.2), [
    ["Pays", "2025", "2026", "Δ", "Note"],
    ["US", "31 %", "27,5 %", "−3,5 pts", "1er marché — Global-e, livraison 35 $"],
    ["France", "39 %", "35 %", "−4 pts", "SANS Global-e"],
    ["UK", "39,3 %", "31,7 %", "−7,6 pts", "Plus gros décrochage"],
    ["Japon", "23,1 %", "19,3 %", "−3,8 pts", "3e marché, volume ×2"],
], col_widths=[1.0, 0.8, 0.8, 1.0, 3.2])
txt(s, Inches(0.7), Inches(4.35), Inches(12), Inches(2.6), [
    ("Ce que ça nous dit", {"size": 18, "bold": True, "color": RED, "space_after": 6}),
    ("●  La France baisse aussi, sans Global-e ni frais surprises → la refonte de mars et le "
     "déficit de réassurance jouent partout.", {"size": 15, "font": "Calibri", "space_after": 6}),
    ("●  US/Japon cumulent en plus le choc frais/taxes tardif → leurs baisses via Global-e ne "
     "sont pas un paradoxe, c'est un problème d'affichage en amont, pas de checkout technique.",
     {"size": 15, "font": "Calibri", "space_after": 6}),
    ("●  UK : seuils retravaillés avec Global-e en cours d'année (« ça va mieux depuis ») — "
     "preuve que le levier seuil fonctionne quand on s'en occupe.",
     {"size": 15, "font": "Calibri"}),
])

# ---------------------------------------------------------------- 5. Diagnostic
s = add_slide()
band(s, label="Diagnostic — 4 causes, par ordre d'impact probable")
txt(s, Inches(0.7), Inches(1.55), Inches(6.0), Inches(5.3), bullets([
    ("1. Frais & taxes révélés trop tard (US, JP)",
     "35 $ + state taxes apparaissent au refresh de l'adresse. C'est le moment du drop."),
    ("2. Seuil de gratuité mal calibré",
     "450 $ pour un AOV de 300 $ (1,5×). Best practice : ~1,1–1,2× l'AOV. Et aucune jauge "
     "« plus que X $ » au panier."),
], size=16, gap=10))
txt(s, Inches(6.9), Inches(1.55), Inches(6.0), Inches(5.3), bullets([
    ("3. Frictions mobiles post-refonte + réassurance invisible",
     "Refonte jugée « DA mais pas UX », jamais auditée en conversion, sur 80 % de trafic "
     "mobile. Retours, délais, paiement fractionné : actifs mais cachés."),
    ("4. Pas de source de vérité (GA4 cassé)",
     "Cause aggravante : impossible d'isoler le drop par device/étape/pays. Les débats restent "
     "idéologiques."),
], size=16, gap=10))
txt(s, Inches(0.7), Inches(5.3), Inches(12), Inches(1.8), [
    ("Non-causes probables (ne pas sur-investir)", {"size": 16, "bold": True, "color": RED,
                                                    "space_after": 4}),
    ("Le checkout Shopify lui-même (standard, robuste, connu des clientes) · le nombre de "
     "champs (Shop Pay / Apple Pay couvrent) · la peur du paiement en ligne (clientèle digitale) "
     "· les retours produits (3–4 %).", {"size": 14, "font": "Calibri", "color": GREY}),
])

# ---------------------------------------------------------------- 6. Le plan
s = add_slide()
band(s, label="Le plan : 3 vagues, du gratuit vers le structurel")
data = [
    ("VAGUE 1 — Mesurer", "Semaines 1–2 · coût ≈ 0",
     "Retagging GA4 (funnel device × pays × étape) · events « choix pays / refresh frais » · "
     "Microsoft Clarity sur mobile · reporting hebdo 1 page · activer l'accès Shopify proposé."),
    ("VAGUE 2 — Quick wins", "Semaines 2–6 · sans Shopify Plus",
     "Frais annoncés tôt (bandeau, PDP, panier) · jauge « plus que X $ » + cross-sell 1-clic · "
     "seuil US 450 → ~330–350 $ · réassurance sobre type Fusalp · widgets Alma / Klarna."),
    ("VAGUE 3 — Structurel", "Mois 2+ · sur preuves",
     "Décision Shopify Plus sur ROI mesuré (essai 2 mois au bon moment) · test prix US par "
     "segment · Global-e sous pression + dossier décision avant octobre · audit du stack d'apps."),
]
top = Inches(1.6)
for i, (t1, t2, body) in enumerate(data):
    card = s.shapes.add_shape(1, Inches(0.7), top, Inches(11.9), Inches(1.72))
    card.fill.solid(); card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = RED; card.line.width = Pt(1)
    txt(s, Inches(1.0), top + Inches(0.12), Inches(11.3), Inches(0.5), [
        (t1 + "   ", {"size": 17, "bold": True, "color": RED}),
        (t2, {"size": 12, "color": GREY, "font": "Calibri"}),
    ], space_after=0)
    txt(s, Inches(1.0), top + Inches(0.78), Inches(11.3), Inches(0.9), body,
        size=13, font="Calibri")
    top += Inches(1.92)

# ---------------------------------------------------------------- 7. Vague 2 zoom
s = add_slide()
band(s, label="Zoom vague 2 — tuer l'effet surprise, rassurer, faciliter")
txt(s, Inches(0.7), Inches(1.55), Inches(6.0), Inches(5.5), bullets([
    ("Annoncer les frais tôt, partout",
     "Bandeau géolocalisé « Livraison US 35 $ — offerte dès X $ », rappel sous le prix en PDP "
     "et dans le panier. Personne ne doit découvrir les 35 $ à l'adresse."),
    ("Jauge + cross-sell pour franchir le seuil",
     "« Plus que 60 $ pour la livraison offerte » + accessoires en 1 clic (pochettes, bandanas, "
     "trousses). Et on corrige les recos absurdes (lingettes avec une robe)."),
    ("Seuil US recalibré : 450 → ~330–350 $",
     "≈1,1–1,2× l'AOV. Revue pays par pays avec coût logistique et marge (méthodo slide suivante)."),
], size=15, gap=9))
txt(s, Inches(6.9), Inches(1.55), Inches(6.0), Inches(5.5), bullets([
    ("Réassurance sobre, niveau marque",
     "Sous le récap panier + PDP : retours 14 j, délais par zone, paiement sécurisé, « brodé "
     "main à Paris ». Référence : Fusalp — discret, premium, efficace."),
    ("Paiement fractionné enfin visible",
     "Widgets on-site Alma (FR/EU) et Klarna (US/UK) sur PDP + panier : « ou 3× 113 € sans "
     "frais ». Avec un AOV de 200–300, c'est LE débloqueur d'achat."),
    ("Mini-audit UX mobile post-refonte",
     "Checklist iPhone panier → checkout, nourrie par les replays Clarity : vitesse, sticky CTA, "
     "drawer, champs."),
], size=15, gap=9))

# ---------------------------------------------------------------- 8. Seuil méthodo
s = add_slide()
band(s, label="Le seuil de livraison gratuite : méthode de calibrage")
table(s, Inches(0.7), Inches(1.65), Inches(11.9), [
    ["Étape", "Quoi", "Source"],
    ["1", "Distribution des paniers par pays : où est la masse vs le seuil actuel ?", "Shopify"],
    ["2", "Coût logistique réel + marge brute → seuil plancher acceptable", "DAF / Global-e"],
    ["3", "Cible initiale ~1,1–1,2 × AOV pays (US : ~330–350 $)", "Best practice"],
    ["4", "Test séquentiel 2–3 semaines par variante — PAS d'A/B split sur les prix", "—"],
    ["5", "KPI : finalisation checkout, AOV, marge contributive (pas la conversion seule)", "Reporting hebdo"],
], col_widths=[0.6, 6.4, 1.8])
txt(s, Inches(0.7), Inches(4.75), Inches(11.9), Inches(2.2), [
    ("Pourquoi séquentiel et pas A/B ?", {"size": 16, "bold": True, "color": RED,
                                          "space_after": 4}),
    ("Le point de Nicolas est juste : une cliente qui voit 450 $ sur mobile puis 350 $ sur "
     "desktop le soir, c'est de la défiance gratuite. Sur des prix et des seuils, on teste par "
     "périodes, par pays — propre et lisible. L'A/B se réserve aux messages non sensibles.",
     {"size": 14, "font": "Calibri"}),
    ("Bonus : la jauge panier amplifie mécaniquement l'effet du nouveau seuil sur l'AOV.",
     {"size": 14, "font": "Calibri", "color": GREY}),
])

# ---------------------------------------------------------------- 9. Shopify Plus
s = add_slide()
band(s, label="Shopify Plus : l'équation (et la réponse à la question de Flore)")
txt(s, Inches(0.7), Inches(1.55), Inches(6.1), Inches(5.4), [
    ("L'équation ROI", {"size": 17, "bold": True, "color": RED, "space_after": 6}),
    ("●  Surcoût : ~+2 000 €/mois ≈ 25 k€/an (Plus ~2 300–2 500 $/mois vs Advanced ~350).",
     {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  ~80 k sessions checkout/an : +1 pt de finalisation ≈ +800 commandes ≈ +190 k€ de CA.",
     {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  Break-even ≈ +0,2 pt. Atteignable — mais uniquement si on a des choses à mettre dans "
     "le checkout (réassurance, BNPL, upsell, Pixels) et une mesure fiable pour le prouver.",
     {"size": 14, "font": "Calibri", "space_after": 10}),
    ("Conclusion : pas avant les vagues 1–2. Ensuite, l'essai devient une expérience à ~0 €.",
     {"size": 15, "bold": True}),
])
txt(s, Inches(7.0), Inches(1.55), Inches(5.9), Inches(5.4), [
    ("« Si on redescend sur Advanced, on perd quoi ? »", {"size": 17, "bold": True,
                                                          "color": RED, "space_after": 6}),
    ("●  Rien n'est supprimé, mais tout l'exclusif Plus se DÉSACTIVE : customisations checkout, "
     "branding, blocs, Functions checkout, Pixels avancés → retour au checkout standard.",
     {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  La config reste stockée : un re-upgrade réactive l'essentiel, on ne repart pas de zéro.",
     {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  Tout ce qui est hors checkout (thème, PDP, panier, widgets) ne dépend pas de Plus : "
     "acquis quoi qu'il arrive.", {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  À faire confirmer par écrit par le support Shopify dans le cadre de l'offre 2 mois.",
     {"size": 14, "font": "Calibri", "color": GREY}),
])

# ---------------------------------------------------------------- 10. Prix US & Global-e
s = add_slide()
band(s, label="Prix US & Global-e : tester, presser, décider")
txt(s, Inches(0.7), Inches(1.55), Inches(6.0), Inches(5.4), [
    ("Prix US : +17 % vs +30 %", {"size": 17, "bold": True, "color": RED, "space_after": 6}),
    ("●  Le concurrent à +30 % finance son seuil agressif avec la marge. Vous n'avez jamais "
     "testé — ne tranchez pas à l'instinct.", {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  Test d'élasticité par segment (ex. nouveautés à +22–25 %) via un outil de price "
     "testing (Intelligems) ou en séquentiel par collection.",
     {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  KPI : marge totale (volume × marge unitaire), pas la conversion seule.",
     {"size": 14, "font": "Calibri"}),
])
txt(s, Inches(6.9), Inches(1.55), Inches(6.0), Inches(5.4), [
    ("Global-e : garder, sous contrainte de résultats", {"size": 17, "bold": True,
                                                         "color": RED, "space_after": 6}),
    ("●  Irremplaçable court terme à votre taille (douanes US, Japon, devises).",
     {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  Exiger : QBR trimestriel, benchmarks de leur portefeuille, séance de travail seuils "
     "par pays, chiffrage de leur valeur incrémentale vs 6–8 % du CA.",
     {"size": 14, "font": "Calibri", "space_after": 6}),
    ("●  Dossier de décision avant l'échéance d'octobre : alternatives (Shopify Managed "
     "Markets, Zonos, DDP transporteur), coût total, risques opérationnels.",
     {"size": 14, "font": "Calibri"}),
])

# ---------------------------------------------------------------- 11. Apps
s = add_slide()
band(s, label="Shortlist d'apps (plan actuel — à valider en veille)")
table(s, Inches(0.7), Inches(1.6), Inches(11.9), [
    ["Besoin", "Pistes d'apps", "Indication"],
    ["Réparer GA4 / tracking", "Analyzify · Littledata", "one-shot + abo léger"],
    ["Voir les frictions mobiles", "Microsoft Clarity (gratuit) · Hotjar", "0 €"],
    ["Jauge livraison offerte + bandeau", "Essential Free Shipping Upsell · Hextom", "~10–30 $/mois"],
    ["Cross-sell / upsell panier", "Rebuy Smart Cart · UpCart · ReConvert (post-achat)", "% ou ~30–100 $/mois"],
    ["BNPL visible", "Alma on-site (FR/EU) · Klarna On-site messaging (US/UK)", "inclus"],
    ["Analytics checkout", "PrettyDamnQuick (cité au call)", "à chiffrer"],
    ["A/B tests prix & seuils", "Intelligems · nouvelle app A/B Shopify (gratuite)", "à chiffrer"],
    ["Avis clients", "Judge.me · Loox (si stratégie avis assumée)", "~15–35 $/mois"],
], col_widths=[2.6, 4.6, 1.8], size=12, header_size=13)
txt(s, Inches(0.7), Inches(6.45), Inches(11.9), Inches(0.8),
    "Règle d'or côté stack : une app = un KPI + un owner, sinon on coupe. (Et Joor ~11 k$ se "
    "juge sur le canal wholesale B2B, pas sur l'e-shop.)", size=13, color=GREY, font="Calibri")

# ---------------------------------------------------------------- 12. Benchmarks
s = add_slide()
band(s, label="À copier sans complexe")
txt(s, Inches(0.7), Inches(1.6), Inches(12), Inches(5.2), bullets([
    ("Fusalp — la réassurance premium",
     "Sous le récap de commande : paiement sécurisé, retours, délais. Sobre, aligné marque. "
     "C'est exactement votre registre."),
    ("The Bradery — le checkout le plus rodé de la place",
     "Équipe dev dédiée au checkout, réassurance et mécaniques d'urgence partout. À étudier "
     "pour s'inspirer, pas pour tout répliquer (modèle ventes privées)."),
    ("Les cosmétiques « agressives » — l'art du panier",
     "Avis clients qui défilent sous le total, express checkout, upsell sous le sous-total. "
     "Vous n'irez pas aussi loin, mais la jauge + cross-sell 1-clic, si."),
    ("Votre concurrent direct (+30 % US)",
     "Sa top line finance son seuil de livraison. À surveiller : prix, seuils, réassurance, "
     "vitesse mobile — grille de veille trimestrielle simple."),
], size=16, gap=11))

# ---------------------------------------------------------------- 13. Next steps
s = add_slide()
band(s, label="Next steps — qui fait quoi")
table(s, Inches(0.7), Inches(1.6), Inches(11.9), [
    ["Quand", "Action", "Qui"],
    ["Cette semaine", "Accès Shopify (collaborateur) + exports conversion par étape/pays/device", "Nicolas"],
    ["Cette semaine", "Brancher Microsoft Clarity (gratuit, 10 min)", "Flore"],
    ["S1–S2", "Finir le retagging GA4 (devis presta si besoin) + reporting hebdo v1", "Flore (+ presta)"],
    ["S2–S4", "Bandeau frais géolocalisé · jauge panier · widgets Alma/Klarna · réassurance", "Flore + intégrateur"],
    ["S3–S4", "Nouveau seuil US ~330–350 $ (test séquentiel) + distribution paniers par pays", "Flore + Tom"],
    ["S4+", "Relecture chiffres avec Eva · simulation Plus affinée · préparation dossier Global-e", "Tom"],
], col_widths=[1.6, 6.2, 1.8], size=12, header_size=13)
txt(s, Inches(0.7), Inches(5.7), Inches(11.9), Inches(1.3), [
    ("Objectif réaliste : revenir vers 32–34 % de finalisation d'ici la fin de l'été.",
     {"size": 17, "bold": True, "color": RED, "space_after": 4}),
    ("Soit, en rythme annuel, ≈ +0,8 à +1,2 M€ de CA brut au volume actuel — sans un euro de "
     "média en plus.", {"size": 14, "font": "Calibri"}),
])

prs.save("CIBYN_Conversion_Diagnostic_Plan_Action_v1.pptx")
print("OK —", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
