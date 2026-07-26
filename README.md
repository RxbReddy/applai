# ApplAI — Job Hunting Copilot

An AI-powered job hunting copilot designed not to maximize application volume, but to maximize **interview invitation probability**.

---

## 🌟 Philosophy

- **Quality > Quantity**: High-fit opportunities beat spray-and-pray applications.
- **Truthfulness > Keyword Stuffing**: Never invent skills or experience. Phrasing & ordering optimization only.
- **Interview Conversion > Application Count**: Every feature directly enhances interview odds.
- **Clean Architecture**: Provider pattern, Repository pattern, and State Machine pipelines.

---

## 🏗 System Architecture

```
                                +-------------------+
                                | Next.js Dashboard |
                                +---------+---------+
                                          |
                                    REST API (FastAPI)
                                          |
           +------------------------------+------------------------------+
           |                              |                              |
+----------v----------+        +----------v----------+        +----------v----------+
| Job Provider Engine |        | AI Provider Engine  |        | Storage Provider    |
| (Adzuna, LinkedIn)  |        | (Gemini, OpenAI)    |        | (Local, S3)         |
+----------+----------+        +----------+----------+        +----------+----------+
           |                              |                              |
           +------------------------------+------------------------------+
                                          |
                               +----------v----------+
                               |   Database Layer    |
                               | (PostgreSQL/SQLite) |
                               +---------------------+
```

---

## 📁 Folder Structure

```
applai/
├── backend/
│   ├── api/             # FastAPI App, Routers & Middleware
│   ├── agents/          # AI Prompt Agents (Research, Scoring, ATS)
│   ├── config/          # Pydantic Settings & Environment
│   ├── database/        # Async SQLAlchemy Engine & Base Mixins
│   ├── models/          # Declarative ORM Database Models
│   ├── prompts/         # Jinja2 Prompt Templates
│   ├── providers/       # Abstract Provider Interfaces & Implementations
│   ├── repositories/    # Async Generic & Entity Repositories
│   ├── schemas/         # Pydantic Request/Response Schemas
│   ├── services/        # Business Logic & Pipeline Engine
│   ├── utils/           # Structured Logging, Retry, Normalizers
│   ├── pyproject.toml   # Python Dependencies & Tool Configuration
│   └── Dockerfile
├── frontend/
│   ├── app/             # Next.js 15 App Router pages & layouts
│   ├── components/      # UI & Layout Navigation components
│   ├── lib/             # Typed API Client
│   ├── types/           # TypeScript Types matching Pydantic
│   ├── package.json
│   └── Dockerfile
├── tests/               # Pytest Suite (Repositories, Services, API)
├── docker-compose.yml   # Multi-container orchestration
└── README.md
```

---

## 🚀 Development Setup

### Backend

```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -e ".[dev]"
uvicorn backend.api.main:app --reload
```

Backend API Docs available at: `http://localhost:8000/api/v1/docs`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard UI available at: `http://localhost:3000`

### Docker Compose (Full Stack)

```bash
docker compose up --build
```

---

## 🧪 Running Tests

```bash
pytest backend/tests/ -v
```

---

## 🛣 Roadmap

- ✅ **Milestone 1 — Foundation**: Schema, abstractions, FastAPI skeleton, Next.js 15 App Router dashboard shell.
- ✅ **Milestone 2 — Job Search & Aggregation**: Multi-provider job search (Adzuna stub), fingerprint-based deduplication.
- ✅ **Milestone 3 — Company Intelligence**: Gemini 2.0 Flash company research & 7-day intelligent caching.
- ✅ **Milestone 4 — Job Match Scoring Engine**: 5-dimension weighted scoring (skills, experience, culture, salary, location), 24h caching, re-score API, `ScoreCard` UI component with radial gauge.
- 🔜 **Milestone 5 — ATS Engine & Resume Tailoring**: Truth-preserving ATS audit reports and versioned resume tailoring stubs in place.
- 🔜 **Milestone 6 — Production Polish**: Real-time SSE status updates, PDF exporter, live analytics charts.
