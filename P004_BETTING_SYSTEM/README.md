# BETTING SYSTEM
## FdP — Project Factory | Codice: P004

**Stato:** 🟡 In sviluppo
**Avvio:** 2025
**Data aggiornamento scheda:** 14 maggio 2026
**Responsabile:** Vincenzo Cesino

---

## SINTESI

> Betting System è un'applicazione Python/Streamlit per l'analisi e la gestione di strategie di scommesse sportive (calcio): matched betting, sure bet, Kelly Criterion. Strumento personale/professionale per la gestione razionale del rischio.

**Settore:** Tech / Data Analysis / Financial Tools
**Fase attuale:** Sviluppo — prossimo step integrazione MySQL
**Stack tecnico:** Python, Streamlit, (prossimo: MySQL)
**Percorso locale:** `C:\Users\vince\betting-system`
**Modello:** Strumento privato / potenziale SaaS futuro
**Orizzonte:** 6-12 mesi per versione stabile

---

## PROBLEMA CHE RISOLVE

Le scommesse sportive razionali (matched betting, arbitrage) richiedono calcoli precisi, tracciamento delle operazioni e gestione del bankroll. Farlo manualmente su foglio Excel è lento, error-prone e non scalabile.

---

## SOLUZIONE / VALORE GENERATO

Un'app web locale (Streamlit) che automatizza i calcoli di matched betting, sure bet e Kelly Criterion, traccia le operazioni, mostra statistiche di performance e gestisce il bankroll in modo sistematico.

---

## OBIETTIVI SMART

| # | Obiettivo | Indicatore | Target | Scadenza | Stato |
|---|-----------|-----------|--------|----------|-------|
| 1 | Integrazione MySQL | DB funzionante | CRUD operazioni | 30/06/2026 | 🟡 |
| 2 | Dashboard performance | Grafici P&L | Streamlit dashboard | 31/07/2026 | ⏳ |
| 3 | Backtesting | Analisi storica | 6 mesi di dati | 31/08/2026 | ⏳ |

---

## MILESTONE PRINCIPALI

| # | Milestone | Data prevista | Stato |
|---|-----------|--------------|-------|
| 1 | Matched betting calculator | Completato | ✅ |
| 2 | Sure bet finder | Completato | ✅ |
| 3 | Kelly Criterion | Completato | ✅ |
| 4 | Integrazione MySQL | 30/06/2026 | 🟡 |
| 5 | Dashboard analytics | 31/07/2026 | ⏳ |

---

## STACK TECNICO

| Componente | Tecnologia | Stato |
|------------|-----------|-------|
| Frontend | Streamlit | ✅ Attivo |
| Backend | Python | ✅ Attivo |
| Database | MySQL (XAMPP locale) | 🟡 In integrazione |
| Hosting | Locale (localhost) | ✅ |

**Nota:** XAMPP in `C:\xampp` — MySQL root senza password — DB su `localhost`

---

## BUDGET OVERVIEW

| Voce | Costo |
|------|-------|
| Stack tecnico | €0 (open source) |
| XAMPP / MySQL | €0 |
| Eventuale hosting futuro | €5-10/mese |

---

## RISCHI PRINCIPALI

| Rischio | Probabilità | Impatto | Mitigazione |
|---------|-------------|---------|-------------|
| Complessità dati storici | Media | Medio | Iniziare con dataset sintetico |
| Cambio regole bookmaker | Alta | Basso | Tool flessibile, non hardcoded |

---

## NOTE

- XAMPP già configurato e funzionante (`localhost/prova`, MySQL root no password)
- Prossimo step immediato: schema MySQL + integrazione con Streamlit
- Potenziale sviluppo futuro: versione SaaS o condivisione community
