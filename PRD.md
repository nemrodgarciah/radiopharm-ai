# Product Requirements Document: Radiopharm AI

**Version:** 1.0
**Date:** 2026-06-08
**Status:** Draft

---

## 1. Executive Summary

Radiopharm AI is a web application that accelerates radiopharmaceutical drug discovery by bridging clinical nuclear medicine knowledge with computational chemistry. The platform takes a cancer target (e.g., PSMA, FAP, SSTR2) and guides the researcher through the full discovery pipeline: literature evidence synthesis → theranostic pair matching → chelator/linker design → drug repurposing analysis → synthetic route planning → publishable blueprint report.

The core value proposition is compressing what currently takes months of literature review and manual cross-referencing into an interactive workflow that produces structured, evidence-based outputs in minutes. The app is built with open-source AI models running locally by default (Ollama, RDKit, AiZynthFinder), making it free, private, and API-key-independent.

**MVP Goal:** A user can input a cancer target, get a curated literature summary + known theranostic agents with evidence scores, and download a blueprint report — all running locally with zero API keys.

---

## 2. Mission

**Mission:** Democratize radiopharmaceutical discovery by giving every nuclear medicine researcher access to AI-powered tools that previously required computational chemistry expertise.

**Core Principles:**

- **Scientific rigor first** — every suggestion is grounded in published literature with evidence scores
- **Open-source by default** — no vendor lock-in, runs offline, auditable models
- **Clinical + chemical bridge** — speak both the NM clinician's and radiochemist's language
- **Build in public** — the app is itself a portfolio piece, documenting the journey

---

## 3. Target Users

| Persona | Background | Pain Point | App Entry |
|---------|-----------|------------|-----------|
| **NM Researcher** | Clinician or scientist investigating new theranostic targets | Manually searching PubMed, cross-referencing isotopes and chelators, tracking clinical trials | Literature search + theranostic matching |
| **Radiochemist** | Chemist designing novel radiopharmaceuticals | Limited access to AI tools; manual molecular design iterations | Chelator studio + repurposing engine |
| **NM Resident / Student** | Learning the field | No single resource connects targets → isotopes → chelators → synthesis | Full workflow wizard |
| **Industry R&D Scientist** | Pharma/biotech evaluating new candidates | Slow literature-to-lead pipeline, missed prior art | Batch blueprint generation |

---

## 4. MVP Scope

### In Scope (Phase 0–4)

**Core Functionality**

- ✅ Target browser with search (by name, gene, cancer type)
- ✅ Literature ingestion from PubMed/arXiv + entity extraction
- ✅ Semantic search across ingested literature
- ✅ Theranostic pair matching (diagnostic + therapeutic isotope per target)
- ✅ Known chelator library browser (NOTA, DOTA, DOTAGA, HxPA, DFO\*, etc.)
- ✅ Drug repurposing similarity search (Morgan fingerprints)
- ✅ ADMET delta filtering for repurposing candidates
- ✅ Synthetic route planning (AiZynthFinder)
- ✅ Workflow wizard (step-by-step target → blueprint)
- ✅ Blueprint report generation (markdown + PDF)
- ✅ Molecule viewer (RDKit.js, 2D/3D)
- ✅ Research log vault sync (markdown to Second Brain)

**Technical**

- ✅ Local-first AI (Ollama + Sentence Transformers + RDKit)
- ✅ Async task queue for heavy compute
- ✅ FastAPI REST API + Next.js frontend
- ✅ PostgreSQL + pgvector
- ✅ Dark mode UI

### Out of Scope (Phase 5+)

- ❌ Multi-user / team accounts
- ❌ API key management and rate limiting
- ❌ Billing / Stripe integration
- ❌ Batch processing for enterprises
- ❌ Custom model fine-tuning UI
- ❌ Dosimetry integration (NM AI Dosimetry project)
- ❌ Patient-specific theranostic recommendation
- ❌ Collaborative peer review on blueprints
- ❌ Marketplace / CRO matching

---

## 5. User Stories

1. **As a** nuclear medicine researcher, **I want to** search for a target (e.g., "PSMA") **so that** I can see all known theranostic agents, their clinical trial phases, and evidence scores in one place.

2. **As a** radiochemist, **I want to** browse and compare known chelators (NOTA vs DOTA vs DOTAGA) **so that** I can select the right scaffold for my isotope of interest.

3. **As a** researcher investigating a new target, **I want to** ingest a paper by URL **so that** the app extracts targets, isotopes, chelators, and binding affinities automatically.

4. **As a** drug repurposing researcher, **I want to** input a known drug SMILES **so that** I can see if attaching a chelator is feasible and how ADME properties change.

5. **As a** radiochemistry student, **I want to** follow a step-by-step workflow wizard **so that** I learn the full discovery pipeline from target identification to synthetic route.

6. **As a** principal investigator, **I want to** generate a downloadable blueprint report **so that** I can share findings with my lab or include in grant applications.

7. **As a** developer, **I want to** run the entire app locally with no API keys **so that** it's a zero-cost, self-contained portfolio piece anyone can clone and run.

---

## 6. Core Architecture & Patterns

### High-Level Architecture

```
Next.js Frontend  ←→  FastAPI Backend  ←→  Task Queue (Celery/Redis)
                                              ↕
                                       AI Layer (Ollama, RDKit, AiZynthFinder)
                                              ↕
                                       PostgreSQL + pgvector + Vault (file sync)
```

### Key Design Patterns

- **Module-per-service** — each of the 6 backend modules is an independent Python package with its own router, service, and task definitions
- **Model Registry** — all AI calls go through an abstraction layer that routes to local (Ollama) or cloud backend based on a single env var
- **Workflow State Machine** — `DRAFT → LITERATURE_SEARCH → TARGET_MATCHING → CHELATOR_DESIGN/REPURPOSING → SYNTHESIS_PLANNING → BLUEPRINT_READY → PUBLISHED`
- **Vault-first persistence** — structured data lives in PostgreSQL, but every module also writes human-readable markdown to the vault's `research-logs/` for long-term reference and content reuse

### Directory Structure

```
nm-ai-drug-discovery/
├── frontend/                  # Next.js app
│   └── src/
│       ├── app/               # App router pages
│       ├── components/        # Shared UI components
│       └── lib/               # API client, utils
├── backend/                   # FastAPI app
│   └── app/
│       ├── api/               # Route handlers
│       │   └── v1/
│       ├── models/            # SQLAlchemy models
│       ├── schemas/           # Pydantic schemas
│       ├── services/          # Business logic
│       ├── tasks/             # Celery tasks (AI/ML)
│       └── core/              # Config, auth, DB
├── infra/                     # Infrastructure
│   ├── docker-compose.yml
│   └── nginx/
├── scripts/                   # Data seeding, helpers
├── ARCHITECTURE.md
├── PRD.md
└── README.md
```

---

## 7. Tools/Features

### Module 1 — Literature Intelligence Engine

- Ingest papers by PMID, DOI, or arXiv ID
- LLM-based entity extraction (targets, isotopes, chelators, SMILES, binding affinities)
- Semantic search over embeddings (BGE-small)
- Tagged bibliography with evidence scoring
- Research log sync on each ingestion

### Module 2 — Target → Theranostic Matcher

- Target lookup by name, gene symbol, cancer type
- Theranostic pair display (diagnostic isotope + therapeutic isotope)
- Known agent examples (177Lu-PSMA-617, 68Ga-DOTATATE, etc.)
- Clinical trial phase indicator + evidence strength score

### Module 3 — Chelator/Linker Design Studio

- Browse known chelator library (NOTA, DOTA, DOTAGA, HxPA, DFO\*, etc.)
- View physicochemical properties (MW, logP, donor atoms, denticity)
- Generate novel chelator SMILES via MolGPT
- Filter by isotope compatibility + synthetic accessibility

### Module 4 — Drug Repurposing Engine

- Input: DrugBank ID or SMILES
- Morgan fingerprint similarity against theranostic leads
- Docking overlay validation (preserves key binding?)
- ADME delta prediction (ΔcLogP, Δsolubility, Δmetabolic stability)
- Ranked candidate list with attachment point annotations

### Module 5 — Synthetic Route Planner

- Input: candidate SMILES (from Module 3 or 4)
- AiZynthFinder retrosynthesis
- Radiochemistry SMIRKS filter (must include chelator attachment + metal incorporation)
- Yield prediction + green chemistry scoring
- Step-by-step route with references

### Module 6 — Blueprint Generator + Vault Sync

- Assemble all workflow outputs into one artifact
- Markdown report + PDF download
- Research log written to `~/Secondbrain/wiki/projects/nm-ai-drug-discovery/research-logs/`
- GitHub blueprint repo push (optional)

---

## 8. Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Frontend | Next.js | 14+ (App Router) |
| UI | Tailwind CSS + shadcn/ui | Latest |
| Molecule Rendering | RDKit.js | Latest |
| Backend | FastAPI | 0.110+ |
| Python | Python | 3.11+ |
| Database | PostgreSQL + pgvector | 16+ |
| Queue | Celery + Redis | 5.4+ / 7+ |
| AI (Text) | Ollama (Mistral 7B) | Latest |
| AI (Embeddings) | Sentence Transformers (BGE-small) | 2.6+ |
| AI (Chemistry) | RDKit + OpenBabel + AiZynthFinder | 2024.09+ |
| Literature APIs | arXiv, PubMed, Semantic Scholar | — |
| Auth | Auth.js (NextAuth) v5 | 5.x |
| Containerization | Docker Compose | 3.8+ |
| Deployment | Railway / Fly.io | — |

### Key Python Dependencies

```
fastapi, uvicorn, sqlalchemy, alembic, psycopg2-binary
celery[redis], httpx, arxiv, pymedicine
rdkit, openbabel, aizynthfinder, selfies
sentence-transformers, transformers
weasyprint or pdfkit
```

---

## 9. Security & Configuration

### Authentication

- Auth.js (NextAuth) with GitHub + Google OAuth for MVP
- Magic link email auth as backup
- JWT session tokens, httpOnly cookies

### Configuration (Environment Variables)

```bash
# AI Backend
AI_BACKEND=ollama              # ollama | cloud
OLLAMA_BASE_URL=http://localhost:11434

# Cloud API fallback (optional)
OPENAI_API_KEY=
ANTHROPIC_API_KEY=

# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/radiopharm

# Auth
AUTH_SECRET=
GITHUB_ID=
GITHUB_SECRET=

# Vault (for research log sync)
VAULT_PATH=~/Secondbrain

# Storage
S3_ENDPOINT=
S3_ACCESS_KEY=
S3_SECRET_KEY=
```

### Security Scope

- ✅ OAuth 2.0 authentication
- ✅ API rate limiting (slow down, not block)
- ❌ SOC2 / HIPAA compliance (out of scope for MVP — no patient data)
- ❌ SSO / SAML
- ❌ Audit logging for enterprise

---

## 10. API Specification

```
Base URL: http://localhost:8000/api/v1

GET    /health

POST   /auth/register            { email, password, name }
POST   /auth/login               { email, password }
GET    /auth/me

POST   /literature/ingest        { url: "https://pubmed.ncbi.nlm.nih.gov/..." }
GET    /literature/search        ?q=PSMA+theranostic&page=1&limit=20
GET    /literature/{id}

GET    /targets                  ?q=PSMA&cancer_type=prostate
GET    /targets/{id}
GET    /targets/{id}/matches

GET    /chelators                ?isotope=Lu-177&page=1
GET    /chelators/{id}
POST   /chelators/generate       { isotope: "Lu-177", constraints: { max_mw: 500 } }

POST   /repurpose/search         { smiles: "..." }  # or { drugbank_id: "DB..." }

POST   /synthesize/plan          { smiles: "..." }

POST   /workflows                { target_id: "..." }
GET    /workflows
GET    /workflows/{id}
POST   /workflows/{id}/step      { action: "literature_search" }
WS     /workflows/{id}/ws

POST   /blueprints               { workflow_id: "..." }
GET    /blueprints/{id}
GET    /blueprints/{id}/pdf
```

---

## 11. Success Criteria

**MVP (end of Phase 4) is successful when:**

- ✅ User inputs a target (e.g., "PSMA") and gets: literature summary → theranostic matches → chelator candidates / repurposing candidates → synthetic route → downloadable blueprint
- ✅ Every module run writes a structured research log to the vault
- ✅ The app runs entirely locally with `docker compose up` and `ollama pull mistral:7b` — no API keys required
- ✅ Frontend loads in < 3s, API responds in < 500ms for non-AI endpoints
- ✅ AI tasks complete in < 2 minutes (literature ingestion), < 30 seconds (chelator generation)
- ✅ All chelator SMILES pass physicochemical sanity checks
- ✅ Blueprint PDF renders correctly with molecule images

---

## 12. Implementation Phases

### Phase 0 — Foundation (Weeks 1-2)

> Scaffold the monorepo, database, auth, and deployment.

- ✅ FastAPI project with modular structure
- ✅ Next.js project with Tailwind + shadcn/ui, dark mode
- ✅ PostgreSQL schema + Alembic migrations
- ✅ Auth.js integration
- ✅ Docker Compose for local dev
- ✅ CI/CD (GitHub Actions)
- ✅ Deploy to Railway / Fly.io

### Phase 1 — Literature Intelligence Engine (Weeks 3-5)

> Knowledge base that stands alone as a research tool.

- ✅ arXiv + PubMed ingestion endpoints
- ✅ Entity extraction pipeline (LLM + regex)
- ✅ Embedding generation + semantic search
- ✅ Literature browser UI
- ✅ Vault sync for each ingestion
- ✅ Seed with 50+ radiopharma papers

### Phase 2 — Target → Theranostic Matcher (Weeks 6-7)

> Clinical face of the app.

- ✅ TheranosticPair data + seed data
- ✅ Target browser + detail UI
- ✅ Evidence scoring + clinical trial phase tracking
- ✅ Literature → target page integration

### Phase 3 — Computational Chemistry Suite (Weeks 8-11)

> Heavy AI modules.

- ✅ Chelator library browser
- ✅ Generative chelator design (MolGPT)
- ✅ Physicochemical filtering pipeline
- ✅ Drug repurposing similarity search
- ✅ ADME delta prediction
- ✅ Synthetic route planner (AiZynthFinder)
- ✅ Celery task queue for async compute
- ✅ RDKit.js molecule viewer

### Phase 4 — Workflow + Blueprints (Weeks 12-13)

> End-to-end pipeline.

- ✅ Workflow state machine
- ✅ WebSocket progress updates
- ✅ Step-by-step wizard UI
- ✅ Blueprint generator (markdown → PDF)
- ✅ Blueprint library
- ✅ Full vault sync integration

### Phase 5 — SaaS Layer (Ongoing, Post-MVP)

- Multi-user accounts
- API keys + rate limiting
- Usage tracking + Stripe billing
- Admin dashboard

---

## 13. Future Considerations

- **Dosimetry integration** — plug in NM AI Dosimetry project (MONAI-based dose prediction for generated theranostic candidates)
- **Patient-specific matching** — input patient genomics + imaging to recommend best theranostic
- **Collaborative blueprints** — share, comment, version-control blueprints like GitHub
- **Marketplace** — connect blueprint authors with radiolabelling CROs
- **Continuous literature monitoring** — auto-ingest new papers matching saved targets
- **Fine-tuning UI** — fine-tune MolGPT on user's proprietary chelator data

---

## 14. Risks & Mitigations

| Risk | Impact | Likelihood | Mitigation |
|------|--------|-----------|------------|
| AI generates unrealistic molecules | High | Medium | Hard physicochemical filters + synthetic accessibility cutoff + human review step |
| Phase 3 AI modules too slow on consumer hardware | Medium | Medium | Mistral 7B Q4 quant; fallback to 3B models; cloud API as optional speed upgrade |
| Literature ingestion quality too noisy | Medium | High | Human review queue before indexing; confidence scoring on extracted entities |
| Too broad scope → never ships | Critical | Medium | Phase 1 ships standalone value; strict scope gating per phase |
| RDKit.js rendering breaks on complex molecules | Low | Low | Static image fallback; well-maintained library |

---

## 15. Appendix

### Related Documents

| Document | Location | Description |
|----------|----------|-------------|
| System Architecture | `ARCHITECTURE.md` | Full system design with 14 sections |
| Project Page (Vault) | `~/Secondbrain/wiki/projects/nm-ai-drug-discovery/README.md` | Vault project page |
| Vault Architecture | `~/Secondbrain/wiki/projects/nm-ai-drug-discovery/ARCHITECTURE.md` | Previous pipeline architecture |

### Data Sources for Seed

| Source | Content | License |
|--------|---------|---------|
| DrugBank | Approved drugs, SMILES | Free for academic use |
| ChEMBL | Bioactive molecules | CC BY-SA |
| PDB | Protein structures | Public domain |
| ClinicalTrials.gov | Theranostic trial phases | Public API |

### Already-Ingested Papers

| Paper | Focus |
|-------|-------|
| Chen et al. 2023 — *Mol Ther Nucleic Acids* | AI for drug discovery resources, methods, applications |
| Abbas et al. 2024 — *ChemBioChem* | Role of AI in drug design, polypharmacology, repurposing |
| Woo 2025 — *Nucl Med Mol Imaging* | AI for theranostic dosimetry (image quality, dose estimation) |
| Currie & Rohren 2026 — *J Nucl Med Technol* | SNMMI review: predictive dosimetry, radioligand design |
| Bilgin et al. 2024 — *Theranostics* | AI across full theranostics workflow (Mayo Clinic) |
| Veziroglu & Kalbi 2026 — *SNMMI* | Agentic AI limits in radiopharmaceutical design |
