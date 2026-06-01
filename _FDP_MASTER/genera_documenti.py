# FdP -- Project Factory
# Script generazione documenti: PDF e Excel
# Eseguire dalla cartella: la-fabbrica-dei-progetti

import os
from pathlib import Path

BASE = Path(r"C:\Users\vince\la-fabbrica-dei-progetti")

# ─────────────────────────────────────────────
# EXCEL — openpyxl
# ─────────────────────────────────────────────

from openpyxl import Workbook
from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                              GradientFill)
from openpyxl.utils import get_column_letter

FDP_BLUE   = "1B3A6B"
FDP_ORANGE = "E8681A"
FDP_LIGHT  = "F7F8FA"
FDP_DARK   = "2D2D2D"
WHITE      = "FFFFFF"
GREEN      = "2ECC71"
YELLOW     = "F39C12"
RED        = "E74C3C"

def hdr(ws, row, col, value, bold=True, bg=FDP_BLUE, fg=WHITE, size=11):
    c = ws.cell(row=row, column=col, value=value)
    c.font = Font(name="Calibri", bold=bold, color=fg, size=size)
    c.fill = PatternFill("solid", fgColor=bg)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    return c

def cell(ws, row, col, value="", bold=False, bg=WHITE, fg=FDP_DARK,
         align="left", formula=False, num_fmt=None):
    c = ws.cell(row=row, column=col, value=value)
    c.font = Font(name="Calibri", bold=bold, color=fg, size=10)
    c.fill = PatternFill("solid", fgColor=bg)
    c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=True)
    if num_fmt:
        c.number_format = num_fmt
    return c

def thin_border():
    s = Side(style="thin", color="CCCCCC")
    return Border(left=s, right=s, top=s, bottom=s)

def apply_border(ws, min_row, max_row, min_col, max_col):
    for r in range(min_row, max_row + 1):
        for c in range(min_col, max_col + 1):
            ws.cell(r, c).border = thin_border()

def footer_row(ws, row, text, ncols=8):
    ws.merge_cells(start_row=row, start_column=1,
                   end_row=row, end_column=ncols)
    c = ws.cell(row=row, column=1, value=text)
    c.font = Font(name="Calibri", italic=True, color="888888", size=8)
    c.alignment = Alignment(horizontal="center")


# ══════════════════════════════════════════════
# 1. BUDGET TEMPLATE
# ══════════════════════════════════════════════
def crea_budget(path: Path, nome_progetto: str, codice: str):
    wb = Workbook()
    ws = wb.active
    ws.title = "Budget"
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 32
    for col in ["B","C","D","E"]:
        ws.column_dimensions[col].width = 18

    # Titolo
    ws.merge_cells("A1:E1")
    t = ws.cell(1, 1, f"BUDGET DI PROGETTO — {nome_progetto.upper()} ({codice})")
    t.font = Font(name="Calibri", bold=True, color=WHITE, size=13)
    t.fill = PatternFill("solid", fgColor=FDP_BLUE)
    t.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    ws.merge_cells("A2:E2")
    sub = ws.cell(2, 1, "FdP — Project Factory  |  Piano finanziario operativo")
    sub.font = Font(name="Calibri", color=WHITE, size=9)
    sub.fill = PatternFill("solid", fgColor=FDP_ORANGE)
    sub.alignment = Alignment(horizontal="center")

    # Intestazioni
    headers = ["CATEGORIA / VOCE DI SPESA", "BUDGET PREVISTO (€)",
               "SPESO (€)", "RESIDUO (€)", "NOTE"]
    for i, h in enumerate(headers, 1):
        hdr(ws, 3, i, h, size=10)
    ws.row_dimensions[3].height = 22

    # Categorie e voci
    categorie = [
        ("1. RISORSE UMANE", [
            "1.1 Personale interno (ore × tariffa)",
            "1.2 Consulenti esterni",
            "1.3 Collaboratori occasionali",
        ]),
        ("2. ACQUISTI E FORNITURE", [
            "2.1 Materiali e consumabili",
            "2.2 Attrezzature (< €500)",
            "2.3 Software / Licenze",
        ]),
        ("3. SERVIZI ESTERNI", [
            "3.1 Marketing e comunicazione",
            "3.2 Servizi legali e contabili",
            "3.3 Sviluppo web / tech",
        ]),
        ("4. TRASFERTE", [
            "4.1 Trasporti",
            "4.2 Vitto e alloggio",
        ]),
        ("5. ALTRI COSTI", [
            "5.1 Spese bancarie",
            "5.2 Assicurazioni",
            "5.3 Varie",
        ]),
    ]

    row = 4
    subtot_rows = []
    for cat_name, voci in categorie:
        # Riga categoria
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=1)
        c = ws.cell(row, 1, cat_name)
        c.font = Font(name="Calibri", bold=True, color=WHITE, size=10)
        c.fill = PatternFill("solid", fgColor="2C4F8A")
        c.alignment = Alignment(vertical="center")
        for col in range(2, 6):
            ws.cell(row, col).fill = PatternFill("solid", fgColor="2C4F8A")
        ws.row_dimensions[row].height = 18
        row += 1

        voce_start = row
        for voce in voci:
            cell(ws, row, 1, voce, bg="F0F4FA")
            cell(ws, row, 2, 0, bg=WHITE, align="right", num_fmt='€#,##0.00')
            cell(ws, row, 3, 0, bg=WHITE, align="right", num_fmt='€#,##0.00')
            # Residuo = Previsto - Speso
            ws.cell(row, 4).value = f"=B{row}-C{row}"
            ws.cell(row, 4).number_format = '€#,##0.00'
            ws.cell(row, 4).font = Font(name="Calibri", size=10)
            ws.cell(row, 4).alignment = Alignment(horizontal="right")
            cell(ws, row, 5, "", bg=FDP_LIGHT)
            ws.row_dimensions[row].height = 16
            row += 1

        # Subtotale categoria
        cell(ws, row, 1, f"Subtotale {cat_name.split('.')[1].strip()}", bold=True, bg="DCE6F1")
        ws.cell(row, 2).value = f"=SUM(B{voce_start}:B{row-1})"
        ws.cell(row, 2).number_format = '€#,##0.00'
        ws.cell(row, 2).font = Font(bold=True, size=10)
        ws.cell(row, 2).alignment = Alignment(horizontal="right")
        ws.cell(row, 3).value = f"=SUM(C{voce_start}:C{row-1})"
        ws.cell(row, 3).number_format = '€#,##0.00'
        ws.cell(row, 3).font = Font(bold=True, size=10)
        ws.cell(row, 3).alignment = Alignment(horizontal="right")
        ws.cell(row, 4).value = f"=B{row}-C{row}"
        ws.cell(row, 4).number_format = '€#,##0.00'
        ws.cell(row, 4).font = Font(bold=True, size=10)
        ws.cell(row, 4).alignment = Alignment(horizontal="right")
        ws.cell(row, 1).fill = PatternFill("solid", fgColor="DCE6F1")
        for col in [2,3,4,5]:
            ws.cell(row, col).fill = PatternFill("solid", fgColor="DCE6F1")
        subtot_rows.append(row)
        ws.row_dimensions[row].height = 18
        row += 1
        row += 1  # riga vuota

    # Contingency
    hdr(ws, row, 1, "6. CONTINGENCY (10%)", bg="5C7A9E", size=10)
    ws.cell(row, 2).value = f"=SUM({','.join(f'B{r}' for r in subtot_rows)})*0.10"
    ws.cell(row, 2).number_format = '€#,##0.00'
    ws.cell(row, 2).font = Font(bold=True, size=10, color=WHITE)
    ws.cell(row, 2).fill = PatternFill("solid", fgColor="5C7A9E")
    ws.cell(row, 2).alignment = Alignment(horizontal="right")
    for col in [3,4,5]:
        ws.cell(row, col).fill = PatternFill("solid", fgColor="5C7A9E")
    cont_row = row
    ws.row_dimensions[row].height = 20
    row += 2

    # TOTALE GENERALE
    for col in range(1, 6):
        ws.cell(row, col).fill = PatternFill("solid", fgColor=FDP_ORANGE)
    ws.cell(row, 1).value = "TOTALE GENERALE"
    ws.cell(row, 1).font = Font(bold=True, color=WHITE, size=12)
    ws.cell(row, 1).alignment = Alignment(vertical="center")
    ws.cell(row, 2).value = f"=SUM({','.join(f'B{r}' for r in subtot_rows)})+B{cont_row}"
    ws.cell(row, 2).number_format = '€#,##0.00'
    ws.cell(row, 2).font = Font(bold=True, color=WHITE, size=12)
    ws.cell(row, 2).alignment = Alignment(horizontal="right")
    ws.cell(row, 3).value = f"=SUM(C{subtot_rows[0]}:C{subtot_rows[-1]})"
    ws.cell(row, 3).number_format = '€#,##0.00'
    ws.cell(row, 3).font = Font(bold=True, color=WHITE, size=12)
    ws.cell(row, 3).alignment = Alignment(horizontal="right")
    ws.cell(row, 4).value = f"=B{row}-C{row}"
    ws.cell(row, 4).number_format = '€#,##0.00'
    ws.cell(row, 4).font = Font(bold=True, color=WHITE, size=12)
    ws.cell(row, 4).alignment = Alignment(horizontal="right")
    ws.row_dimensions[row].height = 24

    row += 3
    footer_row(ws, row, "FdP — Project Factory | Documento finanziario riservato | v1.0")

    wb.save(path)
    print(f"  ✓ Budget: {path.name}")


# ══════════════════════════════════════════════
# 2. P&L PREVISIONALE
# ══════════════════════════════════════════════
def crea_pl(path: Path, nome_progetto: str, codice: str):
    wb = Workbook()
    ws = wb.active
    ws.title = "P&L Previsionale"
    ws.sheet_view.showGridLines = False

    mesi = ["Gen","Feb","Mar","Apr","Mag","Giu","Lug","Ago","Set","Ott","Nov","Dic","TOTALE"]
    ws.column_dimensions["A"].width = 30
    for i in range(len(mesi)):
        ws.column_dimensions[get_column_letter(i+2)].width = 11

    ws.merge_cells(f"A1:{get_column_letter(len(mesi)+1)}1")
    t = ws.cell(1,1, f"CONTO ECONOMICO PREVISIONALE — {nome_progetto.upper()} ({codice})")
    t.font = Font(bold=True, color=WHITE, size=12)
    t.fill = PatternFill("solid", fgColor=FDP_BLUE)
    t.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 26

    ws.merge_cells(f"A2:{get_column_letter(len(mesi)+1)}2")
    sub = ws.cell(2,1,"FdP — Project Factory  |  Anno 1 — scenario realistico")
    sub.font = Font(color=WHITE, size=9)
    sub.fill = PatternFill("solid", fgColor=FDP_ORANGE)
    sub.alignment = Alignment(horizontal="center")

    # Header mesi
    hdr(ws, 3, 1, "VOCE", size=9)
    for i, m in enumerate(mesi):
        bg = FDP_ORANGE if m == "TOTALE" else FDP_BLUE
        hdr(ws, 3, i+2, m, bg=bg, size=9)
    ws.row_dimensions[3].height = 20

    sezioni = [
        ("RICAVI", "2ECC71", [
            "Vendite prodotti/servizi",
            "Abbonamenti / Ricavi ricorrenti",
            "Altri ricavi",
        ]),
        ("COSTI VARIABILI", "E74C3C", [
            "Costo del venduto",
            "Commissioni / Provvigioni",
            "Costi di acquisizione clienti",
        ]),
        ("COSTI FISSI", FDP_ORANGE, [
            "Personale",
            "Affitti e utenze",
            "Marketing",
            "Software e abbonamenti",
            "Consulenze",
            "Varie",
        ]),
    ]

    row = 4
    ricavi_rows = []
    cv_rows = []
    cf_rows = []

    for sez_name, sez_color, voci in sezioni:
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=len(mesi)+1)
        c = ws.cell(row, 1, sez_name)
        c.font = Font(bold=True, color=WHITE, size=10)
        c.fill = PatternFill("solid", fgColor=sez_color)
        c.alignment = Alignment(horizontal="center")
        ws.row_dimensions[row].height = 18
        row += 1

        for voce in voci:
            ws.cell(row, 1, voce).font = Font(size=9)
            ws.cell(row, 1).fill = PatternFill("solid", fgColor=FDP_LIGHT)
            for col in range(2, len(mesi)+1):
                ws.cell(row, col).value = 0
                ws.cell(row, col).number_format = '€#,##0'
                ws.cell(row, col).font = Font(size=9)
                ws.cell(row, col).alignment = Alignment(horizontal="right")
            # Totale colonna
            last_data_col = len(mesi)
            ws.cell(row, last_data_col+1).value = f"=SUM({get_column_letter(2)}{row}:{get_column_letter(last_data_col)}{row})"
            ws.cell(row, last_data_col+1).number_format = '€#,##0'
            ws.cell(row, last_data_col+1).font = Font(bold=True, size=9)
            ws.cell(row, last_data_col+1).fill = PatternFill("solid", fgColor="FFF2CC")
            ws.cell(row, last_data_col+1).alignment = Alignment(horizontal="right")
            if sez_name == "RICAVI": ricavi_rows.append(row)
            elif sez_name == "COSTI VARIABILI": cv_rows.append(row)
            else: cf_rows.append(row)
            ws.row_dimensions[row].height = 15
            row += 1
        row += 1

    # Margine lordo
    def totale_row(label, rows_list, bg_color, r):
        for col in range(1, len(mesi)+2):
            ws.cell(r, col).fill = PatternFill("solid", fgColor=bg_color)
        ws.cell(r, 1, label).font = Font(bold=True, color=WHITE, size=10)
        ws.cell(r, 1).fill = PatternFill("solid", fgColor=bg_color)
        ws.cell(r, 1).alignment = Alignment(vertical="center")
        for col in range(2, len(mesi)+2):
            ws.cell(r, col).value = f"=SUM({','.join(f'{get_column_letter(col)}{rr}' for rr in rows_list)})"
            ws.cell(r, col).number_format = '€#,##0'
            ws.cell(r, col).font = Font(bold=True, color=WHITE, size=10)
            ws.cell(r, col).fill = PatternFill("solid", fgColor=bg_color)
            ws.cell(r, col).alignment = Alignment(horizontal="right")
        ws.row_dimensions[r].height = 22

    totale_row("TOTALE RICAVI", ricavi_rows, "27AE60", row); tot_ricavi = row; row += 1
    totale_row("TOTALE COSTI VARIABILI", cv_rows, "C0392B", row); tot_cv = row; row += 1

    # Margine lordo
    for col in range(1, len(mesi)+2):
        ws.cell(row, col).fill = PatternFill("solid", fgColor="2980B9")
    ws.cell(row, 1, "MARGINE LORDO").font = Font(bold=True, color=WHITE, size=10)
    ws.cell(row, 1).fill = PatternFill("solid", fgColor="2980B9")
    for col in range(2, len(mesi)+2):
        ws.cell(row, col).value = f"={get_column_letter(col)}{tot_ricavi}-{get_column_letter(col)}{tot_cv}"
        ws.cell(row, col).number_format = '€#,##0'
        ws.cell(row, col).font = Font(bold=True, color=WHITE, size=10)
        ws.cell(row, col).fill = PatternFill("solid", fgColor="2980B9")
        ws.cell(row, col).alignment = Alignment(horizontal="right")
    marg_lordo = row; row += 1

    totale_row("TOTALE COSTI FISSI", cf_rows, C := "8E44AD", row); tot_cf = row; row += 1

    # EBITDA
    for col in range(1, len(mesi)+2):
        ws.cell(row, col).fill = PatternFill("solid", fgColor=FDP_ORANGE)
    ws.cell(row, 1, "EBITDA (RISULTATO OPERATIVO)").font = Font(bold=True, color=WHITE, size=11)
    ws.cell(row, 1).fill = PatternFill("solid", fgColor=FDP_ORANGE)
    for col in range(2, len(mesi)+2):
        ws.cell(row, col).value = f"={get_column_letter(col)}{marg_lordo}-{get_column_letter(col)}{tot_cf}"
        ws.cell(row, col).number_format = '€#,##0'
        ws.cell(row, col).font = Font(bold=True, color=WHITE, size=11)
        ws.cell(row, col).fill = PatternFill("solid", fgColor=FDP_ORANGE)
        ws.cell(row, col).alignment = Alignment(horizontal="right")
    ws.row_dimensions[row].height = 24
    row += 3
    footer_row(ws, row, "FdP — Project Factory | Documento finanziario riservato | v1.0", len(mesi)+1)

    wb.save(path)
    print(f"  ✓ P&L: {path.name}")


# ══════════════════════════════════════════════
# 3. PIANO DI PROGETTO + MILESTONE TRACKER
# ══════════════════════════════════════════════
def crea_piano(path: Path, nome_progetto: str, codice: str):
    wb = Workbook()

    # ── Scheda 1: Milestone Tracker ──
    ws = wb.active
    ws.title = "Milestone Tracker"
    ws.sheet_view.showGridLines = False

    ws.column_dimensions["A"].width = 5
    ws.column_dimensions["B"].width = 28
    ws.column_dimensions["C"].width = 22
    ws.column_dimensions["D"].width = 14
    ws.column_dimensions["E"].width = 14
    ws.column_dimensions["F"].width = 12
    ws.column_dimensions["G"].width = 12
    ws.column_dimensions["H"].width = 20

    ws.merge_cells("A1:H1")
    t = ws.cell(1,1, f"PIANO DI PROGETTO — MILESTONE TRACKER | {nome_progetto.upper()} ({codice})")
    t.font = Font(bold=True, color=WHITE, size=12); t.fill = PatternFill("solid", fgColor=FDP_BLUE)
    t.alignment = Alignment(horizontal="center", vertical="center"); ws.row_dimensions[1].height = 26

    headers = ["#","MILESTONE / DELIVERABLE","RESPONSABILE","DATA PREVISTA","DATA REALE","% AVANZ.","STATUS","NOTE"]
    for i,h in enumerate(headers,1): hdr(ws,3,i,h,size=9)
    ws.row_dimensions[3].height = 20

    stati = ["🟢 On Track","🟡 At Risk","🔴 Off Track","✅ Completato","⏸️ In pausa"]
    for r in range(4,20):
        alt = "EBF5FB" if r % 2 == 0 else WHITE
        for col in range(1,9):
            ws.cell(r,col).fill = PatternFill("solid", fgColor=alt)
            ws.cell(r,col).font = Font(size=9)
        ws.cell(r,1).alignment = Alignment(horizontal="center")
        ws.cell(r,4).number_format = 'DD/MM/YYYY'
        ws.cell(r,5).number_format = 'DD/MM/YYYY'
        ws.cell(r,6).number_format = '0%'
        ws.row_dimensions[r].height = 16

    # ── Scheda 2: Risk Register ──
    ws2 = wb.create_sheet("Risk Register")
    ws2.sheet_view.showGridLines = False
    ws2.column_dimensions["A"].width = 5
    ws2.column_dimensions["B"].width = 30
    ws2.column_dimensions["C"].width = 14
    ws2.column_dimensions["D"].width = 14
    ws2.column_dimensions["E"].width = 14
    ws2.column_dimensions["F"].width = 22
    ws2.column_dimensions["G"].width = 16
    ws2.column_dimensions["H"].width = 14

    ws2.merge_cells("A1:H1")
    t2 = ws2.cell(1,1, f"RISK REGISTER | {nome_progetto.upper()} ({codice})")
    t2.font = Font(bold=True, color=WHITE, size=12); t2.fill = PatternFill("solid", fgColor=FDP_BLUE)
    t2.alignment = Alignment(horizontal="center", vertical="center"); ws2.row_dimensions[1].height = 26

    rh = ["#","RISCHIO","PROBABILITÀ","IMPATTO","PRIORITÀ","STRATEGIA MITIGAZIONE","RESPONSABILE","STATO"]
    for i,h in enumerate(rh,1): hdr(ws2,3,i,h,size=9)
    ws2.row_dimensions[3].height = 20
    for r in range(4,15):
        alt = "FDEDEC" if r % 2 == 0 else WHITE
        for col in range(1,9):
            ws2.cell(r,col).fill = PatternFill("solid", fgColor=alt)
            ws2.cell(r,col).font = Font(size=9)
        ws2.row_dimensions[r].height = 18

    wb.save(path)
    print(f"  ✓ Piano: {path.name}")


# ══════════════════════════════════════════════
# 4. KPI DASHBOARD
# ══════════════════════════════════════════════
def crea_kpi(path: Path, nome_progetto: str, codice: str):
    wb = Workbook()
    ws = wb.active
    ws.title = "KPI Dashboard"
    ws.sheet_view.showGridLines = False

    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 18
    ws.column_dimensions["C"].width = 18
    ws.column_dimensions["D"].width = 18
    ws.column_dimensions["E"].width = 12
    ws.column_dimensions["F"].width = 20

    ws.merge_cells("A1:F1")
    t = ws.cell(1,1, f"KPI DASHBOARD — {nome_progetto.upper()} ({codice})")
    t.font = Font(bold=True, color=WHITE, size=13); t.fill = PatternFill("solid", fgColor=FDP_BLUE)
    t.alignment = Alignment(horizontal="center", vertical="center"); ws.row_dimensions[1].height = 28

    ws.merge_cells("A2:F2")
    sub = ws.cell(2,1,"Aggiornamento mensile — semafori RAG (Verde=On Track / Giallo=At Risk / Rosso=Off Track)")
    sub.font = Font(color=WHITE, size=9); sub.fill = PatternFill("solid", fgColor=FDP_ORANGE)
    sub.alignment = Alignment(horizontal="center")

    headers = ["KPI","TARGET","VALORE ATTUALE","VARIAZIONE","STATUS","NOTE"]
    for i,h in enumerate(headers,1): hdr(ws,3,i,h,size=9)
    ws.row_dimensions[3].height = 20

    categorie_kpi = [
        ("📊 KPI FINANZIARI", ["Ricavi (€)","Costi totali (€)","Margine lordo (%)","Cash disponibile (€)","MRR / ARR (€)"]),
        ("📈 KPI COMMERCIALI", ["Nuovi clienti","Tasso conversione (%)","Valore medio ordine (€)","Clienti attivi totali","Churn rate (%)"]),
        ("⚙️ KPI OPERATIVI", ["Milestone completate / totali","% avanzamento progetto","Issue aperte","SLA rispettato (%)","NPS / soddisfazione cliente"]),
        ("📱 KPI DIGITALI", ["Follower social (tot)","Visite sito/mese","Tasso apertura email (%)","Lead generati/mese","Conversioni sito (%)"]),
    ]

    row = 4
    for cat_name, kpis in categorie_kpi:
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=6)
        c = ws.cell(row,1, cat_name)
        c.font = Font(bold=True, color=WHITE, size=10)
        c.fill = PatternFill("solid", fgColor="2C4F8A")
        c.alignment = Alignment(horizontal="center"); ws.row_dimensions[row].height = 18; row += 1
        for kpi in kpis:
            alt = "EBF5FB" if row % 2 == 0 else WHITE
            ws.cell(row,1,kpi).font = Font(size=9); ws.cell(row,1).fill = PatternFill("solid", fgColor=alt)
            for col in range(2,7):
                ws.cell(row,col).fill = PatternFill("solid", fgColor=alt)
                ws.cell(row,col).font = Font(size=9)
                ws.cell(row,col).alignment = Alignment(horizontal="center")
            ws.row_dimensions[row].height = 16; row += 1
        row += 1

    footer_row(ws, row+1, "FdP — Project Factory | Dashboard operativa | v1.0")
    wb.save(path)
    print(f"  ✓ KPI Dashboard: {path.name}")


# ══════════════════════════════════════════════
# 5. PIANO EDITORIALE SOCIAL
# ══════════════════════════════════════════════
def crea_piano_editoriale(path: Path, nome_progetto: str, codice: str):
    wb = Workbook()
    ws = wb.active
    ws.title = "Piano Editoriale"
    ws.sheet_view.showGridLines = False

    cols = {"A":8,"B":14,"C":20,"D":16,"E":22,"F":22,"G":16,"H":16,"I":16,"J":14}
    for col, w in cols.items():
        ws.column_dimensions[col].width = w

    ws.merge_cells("A1:J1")
    t = ws.cell(1,1, f"PIANO EDITORIALE — {nome_progetto.upper()} ({codice})")
    t.font = Font(bold=True, color=WHITE, size=12); t.fill = PatternFill("solid", fgColor=FDP_BLUE)
    t.alignment = Alignment(horizontal="center", vertical="center"); ws.row_dimensions[1].height = 26

    ws.merge_cells("A2:J2")
    sub = ws.cell(2,1,"FdP — Project Factory  |  Pianificazione contenuti mensile")
    sub.font = Font(color=WHITE, size=9); sub.fill = PatternFill("solid", fgColor=FDP_ORANGE)
    sub.alignment = Alignment(horizontal="center")

    headers = ["#","DATA","PIATTAFORMA","FORMATO","TITOLO / TEMA","COPY / TESTO","VISUAL","HASHTAG","STATUS","RISULTATI"]
    for i,h in enumerate(headers,1): hdr(ws,3,i,h,size=9)
    ws.row_dimensions[3].height = 20

    piattaforme = ["Instagram","LinkedIn","TikTok","Newsletter","Blog","Facebook"]
    formati = ["Post","Reel","Story","Carosello","Articolo","Email"]
    stati = ["📝 Da fare","🎨 In produzione","✅ Pubblicato","📊 Analizzato"]

    for r in range(4, 34):
        alt = "F0F8FF" if r % 2 == 0 else WHITE
        for col in range(1,11):
            ws.cell(r,col).fill = PatternFill("solid", fgColor=alt)
            ws.cell(r,col).font = Font(size=9)
            ws.cell(r,col).alignment = Alignment(vertical="center", wrap_text=True)
        ws.cell(r,2).number_format = 'DD/MM/YYYY'
        ws.row_dimensions[r].height = 18

    row = 35
    footer_row(ws, row, "FdP — Project Factory | Piano editoriale mensile | v1.0", 10)
    wb.save(path)
    print(f"  ✓ Piano Editoriale: {path.name}")


# ══════════════════════════════════════════════
# PDF — reportlab
# ══════════════════════════════════════════════
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, HRFlowable, PageBreak)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY

FDP_BLUE_RGB  = colors.HexColor("#1B3A6B")
FDP_ORANGE_RGB= colors.HexColor("#E8681A")
FDP_LIGHT_RGB = colors.HexColor("#F7F8FA")
FDP_DARK_RGB  = colors.HexColor("#2D2D2D")

def build_pdf(path: Path, title: str, subtitle: str, sections: list):
    """
    sections: lista di tuple (heading, content)
    content può essere: stringa, lista di stringhe (bullets), lista di liste (tabella)
    """
    doc = SimpleDocTemplate(
        str(path), pagesize=A4,
        leftMargin=2.5*cm, rightMargin=2.5*cm,
        topMargin=2.5*cm, bottomMargin=2.5*cm
    )

    styles = getSampleStyleSheet()
    s_title = ParagraphStyle("FdPTitle", fontSize=18, leading=22,
        textColor=colors.white, fontName="Helvetica-Bold", alignment=TA_CENTER)
    s_sub = ParagraphStyle("FdPSub", fontSize=10, leading=14,
        textColor=colors.white, fontName="Helvetica", alignment=TA_CENTER)
    s_h1 = ParagraphStyle("FdPH1", fontSize=13, leading=16,
        textColor=colors.white, fontName="Helvetica-Bold", spaceAfter=2)
    s_h2 = ParagraphStyle("FdPH2", fontSize=11, leading=14,
        textColor=FDP_BLUE_RGB, fontName="Helvetica-Bold", spaceBefore=8, spaceAfter=4)
    s_body = ParagraphStyle("FdPBody", fontSize=9.5, leading=14,
        textColor=FDP_DARK_RGB, fontName="Helvetica", spaceAfter=4, alignment=TA_JUSTIFY)
    s_bullet = ParagraphStyle("FdPBullet", fontSize=9.5, leading=13,
        textColor=FDP_DARK_RGB, fontName="Helvetica",
        leftIndent=14, firstLineIndent=-10, spaceAfter=2)
    s_footer = ParagraphStyle("FdPFooter", fontSize=7.5, leading=10,
        textColor=colors.HexColor("#888888"), fontName="Helvetica-Oblique", alignment=TA_CENTER)

    story = []

    # Cover block
    cover_data = [[Paragraph(title, s_title)], [Paragraph(subtitle, s_sub)]]
    cover_table = Table(cover_data, colWidths=[16*cm])
    cover_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), FDP_BLUE_RGB),
        ("TOPPADDING", (0,0), (-1,-1), 14),
        ("BOTTOMPADDING", (0,0), (-1,-1), 14),
        ("LEFTPADDING", (0,0), (-1,-1), 12),
        ("RIGHTPADDING", (0,0), (-1,-1), 12),
        ("ROWBACKGROUNDS", (0,0), (-1,-1), [FDP_BLUE_RGB, FDP_ORANGE_RGB]),
    ]))
    story.append(cover_table)
    story.append(Spacer(1, 0.5*cm))

    for (heading, content) in sections:
        # Sezione header
        h_table = Table([[Paragraph(heading, s_h1)]], colWidths=[16*cm])
        h_table.setStyle(TableStyle([
            ("BACKGROUND",(0,0),(-1,-1), FDP_BLUE_RGB),
            ("TOPPADDING",(0,0),(-1,-1),5),
            ("BOTTOMPADDING",(0,0),(-1,-1),5),
            ("LEFTPADDING",(0,0),(-1,-1),10),
            ("RIGHTPADDING",(0,0),(-1,-1),10),
        ]))
        story.append(h_table)
        story.append(Spacer(1, 0.2*cm))

        if isinstance(content, str):
            for para in content.split("\n"):
                if para.strip():
                    story.append(Paragraph(para.strip(), s_body))
        elif isinstance(content, list):
            if content and isinstance(content[0], list):
                # Tabella
                col_w = 16*cm / len(content[0])
                t = Table(content, colWidths=[col_w]*len(content[0]), repeatRows=1)
                t.setStyle(TableStyle([
                    ("BACKGROUND",(0,0),(-1,0), FDP_BLUE_RGB),
                    ("TEXTCOLOR",(0,0),(-1,0), colors.white),
                    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
                    ("FONTSIZE",(0,0),(-1,-1), 8.5),
                    ("FONTNAME",(0,1),(-1,-1),"Helvetica"),
                    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white, colors.HexColor("#EBF5FB")]),
                    ("GRID",(0,0),(-1,-1), 0.3, colors.HexColor("#CCCCCC")),
                    ("TOPPADDING",(0,0),(-1,-1),4),
                    ("BOTTOMPADDING",(0,0),(-1,-1),4),
                    ("LEFTPADDING",(0,0),(-1,-1),6),
                    ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                    ("WORDWRAP",(0,0),(-1,-1),True),
                ]))
                story.append(t)
            else:
                # Bullets
                for item in content:
                    story.append(Paragraph(f"• {item}", s_bullet))
        story.append(Spacer(1, 0.3*cm))

    # Footer
    story.append(HRFlowable(width="100%", thickness=0.5, color=FDP_ORANGE_RGB))
    story.append(Spacer(1, 0.1*cm))
    story.append(Paragraph("FdP — Project Factory  |  fdpfactory.it  |  Vincenzo Cesino", s_footer))

    doc.build(story)
    print(f"  ✓ PDF: {path.name}")


# ══════════════════════════════════════════════
# GENERAZIONE DOCUMENTI PER PROGETTO
# ══════════════════════════════════════════════
progetti = [
    ("P001_PRINTMAST",        "Printmast",          "P001"),
    ("P002_POCKET_OFFICE",    "Pocket Office",       "P002"),
    ("P003_MAGLIETTA_CALZINO","Maglietta e Calzino", "P003"),
    ("P004_BETTING_SYSTEM",   "Betting System",      "P004"),
]

print("\n🏭 FdP — Project Factory | Generazione documenti\n")

for folder, nome, codice in progetti:
    print(f"\n📁 {codice} — {nome}")
    base_proj = BASE / folder

    # Excel finanziari
    crea_budget(base_proj / "06_FINANZIARIO" / f"Budget_{codice}_{nome.replace(' ','_')}.xlsx", nome, codice)
    crea_pl(base_proj / "06_FINANZIARIO" / f"PL_Previsionale_{codice}.xlsx", nome, codice)

    # Piano di progetto
    crea_piano(base_proj / "02_PIANO" / f"Piano_Progetto_{codice}.xlsx", nome, codice)

    # KPI Dashboard
    crea_kpi(base_proj / "08_MONITORAGGIO" / f"KPI_Dashboard_{codice}.xlsx", nome, codice)

    # Piano editoriale (solo per progetti con social)
    if codice in ["P001","P002","P003"]:
        crea_piano_editoriale(base_proj / "04_COMUNICAZIONE" / f"Piano_Editoriale_{codice}.xlsx", nome, codice)

    # PDF Scheda progetto
    md_path = base_proj / "README.md"
    if md_path.exists():
        txt = md_path.read_text(encoding="utf-8")
        build_pdf(
            base_proj / f"Scheda_Progetto_{codice}_{nome.replace(' ','_')}.pdf",
            f"{nome} ({codice})",
            "FdP — Project Factory  |  Scheda progetto",
            [("Documento di riferimento progetto",
              "Questo documento è la scheda ufficiale del progetto all'interno di FdP — Project Factory.\n"
              "Per il dettaglio completo consultare il README.md e le sottocartelle dedicate.\n"
              f"Progetto: {nome} — Codice: {codice}")]
        )

# PDF documenti master FdP
print("\n📄 Documenti master FdP")

build_pdf(
    BASE / "_FDP_MASTER" / "00_CHARTER" / "FdP_Charter.pdf",
    "FdP — Project Factory",
    "Documento Fondativo (Charter)  |  Versione 1.0  |  14 maggio 2026",
    [
        ("1. Missione",
         "La Fabbrica dei Progetti è un laboratorio permanente di progettazione strategica che trasforma idee in realtà strutturate.\n"
         "Operiamo come ufficio progetti internazionale, applicando metodologie di project management di standard europeo per supportare la nascita, lo sviluppo e la crescita di iniziative imprenditoriali, creative, sociali e istituzionali.\n"
         '"Ogni idea merita una struttura. Ogni struttura merita un progetto."'),
        ("2. Visione",
         "Diventare un punto di riferimento riconosciuto per la progettazione di qualità in ambito europeo e internazionale, "
         "capace di accompagnare individui, startup, PMI ed enti pubblici dall'idea all'esecuzione, con rigore metodologico e approccio umano."),
        ("3. Valori Fondanti",
         [["Valore","Descrizione"],
          ["Rigore","Ogni documento, piano e analisi rispetta standard professionali verificabili"],
          ["Concretezza","Nessuna idea rimane astratta: tutto viene tradotto in azioni, tempi, responsabilità"],
          ["Internazionalità","Approccio, linguaggio e metodologie allineati agli standard europei e internazionali"],
          ["Inclusività","Ogni tipologia di progetto è benvenuta: dall'idea creativa al bando europeo"],
          ["Continuità","FdP segue il progetto dall'ideazione allo sviluppo, senza abbandoni di percorso"]]),
        ("4. Modello Operativo",
         ["IDEAZIONE: raccolta idea, analisi fattibilità, definizione del problema",
          "PROGETTAZIONE: Business Plan, piano finanziario, struttura organizzativa, comunicazione",
          "REALIZZAZIONE: avvio operativo, monitoraggio KPI, gestione rischi, reportistica",
          "SVILUPPO: scale-up, internazionalizzazione, accesso a finanziamenti EU"]),
        ("5. Team Agenti FdP",
         [["Agente","Ruolo","Come attivare"],
          ["Marco PM","Project Manager","Attiva Marco PM — [progetto]"],
          ["Elena Writer","Redattrice Istituzionale","Attiva Elena Writer — [documento]"],
          ["Luca Social","Social & Comunicazione","Attiva Luca Social — [progetto]"],
          ["Sofia CFO","Analista Finanziaria","Attiva Sofia CFO — [progetto]"]]),
        ("6. Portfolio Attivo",
         [["Codice","Progetto","Settore","Stato"],
          ["P001","Printmast","Stampa & Comunicazione","Attivo"],
          ["P002","Pocket Office","SaaS / Tech","In sviluppo"],
          ["P003","MARÒ (Maglietta e Calzino)","Fashion / Brand Napoletano","In sviluppo"],
          ["P004","Betting System","Tech / Data Analysis","In sviluppo"]]),
    ]
)

build_pdf(
    BASE / "_FDP_MASTER" / "05_COMMERCIALE" / "Catalogo_Servizi_FdP.pdf",
    "FdP — Project Factory",
    "Catalogo Servizi  |  Offerta Commerciale  |  2026",
    [
        ("Chi siamo",
         "FdP — Project Factory è un ufficio di progettazione strategica internazionale fondato da Vincenzo Cesino, "
         "senior project manager con 15 anni di esperienza in controllo di gestione, finanza e project management istituzionale.\n"
         "Background: Confindustria Cultura (Milano), Associazione Italiana Editori, bandi europei come lead PM e financial report manager.\n"
         "Offriamo a chi ha un'idea ma non gli strumenti la struttura metodologica e il supporto operativo per trasformarla in un progetto concreto."),
        ("Due tracce di servizio",
         [["Traccia","Nome","Descrizione","Adatta a"],
          ["A","Fee for Service","Scope definito, tariffa fissa o oraria. Cliente mantiene 100% proprietà.","Clienti con budget, progetti delimitati"],
          ["B","Equity Partnership","FdP entra come co-fondatore. Nessun compenso immediato. In cambio: quota capitale.","Idee ad alto potenziale, fondatori senza budget"]]),
        ("Pacchetti Fee (Traccia A)",
         [["Pacchetto","Contenuto","Investimento","Durata"],
          ["1. Brief & Concept","Project Brief + SWOT + Stakeholder map","€400 – €600","5–7 gg"],
          ["2. Business Plan","BP completo + piano finanziario + risk assessment","€1.800 – €3.000","15–20 gg"],
          ["3. Lancio Completo","Pacchetti 1+2 + brand + comunicazione + kick-off","€3.500 – €5.500","25–35 gg"],
          ["4. Bando Europeo","Candidatura completa + LFM + budget EU","Fee + 4–7% success fee","Variabile"],
          ["5. PM Retainer","PM dedicato mensile — 8/16/30h","€600 – €1.900/mese","Min. 3 mesi"]]),
        ("Processo di lavoro",
         ["DISCOVERY CALL (30 min — gratuita): capire il progetto, valutare la traccia",
          "PROPOSTA FORMALE: scope, deliverable, tempi, investimento",
          "LETTERA DI INTENTI: firmata prima di iniziare qualsiasi lavoro",
          "KICK-OFF: raccolta materiali, briefing approfondito",
          "ESECUZIONE: aggiornamenti periodici e milestone condivise",
          "CONSEGNA & REVISIONE: max 2 round inclusi",
          "FOLLOW-UP: PM retainer o chiusura"]),
        ("Termini generali",
         ["Pagamento: 50% all'accettazione, 50% alla consegna",
          "Revisioni incluse: 2 per ogni deliverable",
          "Lingua: Italiano (inglese su richiesta, stesso prezzo)",
          "Regime forfettario: nessuna IVA applicata",
          "Proprietà intellettuale: tutti i deliverable passano al cliente al saldo finale",
          "Riservatezza: NDA disponibile su richiesta prima della discovery call"]),
    ]
)

print("\n✅ Tutti i documenti generati con successo.\n")
