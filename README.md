# Falvorn Global Admissions (FGA)

**Your future. Beyond borders.** · Powered by Falvorn AI

[Live research pilot](https://global-admissions-ai.vercel.app/) | [Architecture demo source](docs/architecture-demo.html) | [Architecture diagram](docs/architecture.svg)

![Animated isometric architecture](docs/architecture.svg)

## Overview
Korea-first international admissions research platform designed for evidence-based university discovery and private student assessment. The current release is a pilot, not a production admissions decision system.

## Implementation status
| Capability | Status |
|---|---|
| Responsive web interface and Python FastAPI | Implemented |
| City-filtered university discovery | Implemented: six unverified discovery leads |
| Bulk local file selection and profile checklist | Implemented; files are not analyzed or uploaded |
| PDF/DOCX extraction, OCR, LLM assessment | Planned |
| Verified program, tuition and scholarship database | Planned |
| Eligibility matching, authentication, private storage | Planned |
| Production security and end-to-end validation | Pending |

## Architecture
The animated SVG depicts the target architecture; dashed modules are planned. Open `docs/architecture-demo.html` locally in a browser for an interactive CSS perspective view and module descriptions. GitHub renders SVG images but may suppress animation; HTML scripts do not execute in GitHub's file viewer.

## Repository layout
```
api/index.py             FastAPI entry point and served homepage
backend/universities.py  Discovery catalog and city filter
frontend/index.html      Student interface source
docs/architecture.svg    Animated isometric diagram
docs/architecture-demo.html Interactive standalone demo
tests/test_catalog.py    Catalog unit tests
requirements.txt        Python dependencies
vercel.json              Deployment configuration
```

## Local development
Python 3.10+ recommended.
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install uvicorn
python -m uvicorn api.index:app --reload
python -m unittest discover -s tests
```
Open http://127.0.0.1:8000/. On Windows activate with `.venv\\Scripts\\activate`.

## API
- GET / — homepage
- GET /api/index — discovery catalog
- GET /api/index?city=Busan — city filter

## Evidence and privacy
Official source starting point: [Study in Korea](https://www.studyinkorea.go.kr/). Program-level requirements are not verified. Never infer eligibility from university names. Future records must include program, intake, official source and verification date. Do not upload sensitive records to an unverified service. No admission or visa guarantees.

## Deployment and roadmap
Current Vercel deployment uses direct source deployment; automatic GitHub integration remains unresolved. Proposed stack: Python document extraction, OCR, free-tier LLM, PostgreSQL and authentication. Provider privacy, quotas, security and hosting compatibility must be validated before activation. No paid services are required by the current pilot.

## Ownership
Falvorn AI branding. No open-source license is granted by this README; licensing terms remain to be confirmed by the repository owner.
