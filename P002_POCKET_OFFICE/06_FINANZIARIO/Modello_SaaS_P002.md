# Modello Finanziario SaaS — P002 Pocket Office
## Sofia CFO | FdP — Project Factory
**Data:** 15 maggio 2026 | **Versione:** 1.0

---

> **Nota preliminare CFO.** Questo modello è costruito su dati stimati in assenza di ricavi storici. Le ipotesi sono conservative nel pessimistico, realistiche nel medio, ottimistiche nel migliore. Nessun numero è arrotondato per comodità. Vincenzo è in regime forfettario con soglia €85.000/anno complessivi (Printmast incluso): questa vincolo è critico e viene esplicitato nel break-even e nel cap fiscale.

---

## 1. PRICING MODEL

### Logica di posizionamento

Il mercato italiano SaaS B2B per PMI e professionisti è frammentato: tool generalisti come Notion o Monday non parlano italiano, non gestiscono la fattura elettronica, non si adattano al forfettario. Il vantaggio competitivo di Pocket Office è la verticalizzazione sul professionista italiano. Il pricing deve riflettere:

- Valore percepito basso all'inizio (MVP, no brand recognition)
- Resistenza culturale italiana all'abbonamento software
- Referenza verso strumenti gratuiti (Google Drive, WhatsApp Business)
- Necessità di cashflow rapido, quindi no freemium puro

**Scelta strategica:** Freemium con limite severo + 2 tier a pagamento. No enterprise per ora.

---

### Tier di abbonamento

| Tier | Nome | Target | Prezzo mensile | Prezzo annuale | Sconto annuale |
|------|------|--------|---------------|----------------|----------------|
| F0 | **Starter** (freemium) | Chi prova, studenti, microlavoratori | €0 | €0 | — |
| T1 | **Pro** | Freelance, professionisti singoli | €9,90/mese | €89/anno | -25% |
| T2 | **Business** | PMI, studi professionali, team 2-5 persone | €24,90/mese | €229/anno | -23% |

**Note sui limiti per tier:**

| Feature | Starter | Pro | Business |
|---------|---------|-----|----------|
| Clienti | max 5 | illimitati | illimitati |
| Preventivi/mese | max 3 | illimitati | illimitati |
| Utenti | 1 | 1 | fino a 5 |
| Storage documenti | 100 MB | 2 GB | 10 GB |
| Integrazioni | — | Base (email) | Avanzate (Stripe, FE) |
| Supporto | Community | Email entro 48h | Email prioritaria entro 24h |
| Export dati | — | CSV | CSV + PDF |

**Motivazione prezzi:**

- €9,90/mese Pro: sotto la soglia psicologica dei €10, comparabile a Spotify. Un freelance che fattura €1.000/mese non esita per €9,90 se lo strumento gli risparmia 1 ora/mese.
- €24,90/mese Business: benchmark tool analoghi (Factorial micro, Trello Premium, Notion Team). Per uno studio con 3 persone è €8,30/persona — giustificabile.
- Sconto annuale ~25%: incentiva cashflow anticipato e riduce churn. L'annuale paga 9 mesi invece di 12.
- Starter gratuito: necessario per ridurre friction all'onboarding. Il limite a 5 clienti è intenzionalmente basso — chi ha più di 5 clienti ha già bisogno del Pro.

---

## 2. MRR TARGET — MILESTONE

**Assunzioni base:**
- Lancio commerciale: dicembre 2026
- Mix abbonamenti stimato: 70% Pro mensile, 15% Pro annuale (normalizzato mensile), 15% Business mensile
- MRR contribution medio per cliente pagante: ~€11,50 (media ponderata Pro/Business)
- Churn mensile atteso: 5% pessimistico, 3% realistico, 1,5% ottimistico

**Il calcolo del MRR medio per cliente:**

```
Pro mensile: €9,90 × 70% = €6,93
Pro annuale (÷12): €89/12 × 15% = €1,11
Business mensile: €24,90 × 15% = €3,74
MRR medio per cliente attivo: €11,78
```

### Milestone MRR — Scenario Realistico

| Mese dal lancio | Data calendario | Clienti paganti | MRR stimato | Cumulo ricavi |
|----------------|-----------------|-----------------|-------------|---------------|
| M+0 (lancio) | Dic 2026 | 5 | €59 | €59 |
| M+3 | Mar 2027 | 28 | €330 | €947 |
| M+6 | Giu 2027 | 58 | €683 | €3.320 |
| M+12 | Dic 2027 | 120 | €1.414 | €12.100 |
| M+18 | Giu 2028 | 205 | €2.415 | €27.800 |

**Nota:** I valori cumulativi tengono conto del churn al 3% mensile.

---

## 3. BREAK-EVEN ANALYSIS

### Costi fissi mensili stimati (vedi sezione 5 per dettaglio)

| Voce | Costo mensile |
|------|--------------|
| Vercel Pro | €20,00 |
| Supabase Pro | €25,00 |
| Dominio (÷12) | €1,50 |
| Stripe fees (% su ricavi, stimato) | variabile |
| Strumenti dev (GitHub, ecc.) | €10,00 |
| **Totale costi infrastruttura** | **€56,50/mese** |

**Break-even infrastruttura pura:** €56,50 ÷ €11,78 MRR medio = **5 clienti paganti**

Questo è il numero minimo per coprire i costi vivi. È raggiungibile già al lancio con la rete contatti Printmast.

---

### Il problema reale: il costo del tempo di Vincenzo

Vincenzo è in regime forfettario. Questo rende il calcolo più complesso di un semplice stipendio:

- **Soglia forfettario:** €85.000/anno ricavi totali (Printmast + Pocket Office + altro)
- **Stima ricavi Printmast 2026/2027:** da verificare, ma ipotizziamo €30.000-€50.000/anno
- **Margine disponibile per Pocket Office:** €35.000-€55.000/anno prima del cap

**Valorizzazione tempo Vincenzo:**

| Scenario | Ore/settimana su Pocket Office | Costo opportunità orario | Costo mensile stimato |
|----------|-------------------------------|--------------------------|----------------------|
| Fase sviluppo (oggi-dic 2026) | 15 h/settimana | €30/h | €1.800/mese |
| Fase lancio (gen-giu 2027) | 10 h/settimana | €30/h | €1.200/mese |
| Fase crescita (lug 2027+) | 6 h/settimana | €30/h | €720/mese |

**Break-even totale (infrastruttura + tempo Vincenzo in fase crescita):**

```
Costo totale mensile fase crescita: €56,50 + €720 = €776,50/mese
Break-even MRR: €776,50 ÷ €11,78 = 66 clienti paganti
Data prevista scenario realistico: luglio/agosto 2027 (M+7/8 dal lancio)
```

**Break-even totale in scenario lancio (costo pieno):**
```
Costo totale: €56,50 + €1.200 = €1.256,50/mese
Clienti necessari: 107
Data prevista scenario realistico: novembre 2027 (M+11 dal lancio)
```

---

### Vincolo forfettario — avviso critico

Quando Pocket Office supera €1.500/mese MRR (circa 127 clienti), Vincenzo deve fare una valutazione fiscale seria:

- Se Printmast porta €40.000/anno, il cap residuo è €45.000/anno da Pocket Office (€3.750/mese MRR)
- Superato il cap, conviene aprire una SRL prima di raggiungere il limite — la transizione ha costi e tempi non trascurabili (stimare 3-6 mesi di setup)
- **Azione preventiva:** a M+12 (dic 2027), se MRR supera €1.000/mese, avviare valutazione costituzione SRL

---

## 4. SCENARIO ANALYSIS

### Parametri per scenario

| Parametro | Pessimistico | Realistico | Ottimistico |
|-----------|-------------|------------|-------------|
| Lancio effettivo | Apr 2027 | Dic 2026 | Ott 2026 |
| Clienti al lancio | 2 | 5 | 12 |
| Crescita mensile clienti (netta) | +3/mese | +8/mese | +18/mese |
| Churn mensile | 5% | 3% | 1,5% |
| Mix Pro/Business | 85%/15% | 70%/30% | 60%/40% |
| MRR medio per cliente | €10,50 | €11,78 | €13,50 |
| Conversione free → paid | 3% | 8% | 15% |

---

### Scenario PESSIMISTICO

**Ipotesi narrative:** Il lancio slippa ad aprile 2027. L'MVP è completo ma con bug. Il mercato risponde lentamente. Il churn è alto perché il prodotto non è ancora sticky. Vincenzo dedica meno tempo del previsto a causa di Printmast.

| Periodo | Data | Clienti paganti | MRR | Costi mensili | Risultato mensile |
|---------|------|-----------------|-----|---------------|-------------------|
| Lancio | Apr 2027 | 2 | €21 | €1.256 | -€1.235 |
| M+3 | Lug 2027 | 10 | €105 | €956 | -€851 |
| M+6 | Ott 2027 | 21 | €221 | €776 | -€555 |
| M+12 | Apr 2028 | 41 | €431 | €776 | -€345 |
| M+18 | Ott 2028 | 65 | €683 | €776 | -€93 |

**Break-even:** M+20 circa (dicembre 2028)
**MRR a 18 mesi dal lancio:** €683
**Ricavi cumulativi a 18 mesi:** ~€6.800
**Rischio principale:** Abbandono del progetto prima del break-even per demotivazione

---

### Scenario REALISTICO

**Ipotesi narrative:** Lancio a dicembre 2026 come pianificato. I beta tester di Printmast convertono parzialmente. Il prodotto è stabile. La crescita è organica, word-of-mouth + piccola attività social di Luca.

| Periodo | Data | Clienti paganti | MRR | Costi mensili | Risultato mensile |
|---------|------|-----------------|-----|---------------|-------------------|
| Lancio | Dic 2026 | 5 | €59 | €1.256 | -€1.197 |
| M+3 | Mar 2027 | 28 | €330 | €1.200 | -€870 |
| M+6 | Giu 2027 | 58 | €683 | €776 | -€93 |
| M+12 | Dic 2027 | 120 | €1.414 | €776 | +€638 |
| M+18 | Giu 2028 | 205 | €2.415 | €776 | +€1.639 |

**Break-even:** M+6,5 circa (giugno/luglio 2027)
**MRR a 18 mesi dal lancio:** €2.415
**Ricavi cumulativi a 18 mesi:** ~€27.800
**ARR a 18 mesi:** €28.980
**Rischio forfettario:** Non raggiunto con Pocket Office in questo orizzonte (sicuro se Printmast < €56.000)

---

### Scenario OTTIMISTICO

**Ipotesi narrative:** Lancio anticipato in ottobre 2026. Product-market fit rapido. Referral organico forte (comunità freelance italiani). Possibile articolo su blog di settore o menzione community (Indie Hackers Italia, PMI.it). Mix clienti Business più alto del previsto.

| Periodo | Data | Clienti paganti | MRR | Costi mensili | Risultato mensile |
|---------|------|-----------------|-----|---------------|-------------------|
| Lancio | Ott 2026 | 12 | €162 | €1.256 | -€1.094 |
| M+3 | Gen 2027 | 65 | €878 | €1.200 | -€322 |
| M+6 | Apr 2027 | 140 | €1.890 | €776 | +€1.114 |
| M+12 | Ott 2027 | 290 | €3.915 | €776 | +€3.139 |
| M+18 | Apr 2028 | 470 | €6.345 | €820* | +€5.525 |

*Costi aumentano leggermente a M+18 ottimistico per scalabilità Supabase/Vercel.

**Break-even:** M+3,5 circa (gennaio/febbraio 2027)
**MRR a 18 mesi dal lancio:** €6.345
**ARR a 18 mesi:** €76.140

**ALLERTA FORFETTARIO in scenario ottimistico:**
A M+12 (ottobre 2027), Pocket Office genera €3.915/mese = €46.980 ARR. Se Printmast porta >€38.020 nello stesso anno, si supera la soglia €85.000. **Vincenzo deve aprire SRL entro giugno 2027 nello scenario ottimistico.** Questo è un rischio pianificabile, non un problema — ma richiede azione preventiva.

---

### Riepilogo scenari — confronto a 18 mesi dal lancio

| Metrica | Pessimistico | Realistico | Ottimistico |
|---------|-------------|------------|-------------|
| Clienti paganti | 65 | 205 | 470 |
| MRR | €683 | €2.415 | €6.345 |
| ARR (proiezione) | €8.196 | €28.980 | €76.140 |
| Ricavi cumulativi 18 mesi | €6.800 | €27.800 | €78.000 |
| Break-even raggiunto | No (M+20) | Sì (M+6,5) | Sì (M+3,5) |
| Rischio cap forfettario | Nessuno | Basso | CRITICO |
| Valutazione SRL necessaria | No | Da monitorare | Entro M+9 |

---

## 5. COSTI STIMATI — DETTAGLIO

### Costi infrastruttura (mensili, stimati)

| Voce | Tier attuale | Costo mensile | Note |
|------|-------------|---------------|------|
| **Vercel** | Hobby (gratuito ora) → Pro al lancio | €0 → €20 | Pro necessario per custom domain, analytics, team |
| **Supabase** | Free tier ora → Pro al lancio | €0 → €25 | Free tier: 500 MB DB, 1 GB file. Pro: 8 GB DB, necessario oltre 50 utenti attivi |
| **Dominio** | .it o .com su Namecheap/Aruba | €1,50 (÷12 da €18/anno) | Acquistare subito per non perderlo |
| **Stripe / Lemonsqueezy** | — | % transazioni: 1,4% + €0,25 EU cards | Su €500 MRR: ~€14/mese. Su €2.000 MRR: ~€53/mese |
| **GitHub** (Teams) | Free ora | €0 | Sufficiente per progetto singolo sviluppatore |
| **Resend / Postmark** (email transazionale) | Free fino 3.000 email/mese | €0 → €20 | Necessario per notifiche, onboarding, password reset |
| **Loom / Scribe** (supporto async) | — | €0-€12 | Opzionale, utile da M+6 |
| **Analytics (Posthog o Plausible)** | — | €0-€9 | Plausible: €9/mese. Essenziale per capire il churn |

### Riepilogo costi fase per fase

| Fase | Periodo | Costi infrastruttura/mese | Costi totali/mese (con tempo Vincenzo) |
|------|---------|--------------------------|----------------------------------------|
| Sviluppo MVP | Ora → Nov 2026 | €0-€5 | €1.800 (solo costo opportunità) |
| Lancio | Dic 2026 → Giu 2027 | €46,50-€60 | €1.260 |
| Crescita early | Lug 2027 → Dic 2027 | €56,50-€80 | €776-€800 |
| Scala | Gen 2028+ | €80-€150 | €800-€870 |

### Costi una tantum (setup)

| Voce | Costo stimato | Quando |
|------|--------------|--------|
| Dominio (1° anno) | €18-€25 | Subito — urgente |
| Logo / brand identity | €0 (FdP interno) | Ante lancio |
| Marketing lancio (social ads, contenuti) | €200-€500 | Dic 2026 |
| Consulenza fiscale SRL (se necessaria) | €800-€1.500 | M+9-M+12 ottimistico |
| **Totale una tantum** | **€1.018-€2.025** | — |

---

## 6. KPI FINANZIARI DA MONITORARE

| KPI | Formula | Target realistico a M+12 |
|-----|---------|--------------------------|
| MRR | Somma abbonamenti ricorrenti mensili | €1.414 |
| ARR | MRR × 12 | €16.968 |
| Churn rate | Clienti persi / clienti inizio mese | < 3% |
| LTV (Lifetime Value) | MRR medio ÷ churn rate | €393 (a 3% churn) |
| CAC (Customer Acquisition Cost) | Spesa marketing ÷ nuovi clienti | < €30 |
| LTV/CAC ratio | — | > 3x (target: 13x) |
| MRR netto (dopo costi infra) | MRR - costi fissi | > €0 da M+6 |
| Mesi runway | Cash disponibile ÷ burn mensile | > 6 mesi sempre |

**Nota LTV:** Con churn 3% e MRR medio €11,78 → LTV = €393. Il CAC deve stare sotto €131 per un ratio LTV/CAC > 3x. Con acquisizione organica il CAC è quasi zero — questo è il vantaggio di un prodotto community-led.

---

## 7. RACCOMANDAZIONI CFO

1. **Acquistare il dominio oggi.** Costo: €18-25. Rischio di perderlo: reale. Nessuna ragione per rimandare.

2. **Non usare il freemium come alibi.** Il limite a 5 clienti su Starter deve essere duro. Se si alza, si distrugge la conversione. I beta tester devono diventare Pro, non restare su Starter.

3. **Tenere traccia del mix annuale/mensile dal primo giorno.** Gli abbonamenti annuali distorcono il MRR se non normalizzati. Usare un foglio di calcolo dedicato (vedi file Excel già presenti in questa cartella).

4. **Aprire SRL prima di aver bisogno di farlo.** Nel regime forfettario, quando i numeri migliorano velocemente non c'è tempo per reagire. La soglia di €85.000 non è lontana se Printmast cresce e Pocket Office decolla. Pianificare la transizione a M+9 nello scenario realistico come analisi esplorativa, non di emergenza.

5. **Non contare Stripe nelle proiezioni MRR.** Le fee di transazione vanno detratte dal MRR lordo. Il netto è quello che entra nel conto corrente.

6. **Monitorare il churn prima del MRR.** Un churn al 5% distrugge qualsiasi proiezione di crescita. Serve un meccanismo di retention attivo (email onboarding, check-in 30 giorni, reminder valore) prima ancora che il prodotto sia grande.

7. **Break-even psicologico vs reale.** Il break-even sull'infrastruttura (5 clienti) è facile e arriva subito. Il break-even sul costo del tempo di Vincenzo (66 clienti) è quello che conta davvero. Non festeggiare il primo, lavorare sul secondo.

---

*Documento prodotto da Sofia CFO — Agente FdP | Revisione raccomandata a M+3 dal lancio commerciale*
*Prossimo aggiornamento previsto: settembre 2026 (pre-lancio)*
