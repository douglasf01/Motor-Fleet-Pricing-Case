# If: Generative AI Specialist (Copenhagen, Turku or Espoo)

- Link: https://if.wd502.myworkdayjobs.com/en-US/Careers/job/Nordic/Generative-AI-Specialist_JobReqID11595-1
- JobReqID11595. "Posted 30+ days ago" on 2026-11-29
- Location: Denmark (Copenhagen) or Finland (Turku or Espoo). Hybrid with fixed team days on site. Occasional
  travel to the Nordic markets and to Kuala Lumpur
- Deadline: 2026-12-01 ("01.12.2026"). Screening and interviews run continuously
- Start: as soon as possible
- Contact: GenAI Chapter Lead Petr Vanek, +45 31256617, petr.vanek@if.dk
- Language: the ad is in English, so the CV is in English
- Ad saved as `pdf_prints/Generative AI Specialist_1.pdf` (print from 2026-11-29, moved from `applications/`)

## Process notes

- Checked against the tracker on 2026-11-29: no earlier If application.
- **No cover letter.** "You do not need to attach a cover letter, instead answer the questions in the
  recruiting system" (Workday). The questions are not in the print.
- One position, open to junior and senior candidates. Juniors get pairing and code reviews.
- Not in Sweden. The header keeps "Gothenburg, Sweden" (as in the BCG X Denmark and NestAI Finland CVs) and the
  profile says "Open to relocating to Copenhagen" (Copenhagen only, Douglas's choice 2026-11-29).
- References and a criminal record certificate later in the process; possibly a credit check.

## Ad (summary of the saved PDF)

Generators squad in If's Oasis tribe. Their GenAI assistant is live in Denmark, Sweden and Norway on web and
app, and is being expanded across the Nordics into a more personalised, connected and action-oriented product.
Stack: LangGraph, Langfuse, Azure.

Responsibilities: production agentic workflows with tool and API use, orchestration, guardrails and safe
handover; the agent harness (context management, memory, observability); scaling across markets; integration
with internal APIs and data; better retrieval, grounding and response quality through systematic
experimentation; evaluation practice (test sets, regression testing, human and safety evaluation) and
monitoring of quality, latency and cost; improvement loops from evaluations, feedback and production signals;
code reviews and knowledge sharing with the Product Owner and team.

Must have: a technical or quantitative degree (statistics and mathematics named); hands-on Python, ideally
FastAPI, Pydantic and pytest; LLM or agentic applications, ideally LangGraph or LangChain, with tool use,
orchestration, state management, guardrails, human-in-the-loop and safe fallbacks; AI evaluation (test sets,
regression testing, LLM-as-judge) and LLM observability (Langfuse); Git, CI/CD (Azure DevOps), Docker, cloud
(ideally Azure); explaining trade-offs to engineers and business stakeholders.

Senior / nice to have: agentic systems in production (cost, latency, incidents); RAG with embeddings, vector
search (Qdrant), reranking, grounding; an agent harness (context, memory, access control, safe deployment);
Azure OpenAI or AI Foundry, Key Vault, App Configuration, Bicep, secure API design; Redis, MongoDB, Qdrant,
tracing with Langfuse, LangSmith or OpenTelemetry; mentoring.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in a technical or quantitative field (statistics, mathematics named) | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| Python, ideally FastAPI, Pydantic, pytest | RAG project tech stack and bullets (FastAPI app, Pydantic structured output, 53 pytest tests); Programming row |
| LLM or agentic applications, ideally LangGraph | RAG project: LangGraph supervisor, specialists in parallel, judge. MCP server |
| Tool use, orchestration, state management | Search and SQL tools, supervisor routing with structured output, LangGraph graph |
| Guardrails, safe fallbacks | Refusal when no source is cited, point-in-time filter, single read-only SELECT, rate limit and daily cap |
| Human-in-the-loop | **Not met.** Answers are kept for manual review, which is human evaluation, not human-in-the-loop |
| AI evaluation: test sets, regression testing, LLM-as-judge | 32 labelled questions with rule-based measures; one specialist against the full team; tests with a scripted fake model. **No LLM-as-judge** (the "judge" agent is part of the system, not the evaluation) |
| LLM observability (Langfuse) | **Partly.** Structured JSON logs and log-based metrics for volume, latency, tokens and cost. No Langfuse or tracing |
| Git, CI/CD (Azure DevOps), Docker, cloud (Azure) | Git, GitHub Actions CI, Docker on Cloud Run, Terraform. **No Azure** |
| Explaining trade-offs to engineers and business | The latency and coverage comparison in the evaluation bullet; Himode weekly presentations; Partille reports for departments |
| Senior: running agentic systems in production | **Partly.** A deployed demo service with rate limits and cost logging, not a customer product. The deploy workflow has not run yet (README) |
| Senior: RAG, embeddings, vector search, grounding | Hybrid search (BM25, multilingual E5), page citations, grounded-or-refuse. **No vector database** (indexes in memory files), no reranking |
| Senior: access control, safe deployment | Least-privilege service accounts, read-only SQL |
| Senior: Azure, Bicep, Key Vault | **Not met.** Terraform on Google Cloud instead |
| Senior: Redis, MongoDB, Qdrant, OpenTelemetry | **Not met** |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills, started from the Swedbank Data Scientist/AI
Engineer CV (the closest GenAI role, sent 2026-11-24):

- Profile: agentic LLM applications end to end in the ad's terms (guardrails, evaluation set, CI, latency,
  tokens and cost), then fine-tuning and serving. Relocation to Copenhagen.
- RAG project with five bullets: agents, guardrails, retrieval, evaluation, operations. Facts re-checked in
  the repository on 2026-11-29 (same commit f020ebb as for Swedbank). New compared with Swedbank: Pydantic
  structured output, the single-specialist baseline with latency (from the README table), the scripted fake
  model in the tests, the rate limit and daily cap, tokens in the logs.
- MCP server kept for tool use. Himode: fine-tuning, SGLang backend, out-of-memory fixes, weekly reporting.
- Skills: "Agentic AI" and "Evaluation" rows first, FastAPI, Pydantic, pytest and ruff in Programming.
- Left out: NATO, TabPFN, forecasting, live stock prices, password manager, home cluster, tutoring, earlier jobs.

## Notes

- The README says "Deploys through GitHub Actions have not run yet." The CV says "CI runs lint and 53 tests"
  and does not claim the deploy gate has been used. The H&M CV (sent 2026-11-29) says "A deploy only goes out if
  retrieval quality stays above a threshold" and "CI/CD in GitHub Actions", which describes the workflow as
  written. Worth knowing before an interview.
- The README calls the 32-question set "a smoke test" (small, drafted with AI assistance).
- My wording, for Douglas to check:
  - "Guardrails in code, not in prompts".
- Workday questions answered in `form-answer-motivation.txt`, `form-answer-fit.txt`,
  `form-answer-expectations.txt` and `form-answer-languages.txt`. My wording, for Douglas to check: the
  motivation ("that is the part of agentic AI I have spent the most time on") and the expectations answer,
  which are my guesses at what he wants. Fit facts come from the repository check above.

## Log

- 2026-11-29: created, CV built (one page), no cover letter (not asked for)
- 2026-11-29: Himode bullets reworded so vLLM and SGLang read as two inference engines, CV rebuilt
- 2026-11-29: profile changed to "Open to relocating to Copenhagen" (Finland removed), CV rebuilt
- 2026-11-29: answers to the four Workday questions written
- 2026-11-29: applied (sent via If careers site (Workday) with CV and the four form answers in the folder (motivation, fit, expectations, languages))
