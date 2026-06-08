# Radiopharm AI — System Architecture

> **Tagline:** From target to theranostic — AI-powered radiopharmaceutical discovery platform.

---

## 1. Product Vision

A web application that guides researchers (and you, building in public) through the entire radiopharmaceutical discovery pipeline:

**Clinical Input** (a cancer target / biomarker) → **Evidence Synthesis** (literature) → **Candidate Design** (chelator, linker, repurposing) → **Synthetic Validation** (route planning) → **Shareable Blueprint**

The app bridges nuclear medicine clinical knowledge and computational chemistry — two worlds that rarely talk to each other.

---

## 2. Core User Personas

| Persona | Need | App Entry Point |
|---------|------|----------------|
| **NM Researcher** | "What theranostic agents exist for target X? What's in the literature?" | Literature search + theranostic matching |
| **Radiochemist** | "Can I design a novel chelator for isotope Y? Can I repurpose an approved drug?" | Chelator studio + repurposing engine |
| **Nuclear Medicine Tech (you)** | "Show the full pipeline from target to blueprint — portfolio piece." | Full workflow |
| **Investor / Collaborator** | "What is the state of the art in radiopharma AI?" | Literature browse + published blueprints |

---

## 3. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        React Frontend                        │
│  (Next.js — Dashboard, Workflow Studio, Blueprint Viewer)    │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTPS / REST + WebSocket
┌────────────────────────▼────────────────────────────────────┐
│                    FastAPI Backend                            │
│  ┌─────────────┐ ┌───────────┐ ┌──────────┐ ┌───────────┐  │
│  │ Auth/Users  │ │ Workflow  │ │ Search   │ │ Blueprint │  │
│  │ Service     │ │ Engine    │ │ Service  │ │ Generator │  │
│  └─────────────┘ └───────────┘ └──────────┘ └───────────┘  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │            AI / Compute Layer (async tasks)           │   │
│  │  ┌──────────┐ ┌──────────┐ ┌─────────┐ ┌─────────┐  │   │
│  │  │Literature│ │Chelator  │ │Drug     │ │Synth    │  │   │
│  │  │Engine    │ │Generator │ │Repurpose│ │Planner  │  │   │
│  │  └──────────┘ └──────────┘ └─────────┘ └─────────┘  │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────┐
│                      Data Layer                               │
│  ┌──────────┐ ┌──────────────┐ ┌───────────┐ ┌──────────┐  │
│  │PostgreSQL│ │Vector DB     │ │Redis       │ │S3 / GCS │  │
│  │(structured│(Chroma/PGvec) │ │(queue)    │ │(artifacts│  │
│  │ data)    │ │(embeddings)  │ │           │ │ PDFs)   │  │
│  └──────────┘ └──────────────┘ └───────────┘ └──────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. Module Specifications

### 4.1 Frontend (Next.js)

```
/                     Landing / dashboard
/targets              Target browser & search
/targets/:id          Target detail + theranostic matches
/chelators            Chelator browser + design studio
/repurpose            Drug repurposing tool
/synthesize           Synthesis planner
/blueprints           Saved blueprint library
/blueprints/:id       Blueprint detail (PDF/report view)
/literature           Literature search & browse
/pipeline             Full workflow wizard (target → blueprint)
```

**Key UI Patterns:**
- **Workflow Wizard** — step-by-step: Target → Literature → Design → Synthesis → Blueprint
- **Interactive molecule viewer** — SMILES input + RDKit.js 2D/3D rendering
- **Data tables with inline scoring** — for candidate ranking
- **Dark mode** (it's nuclear medicine — everything looks better in dark mode)

### 4.2 Backend Modules

#### 4.2.1 Literature Engine
```
Endpoint:  POST /api/literature/ingest  —  POST /api/literature/search
Task:      literature.ingest_paper(url)  —  literature.extract_entities(doc_id)

What it does:
- Pull papers from arXiv, PubMed via API
- Extract entities: targets, isotopes, chelators, SMILES, binding affinities
- Embed abstracts → vector DB for semantic search
- Tag & structure into PostgreSQL (authors, journal, year, key findings)
- Compute structured research log entry (targets found, key claims, entity list)
- Write research log to vault `research-logs/` on completion
```

#### 4.2.2 Target → Theranostic Matcher
```
Endpoint:  GET /api/targets?q=PSMA  —  GET /api/targets/:id/matches
Task:      matching.find_theranostic_pairs(target_id)

What it does:
- Query structured KB of known theranostic agents (PSMA-617, DOTATATE, etc.)
- Match by target protein → list diagnostic isotope (Ga-68, Cu-64) + therapeutic isotope (Lu-177, Ac-225)
- Show clinical trial phase, known chelator, linker strategy
- Score by evidence strength (phase III > phase I > preclinical)
```

#### 4.2.3 Chelator / Linker Design Studio
```
Endpoint:  POST /api/chelators/generate  —  GET /api/chelators/library
Task:      chelator.design(target_isotope, constraints)

What it does:
- Generate novel chelator SMILES via fine-tuned MolGPT / GraphVAE
- Filter by: MW < 500, cLogP < 4, donor atom count, synthetic accessibility
- Predict metal-binding affinity (docking or ML model)
- Rank and return top-10 with composite score
- Browse known chelators: NOTA, DOTA, DOTAGA, HxPA, DFO*, etc.
```

#### 4.2.4 Drug Repurposing Engine
```
Endpoint:  POST /api/repurpose/search
Task:      repurpose.find_candidates(drugbank_id, target_id)

What it does:
- Morgan fingerprint similarity search against theranostic lead compounds
- Docking overlay check — chelator attachment won't break binding
- ADME delta filter (ΔcLogP, Δsolubility, Δmetabolic stability)
- Return ranked candidates with attachment point annotation
```

#### 4.2.5 Synthetic Route Planner
```
Endpoint:  POST /api/synthesize/plan
Task:      synthesis.plan_route(candidate_smiles)

What it does:
- Run retrosynthesis (AiZynthFinder or similar)
- Filter routes for radiochemistry feasibility (chelator-attachment SMIRKS, metal incorporation)
- Rank by yield, atom economy, protecting group count
- Return step-by-step route with predicted yields + references
```

#### 4.2.6 Blueprint Generator
```
Endpoint:  POST /api/blueprints/create  —  GET /api/blueprints/:id
Task:      blueprint.assemble(workflow_id)

What it does:
- Combine all workflow outputs into a single artifact
- Generate: markdown summary + PDF download + shareable link
- Write complete research log entry to vault `research-logs/`
- Push to GitHub blueprints repo (optional)
```

#### 4.2.7 Research Log — Vault Sync

Every module produces a structured research log entry when it completes. These logs are written to the Second Brain vault as markdown files, creating a persistent research diary.

```
Research log schema:
  ## YYYY-MM-DD: <Module Name> — <Brief Title>
  
  **Action:** what was done
  **Inputs:** target, SMILES, literature references
  **Outputs:** results summary, scores, file paths
  **Key Findings:** 2-3 bullet points
  **Sources:** DOIs / URLs
  **Next Steps:** suggested follow-up
```

Logs accumulate in `~/Secondbrain/wiki/projects/nm-ai-drug-discovery/research-logs/` and become the raw material for any downstream use (LinkedIn content, portfolio updates, literature review). The app itself is purely scientific — vault is the bridge to visibility.

### 4.3 Workflow Engine

The **Workflow Engine** orchestrates multi-step jobs. A user can run a "full pipeline" or individual modules.

```
Workflow state machine:
  DRAFT → LITERATURE_SEARCH → TARGET_MATCHING → 
  CHELATOR_DESIGN / REPURPOSING → SYNTHESIS_PLANNING → 
  BLUEPRINT_READY → PUBLISHED
```

Each step is an async task (via Celery / Redis). The frontend polls progress via WebSocket.

---

## 5. Data Model (Key Entities)

```
Target
  - id, name (e.g., "PSMA"), gene_symbol, protein_class
  - aliases, description, uniprot_id

TheranosticPair
  - id, target_id (FK)
  - diagnostic_isotope, therapeutic_isotope
  - chelator, linker_strategy
  - clinical_trial_phase, evidence_score
  - known_agents[] (e.g., "177Lu-PSMA-617")

Chelator
  - id, name, smiles, mol_formula
  - donor_atoms, denticity
  - compatible_isotopes[]
  - logP, MW, synthetic_accessibility_score

LiteratureEntry
  - id, title, authors, journal, year, doi, url
  - abstract, key_findings, extracted_entities (JSON)
  - embedding (vector), tags[]

Workflow
  - id, user_id, status, created_at
  - target_id, literature_ids[], chelator_ids[]
  - repurpose_candidates[], synthesis_routes[]
  - blueprint_id

Blueprint
  - id, workflow_id (FK)
  - report_markdown, report_pdf_url
  - vault_log_path, github_url
  - is_published

ResearchLog
  - id, module, workflow_id (FK, nullable)
  - content (markdown), vault_path
  - created_at
```

---

## 6. Technology Stack

| Layer | Choice | Why |
|-------|--------|-----|
| **Frontend** | Next.js 14+ (React, TypeScript) | SSR for SEO, App Router, portfolio-friendly |
| **UI** | Tailwind CSS + shadcn/ui | Dark mode, fast prototyping, clean design |
| **Molecule viz** | RDKit.js / Mol* | SMILES → 2D/3D rendering in browser |
| **Backend** | FastAPI (Python 3.11+) | Async, Pydantic models, auto-docs, ML-native |
| **Auth** | Supabase or Auth0 | Social login, magic link, RBAC |
| **Database** | PostgreSQL + pgvector | Structured data + vector embeddings in one DB |
| **Queue** | Celery + Redis | Async task processing for heavy AI jobs |
| **AI/ML ** | Ollama, Sentence Transformers, RDKit, OpenBabel | Local-first. Mistral 7B, BGE-small, MolGPT, AiZynthFinder |
| **Literature** | arXiv API, PubMed API, Semantic Scholar API | Paper ingestion |
| **Storage** | S3-compatible (MinIO / AWS S3) | PDFs, molecule images, blueprints |
| **Deploy** | Railway / Fly.io / Vercel (frontend) | Simple deployment, good free tier |
| **Monitoring** | Sentry + Grafana | Error tracking, task monitoring |

---

## 7. API Design

```
GET    /api/v1/health

# Auth
POST   /api/v1/auth/register
POST   /api/v1/auth/login
GET    /api/v1/auth/me

# Literature
POST   /api/v1/literature/ingest       # { url, source }
GET    /api/v1/literature/search       # ?q=PSMA+chelator&page=1
GET    /api/v1/literature/:id
DELETE /api/v1/literature/:id

# Targets
GET    /api/v1/targets                 # ?q=PSMA&cancer_type=prostate
GET    /api/v1/targets/:id
GET    /api/v1/targets/:id/matches     # theranostic pairs

# Chelators
GET    /api/v1/chelators               # known chelator library
GET    /api/v1/chelators/:id
POST   /api/v1/chelators/generate      # { isotope, constraints }

# Repurposing
POST   /api/v1/repurpose/search        # { drugbank_id?, target_id?, smiles? }

# Synthesis
POST   /api/v1/synthesize/plan         # { smiles }

# Workflows
POST   /api/v1/workflows               # create workflow
GET    /api/v1/workflows               # list mine
GET    /api/v1/workflows/:id           # get full state
POST   /api/v1/workflows/:id/step      # advance to next step
WS     /api/v1/workflows/:id/ws        # real-time progress

# Blueprints
POST   /api/v1/blueprints              # generate from workflow
GET    /api/v1/blueprints/:id
GET    /api/v1/blueprints/:id/pdf
```

---

## 8. Implementation Phases

### Phase 0 — Foundation (2-3 weeks)
> Project scaffold, database, auth, deploy pipeline.

```
Goal: Working FastAPI + Next.js skeleton deployed, ready to build on.

Deliverables:
  ✅ Next.js project with Tailwind + shadcn/ui, dark mode
  ✅ FastAPI project with modular structure (routers, services, models)
  ✅ PostgreSQL schema (Target, Chelator, LiteratureEntry, Workflow, Blueprint)
  ✅ Alembic migrations
  ✅ Auth (Supabase or Auth0)
  ✅ Docker Compose for local dev (API + DB + Redis)
  ✅ Deploy to Railway / Fly.io
  ✅ CI/CD (GitHub Actions)
```

### Phase 1 — Literature Intelligence Engine (2-3 weeks)
> The literature knowledge base. Immediate standalone value.

```
Goal: Ingest papers, extract entities, search semantically. Build the knowledge graph.

Deliverables:
  ✅ Literature ingestion from arXiv + PubMed APIs
  ✅ Entity extraction pipeline (LLM + regex for targets, isotopes, chelators, SMILES)
  ✅ Embedding generation (text-embedding-3-small or similar)
  ✅ Semantic search API endpoint
  ✅ Literature browser UI (search, filter, read, tag)
  ✅ Vault sync — research logs written to `research-logs/`
  ✅ Seed DB with 50+ radiopharma papers
```

### Phase 2 — Target → Theranostic Matcher (2 weeks)
> Clinical side of the app. The "show me what works for this cancer" feature.

```
Goal: Structured theranostic knowledge base + matching engine.

Deliverables:
  ✅ TheranosticPair data model + seed data (PSMA, FAP, SSTR2, etc.)
  ✅ Target browser + detail page UI
  ✅ Target → theranostic pair matching endpoint
  ✅ Clinical trial phase tracking + evidence scoring
  ✅ Integration: literature results feed into target pages
```

### Phase 3 — Computational Chemistry Suite (3-4 weeks)
> The heavy AI modules: chelator design, drug repurposing, synthesis planning.

```
Goal: Run de novo design + repurposing + synthesis planning from the browser.

Deliverables:
  ✅ Chelator knowledge base browser (NOTA, DOTA, DOTAGA, HxPA, DFO, etc.)
  ✅ Generative chelator design (MolGPT fine-tuned or GPT + SMILES filter)
  ✅ Physicochemical filtering + scoring pipeline
  ✅ Drug repurposing similarity search (RDKit Morgan fingerprints)
  ✅ ADME delta calculator (pkCSM API or local models)
  ✅ Synthetic route planner (AiZynthFinder integration)
  ✅ Async task queue (Celery + Redis) for all compute jobs
  ✅ Molecule viewer (RDKit.js) in UI
```

### Phase 4 — Workflow Engine + Blueprint Generator (2 weeks)
> Connect all modules into a guided pipeline. Generate output artifacts.

```
Goal: End-to-end workflow from target to blueprint.

Deliverables:
  ✅ Workflow state machine + orchestration
  ✅ WebSocket progress updates
  ✅ Step-by-step wizard UI
  ✅ Blueprint report generator (markdown → PDF)
  ✅ Vault sync — full workflow research log written to `research-logs/`
  ✅ Blueprint library (saved, shared, published)
  ✅ GitHub integration (push blueprint as repo)
```

### Phase 5 — SaaS / Service Layer (ongoing)
> Multi-user, API access, premium features.

```
Goal: Make it a real product.

Deliverables:
  ✅ Organization/team accounts
  ✅ API key management + rate limiting
  ✅ Usage tracking + billing (Stripe)
  ✅ Premium features: batch processing, higher compute limits, custom models
  ✅ Admin dashboard
  ✅ Public API for programmatic access
```

---

## 9. Directory Structure

```
nm-ai-drug-discovery/
├── frontend/                  # Next.js app
│   ├── src/
│   │   ├── app/               # App router pages
│   │   ├── components/        # Shared UI components
│   │   ├── lib/               # API client, utils
│   │   └── types/             # TypeScript types
│   ├── public/
│   ├── tailwind.config.ts
│   └── package.json
│
├── backend/                   # FastAPI app
│   ├── app/
│   │   ├── api/               # Route handlers
│   │   │   └── v1/
│   │   ├── models/            # SQLAlchemy models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   ├── tasks/             # Celery tasks (AI/ML)
│   │   ├── core/              # Config, auth, DB
│   │   └── main.py
│   ├── alembic/               # DB migrations
│   ├── Dockerfile
│   └── pyproject.toml
│
├── infra/                     # Infrastructure
│   ├── docker-compose.yml
│   └── nginx/
│
├── scripts/                   # Data seeding, helpers
├── ARCHITECTURE.md            # This file
├── README.md
└── PRD.md                     # Product requirements doc
```

---

## 10. Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| **Monorepo** | Backend + frontend in one repo | Simplifies dev workflow, one CI pipeline, easy for portfolio |
| **Async everything** | FastAPI async + Celery | Literature ingestion and ML tasks take seconds to minutes — can't block the API |
| **pgvector** | Embeddings in PostgreSQL | One less service to manage; good enough for < 100K papers |
| **AI models** | Open-source first (Ollama + Sentence Transformers + RDKit) | Zero cost, private, no API keys. Cloud API as optional fallback for speed |
| **Next.js over plain React** | SSR for literature pages | SEO matters for public blueprints and blog-like content |
| **Monorepo over microservices** | Simpler deploy, single codebase | For MVP/portfolio, monolith is faster. Split later if needed |

---

## 11. Open-Source AI Strategy

All AI tasks are designed to run locally with open-source models. Cloud APIs are an optional speed upgrade, never a requirement.

### Model Map

| Task | Open-Source Model | Size | RAM | Fallback Cloud API |
|------|-------------------|------|-----|--------------------|
| Entity extraction | Mistral 7B / Qwen 2.5 7B (via Ollama) | ~4GB (Q4) | 8GB | Claude / GPT-4o |
| Semantic embeddings | BGE-small-en-v1.5 | ~500MB | CPU | text-embedding-3-small |
| SMILES generation | MolGPT / LlaSMol / SMILES-LSTM | ~500MB–2GB | 4GB | Replicate / Modal |
| Drug similarity | RDKit Morgan fingerprints | N/A | CPU | N/A |
| ADMET prediction | admetSAR / DeepPurpose-local | ~1GB | 2GB | ADMETlab API |
| Retrosynthesis | AiZynthFinder | ~2GB | 4GB | IBM RXN / Reaxys |
| Summary / text generation | Mistral 7B (via Ollama) | ~4GB | 8GB | Claude / GPT-4o |

### Abstraction Layer

Every AI call goes through a `model_registry` that routes to the configured backend:

```
model_registry.resolve("entity_extraction")
  → backend: "ollama" | "openai" | "anthropic"
  → model: "mistral:7b" | "gpt-4o" | "claude-sonnet-4"
```

Configuration via environment variable:
```
AI_BACKEND=ollama       # default
AI_BACKEND=cloud        # opt-in premium
```

This lets you develop entirely offline (zero cost, zero API keys), and only switch to cloud when you need speed or scale.

### Hardware Requirements by Tier

| Tier | Hardware | Experience |
|------|----------|------------|
| **Development** | Apple Silicon (M1+) 16GB+ | Everything runs. 7B models at 10-20 tok/s. Full pipeline local. |
| **Minimal** | Intel Mac / 8GB RAM | 7B models slow (2-4 tok/s) but work. BGE + RDKit fast. Drop to 3B models if needed. |
| **Server** | Linux + GPU (RTX 3090+) | Batch processing, fine-tuning, 70B models. |

---

## 12. Success Criteria

By end of Phase 4:
- A user can input a cancer target (e.g., "PSMA") and get:
  1. Curated literature summary
  2. Known theranostic agents with evidence scores
  3. Novel chelator candidates or repurposed drug candidates
  4. Synthetic route plan
  5. Downloadable blueprint report (PDF/markdown)
- The app is deployed and accessible at a public URL
- Every module run produces a research log in the vault
- The vault `research-logs/` directory is populated with 5+ entries
- The GitHub repo is well-documented and portfolio-ready

---

## 13. Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| AI models generate unrealistic molecules | High | Hard physicochemical filters + synthetic accessibility scoring |
| Literature ingestion is slow/noisy | Medium | Async queue + human review step before indexing |
| Local model performance on low-RAM machines | Medium | Default to Mistral 7B Q4; fallback to 3B models; cloud API as paid upgrade |
| Too broad scope → never ship | High | Phase 1 is standalone valuable; ship early, ship often |
| RDKit.js / molecule rendering complexity | Low | Use well-documented libraries; fallback to static images |

---

## 14. Future Possibilities (Post-Phase 5)

- **Dosimetry integration** — connect with NM AI Dosimetry project (MONAI dose prediction)
- **Patient-specific theranostic recommendation** — combine patient genomics + imaging + target
- **Collaborative peer review** — let radiochemists comment on blueprints
- **Marketplace** — connect blueprint authors with CROs / radiolabelling labs
- **Continual learning** — fine-tune models on new literature automatically
