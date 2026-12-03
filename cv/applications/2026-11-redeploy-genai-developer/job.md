# Redeploy: GenAI Developer (Data, Analytics & AI, Stockholm)

- Link: https://careers.redeploy.com/jobs/7489283-genai-developer
- Location: Stockholm, hybrid work and flexible hours. Full-time
- Deadline: not stated
- Contact: not stated
- Language: the ad is in English, so the CV is in English
- Ad saved as `pdf_prints/GenAI Developer - Redeploy_1.pdf` (print from 2026-11-30, moved from `applications/`)

## Process notes

- The print does not show the application form, whether a cover letter is asked for, or any questions.
- Header keeps "Gothenburg, Sweden" and the profile ends "Relocating to Stockholm" (Douglas's wording from the Visa
  CV, 2026-11-30).
- The ad says nothing about years of experience. It asks for "production experience" with RAG and Azure, which
  Douglas does not have from a job. The CV shows the deployed project and claims nothing more.

## Ad (summary of the saved PDF)

Redeploy helps Nordic enterprises build and run cloud, data and AI platforms (Azure, AWS, Databricks). The GenAI
Developer owns the AI application layer end to end in client engagements of 6 to 18 months: ingestion, retrieval,
reasoning, responses and the lightweight interface in front of users. Closest to the end customer: turns a business
problem into a use-case, gathers requirements, aligns stakeholders and ships a production system people use. Works
with Data Engineers and Platform Engineers.

Examples: a production RAG system over regulatory documentation for a financial services client (ingestion, answer
generation, quality evaluation, front-end); an agentic FinOps solution that reasons over infrastructure data to cut
cloud cost; AI capability building at enterprise clients (use-case workshops, requirements, architecture advice on
agents and coding tools).

Who you are: cares whether AI systems actually work and finds failure modes before production; cares about the user
interface; from full-stack or ML/data; already building AI solutions (side project, POC or new framework); close to
users, can run a requirements workshop and explain why a retrieval pipeline underperforms.

What you bring: requirements engineering and stakeholder management; strong Python and software engineering (clean
code, testing, version control, system design); production RAG (chunking, embedding models, vector search, hybrid
retrieval, reranking, retrieval evaluation); agentic frameworks (LangChain, LlamaIndex, AutoGen or CrewAI) with tool
use, memory management and multi-agent orchestration; Azure AI Services or Azure OpenAI in production; lightweight
front-ends for AI applications.

Strong plus: multi-agent architecture, front-end (React, Streamlit), containers and MLOps, regulated industries,
Azure AI-102, consulting experience, Swedish.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Requirements and stakeholder management, technical and non-technical audiences | Partille: "Found out what colleagues needed and built it" (profile and entry). Himode: findings presented to the founder, a C-suite executive at Plejd |
| Strong Python, clean code, testing, version control, system design | The RAG project: lint and 58 tests in CI against a scripted fake model, supervisor, specialist and judge design. Programming row (FastAPI, Pydantic, pytest, ruff, Git) |
| RAG: chunking | Passages of up to 700 characters split by page, so report answers cite the page |
| RAG: embedding models, vector search | Multilingual E5 embeddings, dense search |
| RAG: hybrid retrieval | BM25 and E5 combined by reciprocal rank fusion, date filters inside every search |
| RAG: reranking | **Not covered.** The project fuses rankings (RRF) but has no reranking model. Not claimed |
| RAG: retrieval evaluation | Labelled questions, answer and refusal rates, date leaks, baseline of one agent; found why hybrid search lost to embeddings alone |
| Agentic frameworks, tool use, multi-agent orchestration | LangGraph supervisor routing to specialists that call search and SQL tools in parallel, judge agent. MCP server (a tool built for an LLM agent) |
| Agent memory management | **Not covered.** The assistant answers single questions without conversation memory |
| Azure AI Services or Azure OpenAI in production | **Not covered.** Google Cloud (Cloud Run, BigQuery, Vertex AI) instead. See the note on cloud adapters |
| Lightweight front-ends | Web client of the RAG assistant (profile and first bullet). React dashboard in Live Stock Prices |
| Finds failure modes before production | Guardrails in code (refusal without a source, no date leaks, read-only SQL), the evaluation, out-of-memory tracing at Himode, NATO models validated on held-out scenarios, thesis validation |
| Already building AI solutions | RAG assistant, MCP server, Himode fine-tuning |
| Plus: multi-agent architecture | The RAG assistant |
| Plus: React or Streamlit | Live Stock Prices (React, TypeScript) |
| Plus: containers and MLOps | Docker on Cloud Run, Terraform, GitHub Actions, MLflow, vLLM and SGLang serving |
| Plus: regulated industries | Partly: an investment firm (Himode), a municipal finance office, and a RAG over the financial regulator's insider-trade register. No regulated client work |
| Plus: Azure AI-102, consulting experience | Not covered |
| Plus: Swedish | Languages row |
| FinOps example (cloud cost) | Token and cost logging per question in the RAG project (bullet 5) |
| Coding tools advisory | Claude Code (daily) in the Programming row |

## How the CV was tailored

One page, ordered Profile, Experience, Projects, Education, Skills (what has been built comes first), from the If
Generative AI Specialist and OpenAI Applied AI Engineer CVs:

- Profile: GenAI applications in Python end to end, the RAG system with hybrid retrieval, guardrails, evaluation, CI
  and a web client; the finance office as the stakeholder side; "Relocating to Stockholm".
- Himode: fine-tuning with a CatBoost baseline, serving with vLLM and SGLang and the out-of-memory fixes, then the
  presentation to the founder.
- Partille in one bullet led by the requirements work.
- RAG project with five bullets in the ad's own order: the system and the web client, retrieval (chunking,
  embeddings, hybrid, RRF), guardrails, evaluation, operations. Facts re-checked in the repository on 2026-11-30.
- Live Stock Prices for the React front-end (a strong plus). MCP server for tool use. NATO in one bullet (the README
  rule) for held-out validation.
- Education short: the thesis framed as a production system, the BSc as one line.
- Skills: GenAI and agents, programming (with React and Claude Code), cloud and MLOps, LLM training, languages.

Left out, with the reason:

- Cut for space after the first build ran to two pages: the Evaluation skills row (the evaluation is in the RAG
  bullets), the MSc course list, the BSc thesis line, "Documented every experiment" at Himode, and the fine-tuning
  sentence in the profile (shown by Himode).
- TabPFN, forecasting, pricing case, statistics coursework, password manager, drawing program, home cluster,
  tutoring, earlier jobs: nothing in the ad asks for them.

## Notes

- Facts checked 2026-11-30 in `new_repos/Swedish-Disclosure-RAG` (commit f020ebb): `disclosures/index.py`
  (`CHUNK_CHARS = 700`, split per page), `disclosures/retrieve.py` (BM25 and E5 fused by reciprocal rank fusion,
  `RRF_K = 60`), `disclosures/static/index.html` (the web client served at `GET /`), `pytest --collect-only`
  (58 tests from 53 test functions), README tables (25 of 25 answerable answered, 6 of 7 refused, no leaks, 18 of 25
  for the press specialist alone).
- Discrepancy found: the shared `entries/projects/disclosure-rag.tex` and `sv/entries/projects/disclosure-rag.tex`
  say 24 of the 25 answerable questions were answered. The README (unchanged since the first commit) says 25 of 25.
  The Deloitte CV, sent 2026-11-30, says "24 av de 25", an understatement. Not changed in the shared files yet.
- Cloud adapters: only `disclosures/cloud/` imports a cloud SDK, so moving the assistant to Azure means one module
  and the Terraform. Not on the CV; worth saying in an interview when Azure comes up.
- Form answers, written 2026-11-30 so they do not overlap:
  - "What made you apply for this role, and why Redeploy?": `form-answer-why-role-and-redeploy.txt`. The role and
    the firm only (the application layer, the ad's RAG example, the definition of done, 6-18 month engagements, two
    career paths). All Redeploy facts from the ad.
  - "What should your next role give you that you don't have today?": `form-answer-next-role.txt`. The gaps: real
    clients and users, a delivery team, Azure (with AI-102), enterprise security and compliance, senior review.
  - "Describe briefly an AI system you've built ...": `form-answer-ai-system.txt`. The RAG assistant, the role (built
    alone: the repository has three commits, all by Douglas) and production status (public demo on Cloud Run, capped
    at 50 questions a day, not a client system). Includes the live demo link from the README.
  - My wording, for Douglas to check: "the part of AI work I have spent most of my own time on", "would like to
    certify in (AI-102)", and "built my AI systems on my own or in a small research setting".
- My wording, for Douglas to check: "building tools for colleagues outside tech" in the profile, and "Found why hybrid
  search lost to embeddings alone".

## Log

- 2026-11-30: created, CV built (one page)
- 2026-11-30: three form answers written (why the role and Redeploy, next role, an AI system)
- 2026-11-30: applied (sent via careers.redeploy.com with the CV and the three form answers in the folder (why the role and Redeploy, next role, an AI system))
