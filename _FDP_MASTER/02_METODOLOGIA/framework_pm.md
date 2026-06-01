# FdP — Project Factory
## Framework di Project Management

**Standard di riferimento:** PCM (Project Cycle Management) — EU Commission
**Integrazione:** Elementi da PMBOK (PMI), PRINCE2, Agile/Scrum
**Versione:** 1.0

---

## 1. APPROCCIO METODOLOGICO

FdP adotta un approccio ibrido che combina:

| Metodologia | Applicazione in FdP |
|-------------|---------------------|
| **PCM / LFA** | Struttura logica, analisi delle parti interessate, Logical Framework Matrix |
| **PMBOK (PMI)** | Gestione scope, tempi, costi, rischi, qualità, comunicazione |
| **PRINCE2** | Business case, gestione delle eccezioni, reportistica strutturata |
| **Agile** | Iterazioni, adattabilità, revisioni frequenti per progetti digitali/creativi |

---

## 2. CICLO DI VITA DEL PROGETTO

```
IDEAZIONE → PIANIFICAZIONE → ESECUZIONE → MONITORAGGIO → CHIUSURA
    ↓              ↓               ↓              ↓             ↓
  Brief         Piano          Avvio         Report        Lessons
  Concept      SMART KPI      Milestone       KPI          Learned
  Fattibilità  Risk Log       Deliverable   Aggiustamenti  Archivio
```

---

## 3. DOCUMENTI OBBLIGATORI PER PROGETTO

### Fase di Avvio
- [ ] **Project Brief** — descrizione sintetica, problema, soluzione, valore generato
- [ ] **Stakeholder Analysis** — chi è coinvolto, interessi, influenza
- [ ] **Feasibility Note** — fattibilità tecnica, economica, di mercato

### Fase di Pianificazione
- [ ] **Piano di Progetto** — obiettivi SMART, WBS, milestone, timeline (Gantt)
- [ ] **Risk Register** — rischi identificati, probabilità, impatto, mitigazione
- [ ] **Budget Baseline** — preventivo dettagliato con contingency 10-15%
- [ ] **Piano di Comunicazione** — chi, cosa, quando, come, a chi

### Fase di Esecuzione
- [ ] **Kick-off Meeting Report** (anche solo interno)
- [ ] **Work Package Tracker** — avanzamento per area
- [ ] **Change Log** — registro delle variazioni al piano originale

### Fase di Monitoraggio
- [ ] **Monthly Progress Report** — stato avanzamento, KPI, semafori RAG
- [ ] **Issue Log** — problemi aperti, responsabile, scadenza risoluzione

### Fase di Chiusura
- [ ] **Final Report** — consuntivo vs piano, risultati raggiunti
- [ ] **Lessons Learned** — cosa ha funzionato, cosa migliorare
- [ ] **Archivio completo** — tutti i documenti in `_ARCHIVIO/`

---

## 4. SISTEMA SEMAFORI (RAG Status)

Utilizzato in tutti i report e dashboard:

| Stato | Colore | Significato |
|-------|--------|-------------|
| On Track | Verde | Tutto procede secondo piano |
| At Risk | Giallo | Attenzione richiesta, possibile deviazione |
| Off Track | Rosso | Intervento urgente necessario |
| Completed | Blu | Milestone/deliverable completato |
| On Hold | Grigio | In pausa per decisione o attesa esterna |

---

## 5. SMART OBJECTIVES

Ogni obiettivo di progetto deve essere:

- **S** — Specifico: cosa esattamente si vuole ottenere?
- **M** — Misurabile: quale indicatore conferma il raggiungimento?
- **A** — Achievable: è realisticamente raggiungibile con le risorse disponibili?
- **R** — Relevant: è rilevante rispetto alla missione del progetto?
- **T** — Time-bound: entro quando?

---

## 6. LOGICAL FRAMEWORK MATRIX (LFM)

Per progetti istituzionali e bandi europei, obbligatoria la compilazione del LogFrame:

| | Descrizione | Indicatori OVV | Fonti di Verifica | Ipotesi |
|-|-------------|----------------|-------------------|---------|
| **Obiettivo Generale** | | | | |
| **Obiettivo Specifico** | | | | |
| **Risultati Attesi** | | | | |
| **Attività** | | | | |

---

## 7. RISK MANAGEMENT

### Matrice rischi (Probabilità × Impatto)

```
         IMPATTO
         Basso    Medio    Alto
P Alta |  Medio  | Alto   | Critico |
R Med  |  Basso  | Medio  | Alto    |
O Bassa|  Basso  | Basso  | Medio   |
B
```

### Strategia di risposta
- **Evitare**: eliminare la causa del rischio
- **Mitigare**: ridurre probabilità o impatto
- **Trasferire**: assicurazioni, contratti
- **Accettare**: monitorare senza azione attiva

---

## 8. REPORTING STANDARD

### Monthly Progress Report (MPR)
```
1. Executive Summary (5 righe max)
2. KPI Dashboard (tabella RAG)
3. Avanzamento milestone (% completamento)
4. Issues aperti e risolti
5. Budget: speso vs pianificato
6. Attività prossimo mese
7. Decisioni richieste al management
```

---

## 9. INTEGRAZIONE CON FONDI EUROPEI

Per progetti con ambizione di accesso a finanziamenti EU:

| Strumento | Ambito | Link di riferimento |
|-----------|--------|---------------------|
| Horizon Europe | Ricerca & Innovazione | ec.europa.eu/horizon |
| FESR / FSE+ | Sviluppo regionale | ec.europa.eu/regional_policy |
| PNRR Italia | Ripresa post-Covid | governo.it/pnrr |
| EIC Accelerator | Startup innovative | eic.ec.europa.eu |
| COSME / InvestEU | PMI e imprenditoria | |

---

*Framework aggiornabile — revisione annuale prevista ogni gennaio*
