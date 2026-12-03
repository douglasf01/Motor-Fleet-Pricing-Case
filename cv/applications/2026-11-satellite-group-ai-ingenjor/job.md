# Satellite Group AB: AI-ingenjör (Stockholm)

- Link: https://pn.recman.page/job/492594 (Recman, via Platsbanken)
- Recruiter: Professionals Nord (direct recruitment, employed by Satellite Group). Contact: Lucas Bryggman,
  leveranschef
- Location: Stockholm, Sankt Eriksgatan 119. Hybrid, the office is the base. Full time, permanent
- Deadline: none stated. Ongoing selection, the ad may close early. Applications only through the form, not by e-mail
- Start: by agreement
- Language: the ad is in Swedish, so the CV is in Swedish
- Ad saved as `pdf_prints/AI-Ingenjör till Satellite Group AB_1.pdf` (print from 2026-11-29, moved from
  `applications/`)

## Process notes

- Checked against the tracker on 2026-11-29: no earlier Satellite Group application.
- The form starts with "Steg 1 av 3: Ladda upp CV". No cover letter is asked for, so `cover-letter.tex` from the
  Swedish template was removed. A short letter was written on request as plain text (`cover-letter.txt`), with
  no date, subject or reference lines (as for A Hub).
- **Connection:** Satellite Group owns OnePartnerGroup, Professionals Nord, Nercia and Newr. Douglas worked as an
  assembler at OnePartnerGroup AB in Motala (Nov to Dec 2020, face shield production). It is not on this CV.
- Location: the header says "Göteborg, flyttar till Stockholm" and the profile "Flyttar till Stockholm", as in the
  Friday CVs. The "open to relocating" wording was only for the If applications (Douglas, 2026-11-29).

## Ad (summary of the saved PDF)

A small group team reporting to the group's Chief Data and Performance Officer. LLM agents with tool calls,
integrations with business systems and data across the value chain (prospecting, candidate matching, delivery,
finance), from prototype to production, plus technical ownership of the AI platform.

Tasks: design and build LLM agents (tool calls, structured output, human control where needed); lead projects
internally and with vendors, so that code, documentation and knowledge stay in the group; integrate agents with
business systems and data sources through APIs; technical sparring partner for the group's data projects such as
the shared data warehouse; evaluation and follow-up of the agents' quality, cost and business value; permissions,
data isolation and protection against LLM-specific threats.

Wanted: LLM solutions, preferably agents, built at work in a company setting; fluent programming, preferably
Python; solutions taken to production in a cloud environment with CI/CD; agents and automated flows (tool calls,
RAG, prompt design, evaluation); data understanding with SQL, data models and API integrations; Swedish at
business level. "Det viktiga är vad du har byggt och hur snabbt du lär dig nytt, inte antalet år i yrket."
Backgrounds named include analysts or controllers who have built their own BI solutions and AI agents.

Merits: Azure; evaluation and observability for LLM solutions; LLM security (prompt injection, data leakage); AI
use cases in sales, delivery or finance with measurable effect.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| LLM solutions, preferably agents, built at work in a company setting | **Partly.** The agent assistant is an own project. At work: LLM fine-tuning and serving at Himode |
| Fluent programming, preferably Python | Python throughout. Programming row |
| Taken to production in the cloud with CI/CD | Agent assistant on Google Cloud Run with Terraform; 53 tests run on every change. **Partly CI/CD**: the deploy workflow exists but has not run (README), so only the tests are claimed |
| Tool calls, structured output | Coordinating agent with structured output (Pydantic), search and SQL tools, MCP server |
| Human control where needed | **Not met** |
| RAG, prompt design, evaluation | Hybrid search, a source for every claim, 32 labelled test questions, answer time and cost |
| SQL, data models, API integrations | SQL agent and BigQuery; Databases course project (ER model, BCNF and 4NF, PostgreSQL); REST API in FastAPI; ingestion from two external sources. MCP tool for a tracking site |
| Evaluation and follow-up of quality, cost and business value | Test questions, 3.4 s and about 0.2 US cents per answer, dashboard of volume, answer time and cost. Business value not measured |
| Permissions, data isolation, LLM threats | Rules in code, not prompts: refusal without a cited source, date filter applied by the server, SQL tool limited to one read-only SELECT on one view, least-privilege service account per part, rate limit and daily cap. **No explicit prompt-injection defence** |
| Lead projects with vendors, own solutions | **Not met** |
| Data warehouse sparring | **Partly.** BigQuery in the assistant, the Databases course |
| Swedish at business level | Native |
| Merit: Azure | **Not met.** Google Cloud |
| Merit: AI use case in finance with measurable effect | **Partly.** OCR invoice extraction evaluated at Partille, no measured effect on the CV |
| Analyst or controller with own BI solutions | Partille: own Power BI reports used by the departments for budget planning |
| Self-driven, communicative, makes the technology understandable | Own projects end to end; Himode weekly meetings and documented experiments |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser, started from the Friday AI
Engineer CV (2026-11-25):

- Profile: agents with tool calls, structured outputs and RAG to a cloud service in production, measured quality,
  answer time and cost, the finance office with own Power BI reports and the invoice scanning evaluation.
- Agent assistant with four bullets: agents and tools, rules in code (the ad's permissions and data isolation),
  evaluation with answer time and cost, operations with service accounts, rate limits, logging and tests.
  Facts re-checked in the repository on 2026-11-29 (commit f020ebb).
- MCP server for tool use. The Databases course project for data models.
- Partille with two bullets, own BI reports first (the ad names controllers with their own BI solutions).
- Himode with two bullets: fine-tuning and serving, documentation and weekly meetings.
- Skills: generative AI, evaluation and operations, data (SQL, data modelling, REST API, Power BI), cloud with
  service accounts and permissions.
- Left out: NATO, TabPFN, forecasting, live stock prices, password manager, pricing case, home cluster, tutoring,
  earlier jobs (including OnePartnerGroup, see process notes).

## Notes

- My wording, for Douglas to check:
  - RAG: "Reglerna ligger i koden och inte i prompterna. Ett svar utan hämtad källa byts mot beskedet att stöd
    saknas." and "SQL-verktyget kan bara köra en SELECT-fråga mot en vy, med enbart läsbehörighet."
  - Partille: "Byggde egna Power BI-rapporter".
  - Letter: "Där lärde jag mig att en lösning bara skapar värde när den används." (echoes the ad's "mäter
    framgång i vad som faktiskt används"; a similar line was in the Swedbank letter).

## Log

- 2026-11-29: created, CV built (one page), no cover letter (not asked for)
- 2026-11-29: relocation wording back to "flyttar till Stockholm" (header and profile), CV rebuilt
- 2026-11-29: short personligt brev written (cover-letter.txt)
- 2026-11-29: letter shortened (181 to about 110 words), OnePartnerGroup sentence removed
- 2026-11-29: applied (sent via Professionals Nord (Recman) with CV and cover-letter.txt)
