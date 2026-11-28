# -*- coding: utf-8 -*-
"""
Générateur de planning de chantier (.xlsx).

Usage:
    python generer_planning.py <config.json> <sortie.xlsx>

Le fichier de config décrit le projet, le calendrier et les tâches. Voir le
schéma complet dans references/schema-config.md. Aucune formule n'est utilisée
(toutes les valeurs sont posées en dur), donc aucun recalcul LibreOffice n'est
nécessaire : le fichier est directement valide.
"""
import json
import sys
from datetime import date, timedelta

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

# ---------------------------------------------------------------- couleurs ---
DARK = "1F3A4D"
DARKTXT = "FFFFFF"
CONGES_FILL = "BFBFBF"
MILE_RED = "C0392B"
MILE_GREEN = "2E7D32"
LIGHT_ROW = "F4F6F8"

# Palette par numéro de lot (Lot 1 → index 0, etc.). Couleurs métier lisibles.
LOT_PALETTE = [
    "A6794C",  # 1  terre / gros œuvre
    "6A8D3F",  # 2  vert / bois
    "B5532A",  # 3  terre cuite / couverture
    "3E7CB1",  # 4  bleu / menuiseries alu
    "7E9AAE",  # 5  gris-bleu / plâtrerie
    "C99A2E",  # 6  ocre / technique
    "8E6BA8",  # 7  violet / peinture
    "5C6B73",  # 8  gris / VRD
    "4F8A8B",  # 9  sarcelle
    "B07AA1",  # 10 mauve
    "8C6D31",  # 11 bronze
    "5D7CA6",  # 12 acier
    "A05252",  # 13 brique
    "6B8E5A",  # 14 olive
]
GREY = "CFCFCF"     # installation, nettoyage, "tous lots"
GREEN = "2E7D32"    # MOE / réception

thin = Side(style="thin", color="BBBBBB")
BORD = Border(left=thin, right=thin, top=thin, bottom=thin)


def fill(c):
    return PatternFill("solid", fgColor=c)


def lot_color(lot):
    """Couleur d'un libellé de lot.

    'Lot N…' → palette par numéro (prioritaire, pour qu'un intitulé comme
    « Lot 12 Agencement » ou « Lot 6 Installations électriques » garde sa
    couleur de lot) ; libellés spéciaux sans numéro → gris (général) ou vert
    (MOE / réception) ; sinon couleur stable dérivée du libellé.
    """
    s = (lot or "").strip().lower()
    num = ""
    if s.startswith("lot"):
        for ch in s[3:]:
            if ch.isdigit():
                num += ch
            elif num:
                break
    if num:
        return LOT_PALETTE[(int(num) - 1) % len(LOT_PALETTE)]
    if any(k in s for k in ("moe", "récept", "recept", "aor", "opr")):
        return GREEN
    if any(k in s for k in ("gen", "gén", "tous", "install", "nettoy", "repli")):
        return GREY
    # repli : couleur stable à partir du libellé
    return LOT_PALETTE[sum(ord(c) for c in s) % len(LOT_PALETTE)]


def validate(cfg):
    """Contrôle la cohérence du config.json et renvoie la liste des erreurs."""
    errs = []
    for key in ("demarrage", "n_semaines", "taches"):
        if key not in cfg:
            errs.append(f"champ obligatoire manquant : '{key}'")
    if errs:
        return errs
    try:
        parse_d(cfg["demarrage"])
    except ValueError:
        errs.append(f"'demarrage' n'est pas une date ISO AAAA-MM-JJ : {cfg['demarrage']!r}")
    n = int(cfg["n_semaines"])
    if n < 1:
        errs.append("'n_semaines' doit être ≥ 1")
    for w in cfg.get("conges", []):
        if not 1 <= int(w) <= n:
            errs.append(f"semaine de congés S{w} hors de S1…S{n}")
    for i, tk in enumerate(cfg["taches"], start=1):
        ref = f"tâche n°{tk.get('n', i)}"
        if "sem_debut" not in tk or "sem_fin" not in tk:
            errs.append(f"{ref} : 'sem_debut' et 'sem_fin' sont obligatoires")
            continue
        sd, sf = int(tk["sem_debut"]), int(tk["sem_fin"])
        if not (1 <= sd <= sf <= n):
            errs.append(f"{ref} : S{sd}→S{sf} invalide (attendu 1 ≤ début ≤ fin ≤ {n}) "
                        "— augmenter 'n_semaines' ou corriger les semaines")
        av = tk.get("avancement", 0)
        if not isinstance(av, (int, float)) or not 0 <= av <= 1:
            errs.append(f"{ref} : 'avancement' doit être un nombre entre 0 et 1")
    for j in cfg.get("jalons", []):
        w = int(j.get("semaine", 0))
        if not 1 <= w <= n:
            errs.append(f"jalon {j.get('libelle', '?')!r} : semaine S{w} hors de S1…S{n}")
    return errs


def parse_d(v):
    if isinstance(v, date):
        return v
    return date.fromisoformat(str(v))


def dfr(d):
    return d.strftime("%d/%m/%Y")


def build(cfg, out):
    demarrage = parse_d(cfg["demarrage"])
    n_weeks = int(cfg["n_semaines"])
    conges = set(cfg.get("conges", []))
    # S1 = semaine (lundi) contenant la date de démarrage
    s1_monday = demarrage - timedelta(days=demarrage.weekday())
    monday = {w: s1_monday + timedelta(weeks=w - 1) for w in range(1, n_weeks + 1)}
    friday = {w: monday[w] + timedelta(days=4) for w in range(1, n_weeks + 1)}

    taches = cfg["taches"]
    jalons = cfg.get("jalons", [])

    wb = Workbook()

    # =================================================== FEUILLE 1 : PLANNING
    ws = wb.active
    ws.title = "Planning chantier"
    LEFT = ["N°", "Lot", "Entreprise", "Travaux", "Durée (sem.)", "Date début",
            "Date fin", "Sem. début", "Sem. fin", "Antériorité", "Avanc.", "Observations"]
    NL = len(LEFT)
    G0 = NL + 1
    last = G0 + n_weeks - 1

    for i, w in enumerate([4, 6.5, 16, 42, 7.5, 11, 11, 6.5, 6.5, 10, 7, 28], start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    for k in range(n_weeks):
        ws.column_dimensions[get_column_letter(G0 + k)].width = 4.6

    # titre
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=last)
    t = ws.cell(1, 1, "PLANNING DE CHANTIER — " + cfg.get("projet", ""))
    t.font = Font(name="Arial", size=13, bold=True, color=DARKTXT)
    t.fill = fill(DARK); t.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 24
    # méta
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=last)
    m = ws.cell(2, 1, cfg.get("sous_titre", f"Démarrage : {dfr(demarrage)}"))
    m.font = Font(name="Arial", size=9, italic=True, color="333333")
    m.fill = fill("E8EDF1"); m.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[2].height = 16
    ws.row_dimensions[3].height = 5

    H1, H2 = 4, 5
    for i, name in enumerate(LEFT, start=1):
        ws.merge_cells(start_row=H1, start_column=i, end_row=H2, end_column=i)
        c = ws.cell(H1, i, name)
        c.font = Font(name="Arial", size=9, bold=True, color=DARKTXT)
        c.fill = fill(DARK)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORD
    for w in range(1, n_weeks + 1):
        col = G0 + w - 1
        conge = w in conges
        top = ws.cell(H1, col, f"S{w}")
        bot = ws.cell(H2, col, monday[w].strftime("%d/%m"))
        for c, sz, b in ((top, 8, True), (bot, 7, False)):
            c.font = Font(name="Arial", size=sz, bold=b, color=("222222" if conge else "FFFFFF"))
            c.fill = fill(CONGES_FILL if conge else DARK)
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.border = BORD
    ws.row_dimensions[H1].height = 14
    ws.row_dimensions[H2].height = 13

    r = H2 + 1
    for tk in taches:
        lot = tk.get("lot", "")
        sd, sf = int(tk["sem_debut"]), int(tk["sem_fin"])
        base = LIGHT_ROW if (r % 2 == 0) else "FFFFFF"
        d_deb = parse_d(tk["date_debut"]) if tk.get("date_debut") else (
            demarrage if sd == 1 else monday[sd])
        d_fin = parse_d(tk["date_fin"]) if tk.get("date_fin") else friday[sf]
        duree_def = sum(1 for w in range(sd, sf + 1) if w not in conges)
        vals = [tk.get("n", ""), lot, tk.get("entreprise", "À désigner"),
                tk.get("travaux", ""), tk.get("duree", duree_def), d_deb, d_fin,
                f"S{sd}", f"S{sf}", tk.get("anteriorite", "-"),
                tk.get("avancement", 0), tk.get("observations", "")]
        for i, v in enumerate(vals, start=1):
            c = ws.cell(r, i, v)
            c.border = BORD; c.font = Font(name="Arial", size=9); c.fill = fill(base)
            if i in (1, 5, 8, 9):
                c.alignment = Alignment(horizontal="center", vertical="center")
            elif i in (6, 7):
                c.alignment = Alignment(horizontal="center", vertical="center")
                c.number_format = "DD/MM/YYYY"
            elif i == 11:
                c.alignment = Alignment(horizontal="center", vertical="center")
                c.number_format = "0%"
            else:
                c.alignment = Alignment(horizontal="left", vertical="center",
                                        wrap_text=(i in (4, 12)))
        col_lot = lot_color(lot)
        ws.cell(r, 2).fill = fill(col_lot)
        ws.cell(r, 2).font = Font(name="Arial", size=9, bold=True,
                                  color="333333" if col_lot == GREY else "FFFFFF")
        for w in range(1, n_weeks + 1):
            col = G0 + w - 1
            c = ws.cell(r, col)
            c.border = BORD
            if sd <= w <= sf:
                c.fill = fill(CONGES_FILL if w in conges else col_lot)
            else:
                c.fill = fill(CONGES_FILL if w in conges else base)
        ws.row_dimensions[r].height = 26
        r += 1

    # ligne jalons
    mr = r + 1
    ws.merge_cells(start_row=mr, start_column=1, end_row=mr, end_column=NL)
    jc = ws.cell(mr, 1, "JALONS")
    jc.font = Font(name="Arial", size=9, bold=True, color=DARKTXT)
    jc.alignment = Alignment(horizontal="center", vertical="center")
    for i in range(1, NL + 1):
        ws.cell(mr, i).fill = fill(DARK); ws.cell(mr, i).border = BORD
    for w in range(1, n_weeks + 1):
        c = ws.cell(mr, G0 + w - 1)
        c.fill = fill(CONGES_FILL if w in conges else "FFFFFF"); c.border = BORD
    for j in jalons:
        w = int(j["semaine"])
        typ = j.get("type", "cle")
        col = {"cle": MILE_RED, "reception": MILE_GREEN, "conges": "808080"}.get(typ, MILE_RED)
        c = ws.cell(mr, G0 + w - 1, "◆")
        c.font = Font(name="Arial", size=11, bold=True, color=col)
        c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[mr].height = 18

    # légende
    lr = mr + 2
    ws.cell(lr, 1, "LÉGENDE").font = Font(name="Arial", size=9, bold=True)
    seen, rr = [], lr + 1
    for tk in taches:
        lot = tk.get("lot", "")
        if lot and lot not in seen:
            seen.append(lot)
    for lot in seen:
        col = lot_color(lot)
        cc = ws.cell(rr, 2, lot)
        cc.fill = fill(col); cc.border = BORD
        cc.font = Font(name="Arial", size=8, bold=True,
                       color="333333" if col == GREY else "FFFFFF")
        cc.alignment = Alignment(horizontal="center")
        ws.cell(rr, 3, tk_label(taches, lot)).font = Font(name="Arial", size=8)
        rr += 1
    d = ws.cell(rr, 2, "◆"); d.font = Font(name="Arial", size=10, bold=True, color=MILE_RED)
    d.alignment = Alignment(horizontal="center")
    ws.cell(rr, 3, "Jalon clé (fin de gros œuvre, hors d'eau, hors d'air…)").font = Font(name="Arial", size=8)
    rr += 1
    d = ws.cell(rr, 2, "◆"); d.font = Font(name="Arial", size=10, bold=True, color=MILE_GREEN)
    d.alignment = Alignment(horizontal="center")
    ws.cell(rr, 3, "OPR / réception").font = Font(name="Arial", size=8)
    rr += 1
    ws.cell(rr, 2).fill = fill(CONGES_FILL); ws.cell(rr, 2).border = BORD
    ws.cell(rr, 3, "Semaine fermée (congés, intempéries provisionnées…)").font = Font(name="Arial", size=8)

    ws.freeze_panes = ws.cell(H2 + 1, G0)
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "1:5"

    # =================================================== FEUILLE 2 : JALONS
    wj = wb.create_sheet("Jalons")
    wj.merge_cells("A1:E1")
    wj["A1"] = "JALONS CLÉS DU CHANTIER"
    wj["A1"].font = Font(name="Arial", size=12, bold=True, color=DARKTXT)
    wj["A1"].fill = fill(DARK)
    wj["A1"].alignment = Alignment(horizontal="center", vertical="center")
    wj.row_dimensions[1].height = 22
    for i, h in enumerate(["Jalon", "Semaine", "Date prévue", "Date réelle", "Statut"], start=1):
        c = wj.cell(3, i, h)
        c.font = Font(name="Arial", size=10, bold=True, color=DARKTXT)
        c.fill = fill(DARK); c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = BORD
    rr = 4
    for j in jalons:
        wj.cell(rr, 1, j["libelle"]).font = Font(name="Arial", size=10, bold=True)
        wj.cell(rr, 2, f"S{j['semaine']}").alignment = Alignment(horizontal="center")
        dc = wj.cell(rr, 3, parse_d(j["date"]) if j.get("date") else None)
        dc.number_format = "DD/MM/YYYY"; dc.alignment = Alignment(horizontal="center")
        wj.cell(rr, 5, "○ à venir").alignment = Alignment(horizontal="center")
        for i in range(1, 6):
            wj.cell(rr, i).border = BORD
            if wj.cell(rr, i).font.size is None:
                wj.cell(rr, i).font = Font(name="Arial", size=10)
        rr += 1
    for col, w in zip("ABCDE", [32, 10, 14, 14, 14]):
        wj.column_dimensions[col].width = w

    # =================================================== FEUILLE 3 : NOTICE
    wn = wb.create_sheet("Notice & hypothèses")
    wn.column_dimensions["A"].width = 3
    wn.column_dimensions["B"].width = 110
    hyp = ["•|" + h for h in cfg.get("hypotheses", [])] or [
        "•|[à préciser] Aucune hypothèse propre au projet n'a été renseignée."]
    notice = cfg.get("notice", [
        "H1|NOTICE — HYPOTHÈSES DU PLANNING",
        f"|Démarrage : {dfr(demarrage)} • Durée prévisionnelle affichée : {n_weeks} semaines "
        "calendaires (S1 = semaine contenant la date de démarrage).",
        "|",
        "H2|Principes de calage",
        "•|Trame hebdomadaire (semaines lun.–ven.). Durées en semaines de travail, hors semaines fermées.",
        "•|Semaines grisées : fermeture du chantier (congés, intempéries provisionnées) telles que "
        "déclarées dans la configuration — à confirmer avec les entreprises.",
        "•|Durées et enchaînements estimés par la maîtrise d'œuvre à partir des pièces fournies : "
        "repères indicatifs, à valider par les entreprises et, le cas échéant, l'OPC.",
        "|",
        "H2|Hypothèses propres au projet",
        *hyp,
        "|",
        "H2|À transmettre pour fiabiliser",
        "→|Marchés / devis signés → noms d'entreprises et durées d'intervention réelles.",
        "→|Délais d'approvisionnement et de préparation (études d'exécution, visas, commandes).",
        "→|Comptes rendus de chantier → avancement et dates réelles.",
        "→|Contraintes : site occupé, phasage, coactivité, ordre imposé, date de réception visée.",
        "|",
        "H2|Mise à jour",
        "•|Document vivant : signaler un retard ou un lot terminé pour recaler les dates en cascade.",
    ])
    rr = 1
    for line in notice:
        tag, _, txt = line.partition("|")
        c = wn.cell(rr, 2, txt)
        if tag == "H1":
            c.font = Font(name="Arial", size=13, bold=True, color=DARKTXT)
            c.fill = fill(DARK)
            c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
            wn.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=2)
            wn.cell(rr, 1).fill = fill(DARK); wn.row_dimensions[rr].height = 24
        elif tag == "H2":
            c.font = Font(name="Arial", size=11, bold=True, color="1F3A4D")
        elif tag in ("•", "→"):
            t2 = wn.cell(rr, 1, tag)
            t2.font = Font(name="Arial", size=10, bold=True, color="1F3A4D")
            t2.alignment = Alignment(horizontal="center", vertical="top")
            c.font = Font(name="Arial", size=10)
            c.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        else:
            c.font = Font(name="Arial", size=10)
            c.alignment = Alignment(wrap_text=True, vertical="top")
        rr += 1

    wb.save(out)
    return len(taches), n_weeks, len(jalons)


def tk_label(taches, lot):
    """Renvoie une étiquette de légende pour un lot (1er 'travaux' tronqué)."""
    for tk in taches:
        if tk.get("lot") == lot:
            lab = tk.get("legende") or tk.get("travaux", "")
            return (lab[:45] + "…") if len(lab) > 46 else lab
    return ""


if __name__ == "__main__":
    # Console Windows (cp1252) : forcer l'UTF-8 pour les accents et les flèches.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 3:
        print("Usage: python generer_planning.py <config.json> <sortie.xlsx>")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        cfg = json.load(f)
    erreurs = validate(cfg)
    if erreurs:
        print("Configuration invalide :")
        for e in erreurs:
            print("  - " + e)
        sys.exit(2)
    nt, nw, nj = build(cfg, sys.argv[2])
    print(f"OK → {sys.argv[2]} | {nt} tâches, {nw} semaines, {nj} jalons")
