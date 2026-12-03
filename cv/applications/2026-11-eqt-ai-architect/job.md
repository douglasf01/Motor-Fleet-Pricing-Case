# EQT Group: AI Architect / AI Engineer, EQT Real Estate (Stockholm)

- Link: https://job-boards.eu.greenhouse.io/eqtpartners/jobs/4936187101
- Title: "AI Architect" in the listing, "AI Engineer" in the ad text. AI team at EQT Real Estate
- Location: Stockholm
- Deadline: none stated
- Contact: none given
- Language: the ad is in English, so the CV is in English
- Ad saved as `pdf_prints/Job Application for AI Architect at EQT Group_1.pdf` (print from 2026-11-29, moved from
  `applications/`). The print also shows the Greenhouse form

## Process notes

- Checked against the tracker on 2026-11-29: no earlier EQT application.
- Greenhouse form: CV, optional cover letter, education (school, degree, discipline), LinkedIn, and two required
  free-text questions:
  1. "Describe a situation where you used AI to support your thinking or work. What did it do well — and where
     did you have to rely on your own judgment?"
  2. "EQT is committed to being the most AI-literate investment organisation in the world. What does that ambition
     mean to you — and how would you contribute to it?"
- Required selects: work authorisation sponsorship (No, Swedish citizen), current or former EQT employee (No),
  current industry, and **"Please confirm you are located in Stockholm, Sweden?"**. Douglas lives in Gothenburg and
  is moving to Stockholm, so the answer needs care (the CV header says "Gothenburg, moving to Stockholm").
- The ad asks for "an experienced software engineer". Douglas is a graduate; that is the main risk.

## Ad (summary of the saved PDF)

Build and scale the AI infrastructure used across EQT Real Estate, so investors and operators can create and remix
tools from process automation to analytics and interactive applications. Work directly with users, own small
projects end to end, and turn successful experiments into shared platform capabilities. Voice, web and chat
surfaces, connecting models to systems, data and tools.

Tasks: build AI tools alongside users; prototype and ship agentic systems on EQT Real Estate's in-house AI harness;
turn unstructured, business-critical material into agent-ready information; connect internal systems, vendor
products, APIs and data sources; turn patterns into shared platform capabilities; own projects with a senior
infrastructure engineer.

Essential: strong software engineering with Python and modern application development; hands-on building with
language or multimodal models, model APIs, retrieval, agents or AI tooling; APIs, databases, backend services, data
pipelines or cloud; experimental mindset with judgment about what must be reliable, observable and maintainable;
clear communication and building with non-technical colleagues; ownership of loosely defined problems, fast from
idea to a working product. Nice to have: agentic systems in production; reusable AI platform capabilities or
internal developer tooling; investment, real estate or other data-intensive business.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Experienced software engineer | **Not met as stated.** Graduate in January 2027. Own deployed projects and one summer at Himode |
| Python and modern application development | FastAPI service with a web page and REST API; live stock prices web app (TypeScript, React, Node.js, WebSocket) |
| Language models, model APIs, retrieval, agents | Multi-agent assistant (Gemini, LangGraph, hybrid search); MCP server; LLM fine-tuning and serving at Himode |
| APIs, databases, backend, data pipelines, cloud | Scheduled ingestion pipeline from two external sources, BigQuery, PostgreSQL and SQLite, Cloud Run, Terraform |
| Unstructured material into agent-ready information | First RAG bullet: press releases, 682 report PDFs split into passages with page numbers, search indexes, trades table |
| Connect systems, APIs and data sources | Nasdaq's news service and Finansinspektionen's register; BigQuery; MCP tool for a tracking site |
| Experimental mindset with engineering judgment (reliable, observable, maintainable) | Single-agent baseline against the full team; rules in code; 53 tests in CI; logs and dashboard; rate limit and daily cap |
| Building with non-technical colleagues, explaining simply | Partille: found out what colleagues needed and built it (Power BI reports used for budget planning, OCR test). Himode weekly presentations |
| Ownership of loosely defined problems, idea to working product | Himode's open question; thesis from concept to a weekly system; the assistant from idea to a live service |
| Nice: agentic systems in production | **Partly.** A deployed demo service, not a production system with business users |
| Nice: reusable platform capabilities, internal tooling | **Not met** as such |
| Nice: investment or data-intensive business | Himode (investment firm), thesis on portfolio allocation, accounting for SEK 1 billion of municipal fund investments |

Not covered: years as a software engineer, voice interfaces, building on someone else's AI harness or platform,
real estate.

## How the CV was tailored

One page, ordered Profile, Experience, Projects, Education, Skills, started from the If Generative AI Specialist CV
(2026-11-29):

- Profile: AI tools from idea to working product, the assistant described by the ad's "agent-ready" task, the
  investment background (Himode, thesis) and building tools for finance colleagues. Claude Code daily.
- Himode as investment research: datasets, CatBoost and fine-tuned LLMs, then the SGLang backend and reporting.
- Partille with two bullets: building for colleagues (the ad's "build alongside users"), then payments and the
  SEK 1 billion investment accounting.
- Assistant with four bullets: unstructured sources made agent-ready, agents and rules in code, evaluation against
  a single agent, the web page, REST API and operations. Facts re-checked in the repository on 2026-11-29.
- Live stock prices for modern application development (TypeScript, React, Node.js, WebSocket). MCP server for
  connecting tools to agents.
- Thesis with its result and the weekly paper trading, kept apart so the result is not read as a paper-trading
  result.
- Left out: NATO, TabPFN, forecasting, pricing case, password manager, drawing program, home cluster, tutoring,
  earlier jobs.

## Notes

- My wording, for Douglas to check:
  - Profile: "Background in investment research (a summer at an investment firm, a thesis on portfolio
    allocation)".
  - RAG: "Turned unstructured material into agent-ready sources" (the ad's own phrase).
- Form answers: question 1 in `form-answer-ai-judgment.txt`, question 2 in `form-answer-ai-literacy.txt`.
  Facts from the RAG README (question set "drafted with AI assistance", hybrid worse than embeddings on press
  releases because of missing Swedish stemming). My wording, for Douglas to check: that Claude Code was used
  "to write and refactor code" in that project, and the whole of the second answer.
- The location question and an optional cover letter are not written yet.

## Log

- 2026-11-29: created, CV built (one page)
- 2026-11-29: answers to the two free-text questions written
- 2026-11-29: applied (sent via Greenhouse with CV and the two free-text answers in the folder (ai-judgment, ai-literacy))
