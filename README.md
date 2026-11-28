<div align="center">

# FALVORN GLOBAL ADMISSIONS

**Your future. Beyond borders.**

Korea-first international education discovery & student preparation.

[Launch website](https://global-admissions-ai.vercel.app/) · [Explore architecture](https://global-admissions-ai.vercel.app/architecture) · [API](https://global-admissions-ai.vercel.app/api/index)

`Python` · `FastAPI` · `Vercel` · `Research pilot`

</div>

![Animated isometric system architecture](docs/architecture.svg)

## The experience

FGA brings university discovery, a personal shortlist and bulk document preparation into one responsive workspace. The longer-term objective is evidence-based academic assessment and university matching for international applicants, starting with South Korea.

| Discover | Prepare | Verify |
| --- | --- | --- |
| Search six university leads across four cities | Select multiple files in one place | Follow official university links |
| Save leads to a session shortlist | Set degree, field and intake | Check preparation progress |
| Filter by city and name | Remove files and detect duplicates | Treat unverified facts as unknown |

**Release boundary:** This is a research pilot. Document content is not extracted or uploaded; AI, verified eligibility, scholarship and tuition matching, authentication and persistent storage are not enabled.

## Interactive architecture

[Open the architecture lab](https://global-admissions-ai.vercel.app/architecture) to explore modules in a CSS 3D perspective view. Implemented and planned modules are labeled explicitly. The animated SVG illustrates the conceptual system, not runtime telemetry; GitHub may suppress SVG animation. The HTML demo also runs locally from [docs/architecture-demo.html](docs/architecture-demo.html).

## System design

| Layer | Implemented today | Next release gate |
| --- | --- | --- |
| Student experience | Responsive interface, shortlist, bulk local files | Accessible browser tests |
| Python API | Homepage, architecture lab, city catalog | Structured assessment API |
| Document engine | File selection only | Validated PDF/DOCX extraction and OCR |
| Evidence catalog | Six unverified leads | Official program and intake records |
| AI & matching | Not enabled | Provider privacy, grounding and eligibility tests |
| Data protection | No server document uploads | Auth, private storage, isolation, deletion |

## Run locally

Python 3.10+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install uvicorn
python -m uvicorn api.index:app --reload
python -m unittest discover -s tests
```

Open http://127.0.0.1:8000/. Windows activation: `.venv\\Scripts\\activate`.

## API reference

| Method | Route | Purpose |
| --- | --- | --- |
| GET | / | Student workspace |
| GET | /architecture | Interactive architecture demo |
| GET | /api/index | All discovery leads |
| GET | /api/index?city=Busan | Filter by city |
| GET | /health | Service status |

## Repository map

```text
api/index.py                 FastAPI routes and packaged HTML
backend/universities.py      Catalog and city filtering
frontend/index.html          Student experience source
docs/architecture.svg        Animated system visualization
docs/architecture-demo.html  Interactive architecture lab
tests/test_catalog.py        Catalog tests
requirements.txt             Python dependencies
vercel.json                  Deployment settings
```

The API embeds the HTML for serverless packaging; keep embedded and standalone sources synchronized when deploying.

## Evidence, privacy & release gates

- Study portal: [Study in Korea](https://www.studyinkorea.go.kr/). Exact program requirements must be checked with official intake notices.
- No tuition, scholarship, eligibility or admission outcomes are inferred from discovery leads.
- File selection is session-only; the browser does not send files to the API. File extension and size checks are UI controls, not security scanning.
- Planned document processing, accounts, LLM and funding tools must pass privacy, security and evidence validation before activation.
- Direct Vercel deployment is used while GitHub automatic deployment remains unresolved. No paid service is needed for this pilot.

## Ownership

Powered by Falvorn AI. No open-source license is granted by this README. Licensing terms remain subject to confirmation by the repository owner.
