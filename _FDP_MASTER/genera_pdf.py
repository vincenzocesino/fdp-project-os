# FdP -- Project Factory | Genera PDF stampabili
# python _FDP_MASTER\genera_pdf.py

import sys
sys.stdout.reconfigure(encoding='utf-8')

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

BASE   = Path(r"C:/Users/vince/la-fabbrica-dei-progetti")
OUT    = BASE / "_STAMPA"
OUT.mkdir(exist_ok=True)

# Colori FdP
BLU    = colors.HexColor("#1B3A6B")
ARANCIO= colors.HexColor("#E8681A")
BLU2   = colors.HexColor("#2C4F8A")
GRIGIO = colors.HexColor("#F7F8FA")
SCURO  = colors.HexColor("#2D2D2D")
BIANCO = colors.white
VERDE  = colors.HexColor("#2ECC71")
CELESTE= colors.HexColor("#EBF5FB")
BLU_MID= colors.HexColor("#2980B9")

W = 14.5*cm   # larghezza utile A4 (margini 3cm + padding frame reportlab)

# ─── Stili ───────────────────────────────────────────
def stili():
    return {
        "titolo_cover": ParagraphStyle("tc",
            fontSize=20, leading=26, textColor=BIANCO,
            fontName="Helvetica-Bold", alignment=TA_CENTER),
        "sub_cover": ParagraphStyle("sc",
            fontSize=10, leading=14, textColor=BIANCO,
            fontName="Helvetica", alignment=TA_CENTER),
        "h1": ParagraphStyle("h1",
            fontSize=11, leading=14, textColor=BIANCO,
            fontName="Helvetica-Bold"),
        "h2": ParagraphStyle("h2",
            fontSize=11, leading=15, textColor=BLU,
            fontName="Helvetica-Bold", spaceBefore=10, spaceAfter=4),
        "body": ParagraphStyle("body",
            fontSize=9.5, leading=14, textColor=SCURO,
            fontName="Helvetica", spaceAfter=4, alignment=TA_JUSTIFY),
        "bullet": ParagraphStyle("bullet",
            fontSize=9.5, leading=13, textColor=SCURO,
            fontName="Helvetica", leftIndent=14,
            firstLineIndent=-10, spaceAfter=3),
        "label": ParagraphStyle("label",
            fontSize=8.5, leading=12, textColor=SCURO,
            fontName="Helvetica-Bold"),
        "small": ParagraphStyle("small",
            fontSize=8, leading=11, textColor=colors.HexColor("#666666"),
            fontName="Helvetica-Oblique", alignment=TA_CENTER),
        "th": ParagraphStyle("th",
            fontSize=8.5, leading=11, textColor=BIANCO,
            fontName="Helvetica-Bold", alignment=TA_CENTER),
        "td": ParagraphStyle("td",
            fontSize=8.5, leading=12, textColor=SCURO,
            fontName="Helvetica"),
    }

S = stili()

# ─── Helper: header sezione ──────────────────────────
def h_sez(testo):
    t = Table([[Paragraph(testo, S["h1"])]], colWidths=[W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), BLU),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("LEFTPADDING", (0,0), (-1,-1), 10),
    ]))
    return t

# ─── Helper: tabella dati ────────────────────────────
def tabella(righe, col_pct=None, zebra=True):
    """righe[0] = intestazioni, righe[1:] = dati.
       col_pct = lista percentuali (es. [40,30,30]) che sommano 100."""
    n = len(righe[0])
    if col_pct:
        widths = [W * p/100 for p in col_pct]
    else:
        widths = [W/n] * n

    # Converti stringhe in Paragraph
    def fmt(v, header=False):
        s = S["th"] if header else S["td"]
        return Paragraph(str(v), s)

    data = [[fmt(c, True) for c in righe[0]]]
    for r in righe[1:]:
        data.append([fmt(c) for c in r])

    style = [
        ("BACKGROUND", (0,0), (-1,0), BLU),
        ("TOPPADDING",  (0,0), (-1,-1), 4),
        ("BOTTOMPADDING",(0,0),(-1,-1), 4),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
        ("GRID", (0,0), (-1,-1), 0.3, colors.HexColor("#CCCCCC")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
    ]
    if zebra:
        for i in range(1, len(data)):
            bg = CELESTE if i % 2 == 0 else BIANCO
            style.append(("BACKGROUND", (0,i), (-1,i), bg))

    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle(style))
    return t

# ─── Helper: bullet list ─────────────────────────────
def bullets(items):
    return [Paragraph(f"&#8226;&#160; {i}", S["bullet"]) for i in items]

# ─── Helper: costruisce documento ────────────────────
def doc(path, elementi, titolo, sottotitolo, data="14 maggio 2026"):
    d = SimpleDocTemplate(
        str(path), pagesize=A4,
        leftMargin=3*cm, rightMargin=3*cm,
        topMargin=2.5*cm, bottomMargin=2.5*cm,
        title=titolo,
    )

    def header_footer(canvas, doc):
        canvas.saveState()
        # Header
        canvas.setFillColor(BLU)
        canvas.rect(3*cm, A4[1]-1.6*cm, W, 0.6*cm, fill=1, stroke=0)
        canvas.setFillColor(BIANCO)
        canvas.setFont("Helvetica-Bold", 7.5)
        canvas.drawString(3*cm + 0.2*cm, A4[1]-1.25*cm, "FdP — Project Factory")
        canvas.setFont("Helvetica", 7.5)
        canvas.drawRightString(3*cm + W - 0.2*cm, A4[1]-1.25*cm, titolo)
        # Footer
        canvas.setFillColor(colors.HexColor("#AAAAAA"))
        canvas.setFont("Helvetica-Oblique", 7)
        canvas.drawString(3*cm, 1.5*cm, f"fdpfactory.it  |  {data}  |  Documento riservato")
        canvas.drawRightString(3*cm + W, 1.5*cm, f"Pag. {doc.page}")
        canvas.setStrokeColor(ARANCIO)
        canvas.setLineWidth(0.5)
        canvas.line(3*cm, 1.8*cm, 3*cm + W, 1.8*cm)
        canvas.restoreState()

    # Cover
    story = []
    cover = Table([
        [Paragraph(titolo, S["titolo_cover"])],
        [Paragraph(sottotitolo, S["sub_cover"])],
        [Paragraph(f"Versione 1.0  |  {data}", S["sub_cover"])],
    ], colWidths=[W])
    cover.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (0,0), BLU),
        ("BACKGROUND", (0,1), (0,1), ARANCIO),
        ("BACKGROUND", (0,2), (0,2), BLU2),
        ("TOPPADDING", (0,0), (-1,-1), 14),
        ("BOTTOMPADDING", (0,0), (-1,-1), 14),
        ("LEFTPADDING", (0,0), (-1,-1), 12),
        ("RIGHTPADDING", (0,0), (-1,-1), 12),
    ]))
    story.append(cover)
    story.append(PageBreak())
    story.extend(elementi)

    d.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"  OK  {path.name}")


# ════════════════════════════════════════════════════════
# DOCUMENTO 1 — FdP Charter
# ════════════════════════════════════════════════════════
def genera_charter():
    e = []
    e.append(h_sez("1. MISSIONE"))
    e.append(Spacer(1,0.2*cm))
    e.append(Paragraph(
        "La <b>Fabbrica dei Progetti</b> è un laboratorio permanente di progettazione strategica "
        "che trasforma idee in realtà strutturate. Operiamo come ufficio progetti internazionale, "
        "applicando metodologie di project management di standard europeo per supportare la nascita, "
        "lo sviluppo e la crescita di iniziative imprenditoriali, creative, sociali e istituzionali.",
        S["body"]))
    e.append(Paragraph(
        "<i>\"Ogni idea merita una struttura. Ogni struttura merita un progetto.\"</i>",
        ParagraphStyle("quote", fontSize=10, leading=14, textColor=BLU,
            fontName="Helvetica-Oblique", leftIndent=20, spaceAfter=6)))
    e.append(Spacer(1,0.3*cm))

    e.append(h_sez("2. VISIONE"))
    e.append(Spacer(1,0.2*cm))
    e.append(Paragraph(
        "Diventare un punto di riferimento riconosciuto per la progettazione di qualità in ambito "
        "europeo e internazionale, capace di accompagnare individui, startup, PMI ed enti pubblici "
        "dall'idea all'esecuzione, con rigore metodologico e approccio umano.",
        S["body"]))
    e.append(Spacer(1,0.3*cm))

    e.append(h_sez("3. VALORI FONDANTI"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Valore","Descrizione"],
        ["Rigore","Ogni documento, piano e analisi rispetta standard professionali verificabili"],
        ["Concretezza","Nessuna idea rimane astratta: tutto tradotto in azioni, tempi, responsabilità"],
        ["Internazionalità","Approccio e metodologie allineati agli standard europei e internazionali"],
        ["Inclusività","Ogni tipologia di progetto è benvenuta: dall'idea creativa al bando europeo"],
        ["Continuità","FdP segue il progetto dall'ideazione allo sviluppo, senza abbandoni"],
    ], col_pct=[25,75]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("4. MODELLO OPERATIVO"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Fase","Attività principali","Output"],
        ["IDEAZIONE","Raccolta idea, analisi fattibilità, definizione problema","Project Brief"],
        ["PROGETTAZIONE","Business Plan, piano finanziario, struttura organizzativa, brand","BP + Piano"],
        ["REALIZZAZIONE","Avvio operativo, monitoraggio KPI, gestione rischi","Report periodici"],
        ["SVILUPPO","Scale-up, internazionalizzazione, accesso fondi EU","Final Report"],
    ], col_pct=[20,50,30]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("5. STRUTTURA STANDARD PROGETTI"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Cartella","Contenuto"],
        ["01_BRIEF","Concept, idea, problema, valore generato"],
        ["02_PIANO","Obiettivi SMART, milestone, Gantt, risk log"],
        ["03_ISTITUZIONALE","Documenti formali, legali, bandi EU"],
        ["04_COMUNICAZIONE","Brand identity, social, piano editoriale"],
        ["05_ORGANIZZATIVO","Team, ruoli, RACI, processi"],
        ["06_FINANZIARIO","Budget, P&L, cash flow, preventivi"],
        ["07_SVILUPPO","File tecnici, codice, design, risorse"],
        ["08_MONITORAGGIO","Report periodici, KPI, milestone tracker"],
    ], col_pct=[35,65]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("6. TEAM AGENTI FdP"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Agente","Ruolo","Come attivare"],
        ["Marco PM","Project Manager","Attiva Marco PM — [progetto]"],
        ["Elena Writer","Redattrice Istituzionale","Attiva Elena Writer — [documento]"],
        ["Luca Social","Social & Comunicazione","Attiva Luca Social — [progetto]"],
        ["Sofia CFO","Analista Finanziaria","Attiva Sofia CFO — [progetto]"],
    ], col_pct=[25,35,40]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("7. PORTFOLIO ATTIVO"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Codice","Progetto","Settore","Stato"],
        ["P001","Printmast","Stampa & Comunicazione","Attivo"],
        ["P002","Pocket Office","SaaS / Tech","In sviluppo"],
        ["P003","MARO' (Maglietta e Calzino)","Fashion / Brand Napoletano","In sviluppo"],
        ["P004","Betting System","Tech / Data Analysis","In sviluppo"],
    ], col_pct=[12,30,38,20]))

    doc(OUT/"FdP_Charter.pdf", e,
        "FdP — Project Factory",
        "Documento Fondativo (Charter)")


# ════════════════════════════════════════════════════════
# DOCUMENTO 2 — Catalogo Servizi
# ════════════════════════════════════════════════════════
def genera_catalogo():
    e = []
    e.append(h_sez("CHI SIAMO"))
    e.append(Spacer(1,0.2*cm))
    e.append(Paragraph(
        "FdP — Project Factory è un ufficio di progettazione strategica internazionale fondato da "
        "<b>Vincenzo Cesino</b>, senior project manager con 15 anni di esperienza in controllo di "
        "gestione, finanza e project management istituzionale.",
        S["body"]))
    e.append(Paragraph(
        "Background: Confindustria Cultura (Milano), Associazione Italiana Editori, bandi europei "
        "come lead PM e financial report manager (Linked Heritage — Europeana, 22 paesi, 2011–2013).",
        S["body"]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("DUE TRACCE DI SERVIZIO"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Traccia","Nome","Descrizione","Adatta a"],
        ["A","Fee for Service",
         "Scope definito, tariffa fissa o oraria.\nCliente mantiene 100% proprieta'.",
         "Clienti con budget, progetti delimitati"],
        ["B","Equity Partnership",
         "FdP entra come co-fondatore operativo.\nIn cambio: quota del capitale futuro.",
         "Idee ad alto potenziale, fondatori senza budget"],
    ], col_pct=[8,22,40,30]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("PACCHETTI FEE FOR SERVICE (TRACCIA A)"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Pacchetto","Contenuto principale","Investimento","Durata"],
        ["1. Brief & Concept",
         "Project Brief + SWOT + Stakeholder map + Nota di fattibilita'",
         "400 - 600 EUR","5-7 gg"],
        ["2. Business Plan",
         "BP completo + analisi mercato + piano finanziario + risk assessment",
         "1.800 - 3.000 EUR","15-20 gg"],
        ["3. Lancio Completo",
         "Pacchetti 1+2 + brand identity + comunicazione + kick-off operativo",
         "3.500 - 5.500 EUR","25-35 gg"],
        ["4. Bando Europeo",
         "Candidatura completa + LFM + budget EU (Horizon, PNRR, FESR, EIC, Erasmus+)",
         "Fee + 4-7% success fee","Variabile"],
        ["5. PM Retainer",
         "PM dedicato mensile: 8h/16h/30h al mese. Min. 3 mesi.",
         "600 - 1.900 EUR/mese","Min. 3 mesi"],
    ], col_pct=[22,38,22,18]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("SERVIZI A LA CARTE"))
    e.append(Spacer(1,0.2*cm))
    e.append(tabella([
        ["Servizio","Prezzo indicativo"],
        ["Executive Summary (1-2 pagine)","250 - 400 EUR"],
        ["Pitch deck / Presentazione investor","400 - 800 EUR"],
        ["Analisi finanziaria (P&L + cash flow)","500 - 900 EUR"],
        ["Piano editoriale social (3 mesi)","300 - 500 EUR"],
        ["MoU / Lettera di intenti","200 - 350 EUR"],
        ["Workshop PM (4h)","400 - 600 EUR"],
        ["Ricerca bandi disponibili","150 - 250 EUR"],
    ], col_pct=[65,35]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("PROCESSO DI LAVORO"))
    e.append(Spacer(1,0.2*cm))
    e.extend(bullets([
        "DISCOVERY CALL (30 min — gratuita): capire il progetto, valutare la traccia giusta",
        "PROPOSTA FORMALE: scope dettagliato, deliverable, tempi, investimento",
        "LETTERA DI INTENTI: firmata da entrambe le parti prima di iniziare",
        "KICK-OFF: raccolta materiali, briefing approfondito, piano condiviso",
        "ESECUZIONE: aggiornamenti periodici, milestone condivise, report di avanzamento",
        "CONSEGNA & REVISIONE: max 2 round di revisione inclusi nel prezzo",
        "FOLLOW-UP (opzionale): PM retainer continuativo o chiusura formale",
    ]))
    e.append(Spacer(1,0.4*cm))

    e.append(h_sez("TERMINI GENERALI"))
    e.append(Spacer(1,0.2*cm))
    e.extend(bullets([
        "Pagamento: 50% all'accettazione della proposta, 50% alla consegna finale",
        "Revisioni: max 2 round per ogni deliverable inclusi nel prezzo",
        "Lingua: Italiano (inglese disponibile allo stesso prezzo)",
        "Regime forfettario: nessuna IVA applicata ai compensi FdP",
        "Proprieta' intellettuale: tutti i deliverable passano al cliente al saldo completo",
        "Riservatezza: NDA disponibile su richiesta prima della discovery call",
    ]))

    doc(OUT/"Catalogo_Servizi_FdP.pdf", e,
        "FdP — Project Factory",
        "Catalogo Servizi | Offerta Commerciale 2026")


# ════════════════════════════════════════════════════════
# DOCUMENTO 3 — Schede Progetto
# ════════════════════════════════════════════════════════
PROGETTI = [
    {
        "codice":"P001","nome":"Printmast","settore":"Stampa & Comunicazione",
        "stato":"Attivo","contatto":"Stefano (fondatore) + Vincenzo Cesino",
        "sommario":"Azienda di stampa e comunicazione visiva (ditta individuale di Stefano). "
            "Vincenzo collabora come quasi-socio operativo con l'obiettivo di strutturarla in societa' "
            "che lo includa formalmente.",
        "obiettivi":[
            ["Obiettivo","Indicatore","Target","Scadenza"],
            ["Sito web online","Go live","Pubblicato","18/05/2026"],
            ["Preventivi digitali","Script automatizzato","100% via sistema","30/06/2026"],
            ["Nuovi clienti","Clienti acquisiti","+20 anno","31/12/2026"],
        ],
        "milestone":[
            ["Milestone","Scadenza","Stato"],
            ["Sito web live","18/05/2026","In corso"],
            ["Documenti legali sito","Completata","Completata"],
            ["Popolamento prodotti/listini","Post go-live","Da fare"],
            ["Sistema preventivi automatizzato","30/06/2026","In corso"],
        ],
        "note":"Regime forfettario: mai aggiungere IVA nei preventivi. "
            "File Excel resoconto: solo append, mai sovrascrivere.",
    },
    {
        "codice":"P002","nome":"Pocket Office","settore":"SaaS / Tech / Produttivita'",
        "stato":"In sviluppo","contatto":"Vincenzo Cesino (founder)",
        "sommario":"PWA (Progressive Web App) 'ufficio in tasca' per freelance e microimprese. "
            "Stack: Next.js 16 + Supabase + TypeScript. Modello SaaS ad abbonamento mensile. "
            "Promessa: onboarding in 5 minuti, tutto il necessario, niente di superfluo.",
        "obiettivi":[
            ["Obiettivo","Indicatore","Target","Scadenza"],
            ["MVP funzionante","Feature core","80% completate","31/08/2026"],
            ["Beta test","Utenti beta","10 tester","30/09/2026"],
            ["Lancio commerciale","Primo abbonamento","1 cliente pagante","31/12/2026"],
            ["MRR","Ricavi ricorrenti","500 EUR/mese","30/06/2027"],
        ],
        "milestone":[
            ["Milestone","Scadenza","Stato"],
            ["Setup Next.js + Supabase","Completata","Completata"],
            ["Autenticazione utenti","In corso","In corso"],
            ["Core features MVP","31/08/2026","Da fare"],
            ["Beta privata","30/09/2026","Da fare"],
            ["Lancio pubblico","31/12/2026","Da fare"],
        ],
        "note":"Sinergia con Printmast: possibile integrazione preventivi/fatturazione.",
    },
    {
        "codice":"P003","nome":"MARO' (Maglietta e Calzino)","settore":"Fashion / Brand Napoletano",
        "stato":"In sviluppo","contatto":"Angela (committente/partner)",
        "sommario":"Brand napoletano che vende t-shirt e calzini con frasi in dialetto napoletano. "
            "Nome: MARO' (con punto finale — parte del logo). Concetto: la lingua napoletana come "
            "codice di appartenenza su tessuto. Modello: print-on-demand + e-commerce.",
        "obiettivi":[
            ["Obiettivo","Indicatore","Target","Scadenza"],
            ["Collezione lancio","Design pronti","10 design","30/07/2026"],
            ["E-commerce online","Shop attivo","Go live","30/09/2026"],
            ["Prime vendite","Ordini","50 ordini","31/12/2026"],
            ["Social following","Follower Instagram","1.000","31/12/2026"],
        ],
        "milestone":[
            ["Milestone","Scadenza","Stato"],
            ["Brand identity definita","30/06/2026","In corso"],
            ["Prima collezione design","30/07/2026","In corso"],
            ["Campionario fisico","31/08/2026","Da fare"],
            ["Shop online","30/09/2026","Da fare"],
            ["Lancio ufficiale","Ottobre 2026","Da fare"],
        ],
        "note":"Handle social: @maro.brand (Instagram), @marobrand (TikTok). "
            "Sinergia con Printmast per produzione fisica.",
    },
    {
        "codice":"P004","nome":"Betting System","settore":"Tech / Data Analytics",
        "stato":"In sviluppo","contatto":"Vincenzo Cesino (owner)",
        "sommario":"App Python/Streamlit per la gestione razionale di strategie di scommesse "
            "sportive: matched betting, sure bet, Kelly Criterion. Prossimo step: integrazione MySQL. "
            "Potenziale evoluzione verso SaaS pubblico.",
        "obiettivi":[
            ["Obiettivo","Indicatore","Target","Scadenza"],
            ["Integrazione MySQL","DB funzionante","CRUD completo","30/06/2026"],
            ["Dashboard analytics","Grafici P&L","Streamlit dashboard","31/07/2026"],
            ["Backtesting","Analisi storica","6 mesi di dati","31/08/2026"],
        ],
        "milestone":[
            ["Milestone","Scadenza","Stato"],
            ["Matched betting calculator","Completata","Completata"],
            ["Sure bet finder","Completata","Completata"],
            ["Kelly Criterion","Completata","Completata"],
            ["Integrazione MySQL","30/06/2026","In corso"],
            ["Dashboard analytics","31/07/2026","Da fare"],
        ],
        "note":"XAMPP: C:/xampp, MySQL root senza password. Stack: Python + Streamlit + MySQL.",
    },
]

def genera_schede():
    for p in PROGETTI:
        e = []
        e.append(h_sez("INFORMAZIONI GENERALI"))
        e.append(Spacer(1,0.2*cm))
        e.append(tabella([
            ["Campo","Valore"],
            ["Codice",p["codice"]],
            ["Nome progetto",p["nome"]],
            ["Settore",p["settore"]],
            ["Stato attuale",p["stato"]],
            ["Contatto chiave",p["contatto"]],
        ], col_pct=[30,70]))
        e.append(Spacer(1,0.3*cm))

        e.append(h_sez("SOMMARIO"))
        e.append(Spacer(1,0.2*cm))
        e.append(Paragraph(p["sommario"], S["body"]))
        e.append(Spacer(1,0.3*cm))

        e.append(h_sez("OBIETTIVI SMART"))
        e.append(Spacer(1,0.2*cm))
        e.append(tabella(p["obiettivi"], col_pct=[35,25,20,20]))
        e.append(Spacer(1,0.3*cm))

        e.append(h_sez("MILESTONE"))
        e.append(Spacer(1,0.2*cm))
        e.append(tabella(p["milestone"], col_pct=[45,30,25]))
        e.append(Spacer(1,0.3*cm))

        e.append(h_sez("TEAM FdP"))
        e.append(Spacer(1,0.2*cm))
        e.append(tabella([
            ["Agente","Ruolo"],
            ["Marco PM","Piano di progetto, milestone, risk management"],
            ["Elena Writer","Documenti istituzionali e formali"],
            ["Luca Social","Social media e comunicazione"],
            ["Sofia CFO","Budget, P&L, analisi finanziaria"],
        ], col_pct=[30,70]))

        if p.get("note"):
            e.append(Spacer(1,0.3*cm))
            e.append(h_sez("NOTE OPERATIVE"))
            e.append(Spacer(1,0.2*cm))
            e.append(Paragraph(p["note"], S["body"]))

        nome_file = f"Scheda_{p['codice']}_{p['nome'].replace(' ','_').replace('/','')}.pdf"
        safe = p['nome'].upper().replace(' ','_').replace('/','').replace("'","")
        proj_dir = BASE / f"{p['codice']}_{safe}"
        # Trova la cartella del progetto
        for d in BASE.iterdir():
            if d.is_dir() and d.name.startswith(p["codice"]):
                proj_dir = d
                break

        doc(OUT/nome_file, e,
            f"{p['nome']} ({p['codice']})",
            f"Scheda Progetto  |  FdP — Project Factory")


# ════════════════════════════════════════════════════════
# MAIN
# ════════════════════════════════════════════════════════
print("\nFdP -- Generazione PDF stampabili\n")
print(f"Output cartella STAMPA: {OUT}\n")

genera_charter()
genera_catalogo()
genera_schede()

# Copia CV bozza come txt in STAMPA
cv_src = BASE/"_FDP_MASTER/06_FONDATORE/CV_Vincenzo_Cesino_ITA.md"
if cv_src.exists():
    import shutil
    shutil.copy(cv_src, OUT/"CV_Vincenzo_Cesino_BOZZA.md")
    print("  OK  CV_Vincenzo_Cesino_BOZZA.md (bozza .md -- completare prima di fare PDF)")

import shutil

# Copia PDF nelle cartelle di progetto
copie = {
    "FdP_Charter.pdf": BASE/"_FDP_MASTER/00_CHARTER",
    "Catalogo_Servizi_FdP.pdf": BASE/"_FDP_MASTER/05_COMMERCIALE",
}
for pdf in OUT.glob("Scheda_P0*.pdf"):
    codice = pdf.stem.split("_")[1]
    for d in BASE.iterdir():
        if d.is_dir() and d.name.startswith(codice):
            copie[pdf.name] = d
            break

for fname, dest in copie.items():
    src = OUT/fname
    if src.exists():
        shutil.copy2(src, dest/fname)

totale = len(list(OUT.glob("*.pdf")))
print(f"\nTotale PDF generati: {totale}")
print(f"Cartella STAMPA: {OUT}")
print("Copie nelle cartelle di progetto: OK\n")
