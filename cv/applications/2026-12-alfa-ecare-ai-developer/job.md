# Alfa eCare: AI Developer (Development and TechOps, Malmö)

- Link: https://alfaecare.teamtailor.com/jobs/8790658-ai-developer (Teamtailor, job 8790658)
- Apply: through the Teamtailor page. **"Ansökan och bifogade dokument skrivs på svenska"**
- Deadline: not stated in the saved print
- Contact: Paula Fredh, Head of Development, paula.fredh@alfaecare.se (questions about the role). The recruitment is
  handled internally
- Form: tillsvidare, full time, start by agreement. Hybrid work possible
- Place: Malmö. Douglas lives in Gothenburg. Header keeps "Göteborg" and the profile ends "Flyttar till Malmö" (as in the
  Stockholm and Trollhättan CVs)
- Employer: Alfa eCare, part of the Dutch SDB Zorgt (about 500 people in Europe, about 140 in the Nordics). Business-
  critical systems for vård, omsorg and socialt arbete, used daily by municipalities and private providers
- Reports to the Technology & Architecture Manager, works with the developers in R&D
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/AI Developer - Alfa eCare_1.pdf` (print from 2026-12-06, moved from `applications/`)

## Process notes

- First application to Alfa eCare (checked against the tracker and all application folders 2026-12-07).
- Alfa eCare's customers are municipalities. Partille kommun (four years) is the closest Douglas comes to the customer
  side, so the profile names the municipality. It is finance, not care, so the plus for vård, omsorg or socialt arbete
  is not claimed.
- Personligt brev written 2026-12-07 at Douglas's request (the ad does not ask for one), then shortened from about 400
  to about 250 words the same day ("gör den kortare"): `cover-letter.tex`, built to
  `Personligt_brev_Douglas_Fernstedt.pdf` (one page), plain text in `cover-letter.txt`. "Hej Paula," (Paula Fredh, the
  contact named in the ad), no date or subject line. Why Alfa eCare (AI in the products and in how they are built,
  systems municipalities rely on) tied to the four years at Partille; Claude Code daily and the assistant (tool calls,
  security rules in code, the measured comparison, CI regardless of who or what wrote the code); Himode (second
  inference engine, out-of-memory runs, weekly meetings); the move to Malmö and a start in February 2027.
- Cut when shortening: the Partille details (payments, Power BI), the Azure gap with the cloud and model kept in one
  place (worth saying in an interview), the link to spreading AI-assisted ways of working in R&D.
- Letter, my wording for Douglas to check: "Kommunal verksamhet har jag sett inifrån", "så att ett svar utan hämtad
  källa aldrig når användaren" (it is replaced by a refusal), "oavsett om koden är skriven av mig eller med hjälp av
  ett AI-verktyg".
- Form question (mandatory), "Från AI-idé till fungerande lösning: Beskriv kort en AI-baserad lösning som du själv har
  utvecklat ...": `form-answer-ai-solution.txt` (2026-12-07, shortened to about 100 words at Douglas's request the same
  day). The disclosure assistant: what it does, the agents and techniques, the source rule, the evaluation, and how far
  it got (running on Cloud Run, open demo link, own project and not client work). Facts from the repo README (commit
  f020ebb), as for the CV. My wording, for Douglas to check: "Lösningen gick från prototyp till en tjänst i drift",
  "vem som helst kan prova tjänsten".

## Ad (summary of the saved PDF)

An AI Developer combining strong developer craft with AI and modern software development. At first the weight is on
concrete product development and delivery, with AI and modern tools used to raise the pace without giving up quality,
security or long-term maintainability. An important part is developing how AI is used in the development work itself:
sharing knowledge, trying new ways of working and tools, and spreading what works. Over time the role widens towards
prototyping, proofs of concept and technical experimentation.

Tasks: robust, secure and testable production code; hands-on work with AI-based solutions, integrations, APIs and
automation; AI-assisted development tools as a natural part of daily work; work with the teams on concrete delivery
needs; develop and try new ways of working for AI-assisted development and spread them in R&D; prototypes and proofs of
concept; technical design, code review, testing, problem solving and knowledge sharing; make sure AI-generated code and
content is reviewed to the same standard of quality and security as other work.

Person: a strong and curious software developer who likes building new things and solving problems in existing
systems; practical AI development experience; uses AI naturally when developing; not the number of years that matters
most; comfortable when not all answers are given; experiments to move forward, not as a goal in itself; likes building
things that are used.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Very good programming in C#/.NET and/or Python | Python throughout (FastAPI, pytest, pandas). **C#/.NET not claimed.** TypeScript, Java and C++ on the Programmering row |
| AI-based solutions with agent workflows, LLMs, tool calls and API integrations | The assistant: coordinating agent, specialist agents with tool calls for search and SQL, a final agent; served through an API and a web page. MCP server. Fine-tuned Gemma and Qwen at Himode |
| AI-assisted development (Copilot, Cursor, Claude Code, Codex or similar) | Claude Code daily (profile and AI-utveckling row). **Copilot, Cursor and Codex not claimed** |
| RAG, MCP, LLMOps, evals or model-agnostic architecture | RAG and MCP (assistant, MCP server). LLMOps: every question logged with response time and cost. Evals: 32 labelled questions, the agent team against one agent. Model-agnostic: the agents use only LangChain's common chat-model interface, so model and provider are changed in one place (`disclosures/cloud/llm.py`; only Gemini is implemented) |
| Azure, Azure AI Foundry or similar AI platforms | **Azure not claimed.** Similar: Google Cloud with Gemini via Vertex AI, Cloud Run, BigQuery |
| From prototype to production | Profile; the assistant "Designade, byggde och driftsatte"; the thesis taken from idea to a running system |
| Security for AI solutions, e.g. OWASP LLM Top 10 | **OWASP not named.** The assistant's rules are in code, not prompts: an answer without a retrieved source is replaced by a refusal, the SQL agent can only read from one view, questions are capped per minute and per day. These match OWASP's excessive agency, misinformation and unbounded consumption items. Not on the CV: a separate service account per part, and the answering service only has read access to the data |
| AI in business-critical or regulated environments | **Not met for AI.** Partille: daily payments of up to 100 million kronor and the municipality's financial investments |
| Modern API and cloud architectures | FastAPI service as a container on Cloud Run, BigQuery, Terraform (skills) |
| Git, CI/CD, automated testing | GitHub Actions runs 58 tests on every change; tests offline against saved pages in the MCP server; Git, pytest |
| Work with other developers and spread AI-assisted ways of working | Himode: weekly meetings with the team and the presentation to the founder. **Spreading AI-assisted ways of working in a team not claimed** |
| Build new things and solve problems in existing systems | Himode: added SGLang next to vLLM, fixed out-of-memory runs, rebuilt an existing model in Qlib and LEAN with identical predictions |
| Integrations, APIs, automation | The assistant's API and scheduled data flow; the MCP tool; the live price stream from Yahoo Finance over WebSocket |
| Plus: Docker and Kubernetes | Docker: the assistant runs as a container. Kubernetes on the skills row (two-node home cluster, entry not included) |
| Plus: vård, omsorg, socialt arbete, välfärdsteknik | **Not met.** A municipality's finance office is the nearest |
| NATO rule | NATO in one bullet |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser, as in the Axfood CV.

- Profile: agents, tool calls, RAG and MCP in Python from prototype to a running service with tests and CI/CD; Claude
  Code daily; the four years at a municipality; the move to Malmö.
- Himode in three bullets, chosen for developer craft: the fine-tuning pipeline, SGLang next to vLLM and the
  out-of-memory fixes (problems in an existing system), the rebuilt model with identical predictions and the reporting.
- Partille in two bullets, as in the Axfood CV.
- The assistant in four bullets: design and agents with tool calls; security rules in code; the evaluation; operation,
  logging, CI and the model-agnostic interface.
- MCP server in one bullet (the ad names MCP). Live stock prices in one bullet (integration of an external stream,
  TypeScript next to Python). NATO in one bullet.
- MSc: the thesis taken to a running system, courses. BSc with its thesis.
- Skills: AI-utveckling (Claude Code first), Programmering, Moln och drift, Språk. The ad's terms are used:
  "verktygsanrop", "evals".

Left out: TabPFN, forecasting, pricing case, statistics coursework, password manager, drawing program, home cluster,
tutoring, earlier jobs, the ML skills row. Thesis title and results.

## Notes

- Facts checked 2026-12-07 against `new_repos/Swedish-Disclosure-RAG` (commit f020ebb): README, `ci.yml` (ruff and
  pytest on push and pull request), 58 tests from `pytest --collect-only`, `disclosures/cloud/llm.py`, `config.py`
  (6 questions per minute per address, 50 per day), `infra/` (service accounts and roles).
- Not on the CV on purpose: the deploy workflow runs the retrieval evaluation as a gate and stops on a low hit rate or a
  leak, but the README says deploys through GitHub Actions have not run yet. Good for an interview, not for the CV.
- For an interview: read OWASP LLM Top 10 and map the assistant's rules to it; how AI-generated code is reviewed and
  tested (the ad asks for it); Azure AI Foundry against Vertex AI; C#/.NET.
- My wording, for Douglas to check:
  - Profile: "Bygger AI-lösningar med agenter, verktygsanrop, RAG och MCP i Python och tar dem från prototyp till en
    tjänst i drift med automatiserade tester och CI/CD", "Använder Claude Code dagligen i utvecklingen".
  - Assistant: "Säkerhetsreglerna ligger i koden och inte i promptarna", "så att modell och leverantör byts på ett
    enda ställe i koden".
  - Himode: "Byggde om en befintlig modell i backtestverktygen Qlib och LEAN", "Redovisade arbetet på veckomöten med
    teamet och för grundaren".

## Log

- 2026-12-07: created, CV built (one page)
- 2026-12-07: form answer "Från AI-idé till fungerande lösning" written, then shortened
- 2026-12-07: personligt brev written and built (one page), plain text copy alongside
- 2026-12-07: personligt brev shortened to about 250 words, rebuilt
- 2026-12-07: applied (sent via Teamtailor with CV, personligt brev and the form answer (Från AI-idé till fungerande lösning))
