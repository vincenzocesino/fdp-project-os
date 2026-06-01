# FdP — Project Factory
### AI-Augmented Project Management OS

> *An operational system for running a multi-project consultancy using Claude as the intelligence layer.*

Built and maintained by [Vincenzo Cesino](https://www.linkedin.com/in/vincenzocesino) — Business Controller, EU Project Finance specialist, and AI practitioner.

---

## What this is

FdP (Fabbrica dei Progetti — "Project Factory") is my personal operating system for managing a portfolio of projects simultaneously. It combines:

- **EU project management methodology** (PCM, PMBOK, PRINCE2) as the structural backbone
- **12 specialized AI agents** built on Claude, each with defined responsibilities, behaviors, and output formats
- **A project lifecycle framework** from ideation to delivery, applied consistently across every project

This is not a demo. It runs 10 active projects across print, SaaS, fashion, data analytics, consulting, edtech, and publishing.

---

## Architecture

```
FdP/
├── _FDP_MASTER/
│   ├── 00_CHARTER/         ← Founding document and mission
│   ├── 01_BRAND/           ← Identity and communication
│   ├── 02_METODOLOGIA/     ← PM framework (PCM + PMBOK + Agile)
│   ├── 03_DIGITALE/        ← Digital strategy
│   ├── 04_AGENTI/          ← 12 AI agents (see below)
│   └── 05_COMMERCIALE/     ← Services catalog, equity terms
│
├── _TEMPLATES/             ← Reusable project templates
│
├── P001_PRINTMAST/         ← Print & Communication company
├── P002_POCKET_OFFICE/     ← SaaS PWA (Next.js + Supabase)
├── P003_STAJ_APPER/        ← Streetwear brand (Naples)
├── P004_BETTING_SYSTEM/    ← Python/Streamlit analytics tool
├── P007_SUPER_BATTAGLIA/   ← HTML5 edutainment game
├── P008_ULISSE_ODISSEA/    ← Children's book (Homer's Odyssey)
├── P009_RASSEGNA_STAMPA/   ← Daily press review service
└── P010_CEVI_CONSULTING/   ← International consulting arm
```

Each project folder follows the same 8-section structure:
`01_BRIEF / 02_PIANO / 03_ISTITUZIONALE / 04_COMUNICAZIONE / 05_ORGANIZZATIVO / 06_FINANZIARIO / 07_SVILUPPO / 08_MONITORAGGIO`

---

## The Agent Team

12 specialized AI agents, each with a defined identity, responsibilities, behaviors, and output formats. Activated via Claude Code in the terminal.

| Agent | Role | Core output |
|-------|------|-------------|
| **Marco PM** | Senior Project Manager | RAG status, risk alerts, MPR |
| **Elena Writer** | Institutional Writer | EU grant documents, reports, copy |
| **Luca Social** | Social & Communication | Editorial calendar, Meta Ads, content |
| **Sofia CFO** | Financial Analyst | P&L, cash flow, budget, KPIs |
| **Alessandro Dev** | Full-Stack Developer | Architecture, code, deploy |
| **Giulia Legal** | Legal & Contracts | Contracts, GDPR, equity, SRL setup |
| **Chiara Brand** | Brand Strategist | Naming, visual identity, positioning |
| **Roberto Sales** | Sales & BizDev | Pipeline, proposals, pricing, CRM |
| **Federica SEO** | SEO & Content | Keyword research, on-page, content plan |
| **Paola Ops** | Operations & Admin | SOPs, cash tracking, supplier mgmt |
| **Davide Print** | Print Specialist | Pre-press, materials, production |
| **Riccardo News** | Daily Press Review | Economy, politics, tech, sport briefing |

Each agent is defined in [`_FDP_MASTER/04_AGENTI/`](_FDP_MASTER/04_AGENTI/) with:
- Clear activation protocol
- Defined responsibilities and scope
- Behavioral rules (what it does, what it refuses to do)
- Standard output formats
- Academic and professional knowledge base

**Activation example:**
```
Attiva Marco PM — P002 Pocket Office
```
```
Attiva Sofia CFO — P001 Printmast — cash flow forecast Q3
```

---

## Methodology

The PM framework ([`_FDP_MASTER/02_METODOLOGIA/framework_pm.md`](_FDP_MASTER/02_METODOLOGIA/framework_pm.md)) is based on:

- **PCM** (Project Cycle Management) — EU Commission standard for funded projects
- **PMBOK** (PMI) — scope, schedule, cost, risk, stakeholder management
- **PRINCE2** — controlled stages, clear governance
- **Agile** — iterative delivery for tech projects

This combination reflects my background: 6+ years managing EU-funded projects (ICT-PSP, Horizon Europe) and multinational corporate controlling.

---

## Active Portfolio

| Code | Project | Sector | Status |
|------|---------|--------|--------|
| P001 | Printmast | Print & Communication | 🟢 Active |
| P002 | Pocket Office | SaaS / PWA | 🟡 In development |
| P003 | Staj Apper | Fashion / Streetwear | 🟡 In development |
| P004 | Betting System | Python / Data Analytics | 🟡 In development |
| P007 | Super Battaglia 3D | HTML5 Game / Edtech | 🟡 In development |
| P008 | L'Odissea dei Piccoli | Children's Publishing | 🟢 Complete |
| P009 | Rassegna Stampa | News / Media Service | 🟡 In development |
| P010 | CEVI Consulting | International Consulting | 🟢 Active |

---

## Why I built this

I needed a system that could hold the complexity of running multiple projects simultaneously — without losing context, quality, or control.

The insight: AI agents work best when they have **clear role definitions, explicit behavioral rules, and structured output formats**. Generic prompting produces generic results. Agents with identity, scope, and accountability produce work I can actually use.

Every agent in this system went through multiple iterations before it earned its place. The ones that stayed are the ones that behave consistently and know what they don't know.

---

## Stack

- **AI:** Claude (Anthropic) via Claude Code CLI
- **Languages:** Python, TypeScript/Next.js, Markdown
- **Data:** Supabase (PostgreSQL), Excel, Streamlit
- **Methodology:** PCM / PMBOK / PRINCE2 / Agile
- **Deploy:** Vercel, Netlify, local

---

## About

**Vincenzo Cesino** — Business Controller & AI Practitioner

10+ years in financial controlling across multinational environments (PVH Corp / Tommy Hilfiger, Amsterdam) and EU institutional project management (Linked Heritage, European Commission Grant 270905, 22 countries).

Currently building FdP as a strategic consultancy that applies EU project methodology and AI to help SMBs and founders execute from idea to result.

- LinkedIn: [linkedin.com/in/vincenzocesino](https://www.linkedin.com/in/vincenzocesino)
- Email: vincenzo.cesino@gmail.com

---

*FdP — Project Factory | Founded May 2026 | Castellammare di Stabia, Italy*
