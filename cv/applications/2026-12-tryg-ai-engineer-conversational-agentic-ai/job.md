# Tryg (Trygg-Hansa): AI Engineer - Conversational & Agentic AI (Nordic Chatbot CoE, Malmö)

- Link: https://careers.tryg.com/Trygg-Hansa/job/AI-Engineer-Conversational-&-Agentic-AI/28865-en_US/ (job 28865,
  posted 2026-11-19)
- Apply: "Apply now" on the careers site. "Send us your application and CV". No applications by e-mail. No photo
  in the CV, as they ask
- Deadline: **2026-12-08**. Applications are reviewed continuously and the process closes once they find the right
  person
- Contact: Bjartmar Strøm Jensen, bjartmar.jensen@tryg.dk (questions about the role)
- Place: Skrivaregatan 21, Malmö, working day to day with the Chatbot CoE in Denmark. Douglas lives in Gothenburg.
  Header keeps "Gothenburg, Sweden" and the profile ends "Relocating to Malmö"
- Process: background check for final candidates
- Language: the ad is in English, so the CV is in English
- Ad saved as `pdf_prints/AI Engineer - Conversational & Agentic AI Job Details _ Tryg Forsikring A_S_1.pdf` (print
  from 2026-12-06, moved from `applications/`)

## Process notes

- First application to Tryg or Trygg-Hansa (checked against the tracker and all application folders 2026-12-07).
- Started from the Redeploy GenAI Developer CV (English, production RAG, sent 2026-11-30). Every entry was checked again
  against this ad.
- **Deadline is the day after the CV was made.** "Application and CV" suggests a cover letter or a text field.
- Short cover letter written 2026-12-07 at Douglas's request: `cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf` (one page, about 250 words), plain text in `cover-letter.txt`. "Dear hiring
  team,", no date or subject line. The assistant (designed, built and still run; guardrails in code; adapters; the
  evaluation; logs and the warm instance), Himode serving and out-of-memory fixes, Partille as starting from what
  colleagues need, Boost.ai and multi-turn conversations said plainly as new, the move to Malmö and a start in
  February 2027.
- Letter, my wording for Douglas to check: "still run on Google Cloud Run", "accepted the higher cost", "which is how I
  would approach your advisors and customers", "I would start by learning how your twelve solutions in production are
  built".
- The assistant answers single questions: there is no conversation history, so "conversational AI" (multi-turn chat)
  is not claimed. Boost.ai (their platform) is not claimed either.

## Ad (summary of the saved PDF)

Tryg's Nordic Chatbot Centre of Excellence (part of the Nordic AI Hub, 40+ people) builds the technical foundation for
conversational and agentic AI across Denmark, Norway and Sweden: secure, scalable, reusable components, integrations
and AI services. 12 chatbot solutions are in production, and the next phase is scaling and reuse across solutions,
markets and customer journeys, potentially for more than 5 million customers.

Responsibilities: backend services, APIs and reusable components in Python; integrate Boost.ai with business systems,
data sources and channels; AI and agent workflows (retrieval, tool use, context management, orchestration); shared
services; security, privacy, robustness and observability from the start; ownership from design to production ("you
build it, you run it"); explore MCP, agent architectures, LLM gateways and evaluation frameworks; turn customer and
advisor needs into solutions; shared engineering standards.

About you: strong in Python and modern software engineering; DevOps, CI/CD, Git; APIs, integrations, distributed
systems; GenAI, LLMs and conversational AI (prompting, retrieval, context management); observability, security,
robustness, maintainability; ownership from idea to production; collaboration across technical and business roles;
English, preferably also a Scandinavian language. Strong fundamentals valued over a specific stack.

Advantage: JavaScript, Python, retrieval architectures, MCP and agent architectures, LLM evaluation and observability,
Azure, Databricks, Docker, Kubernetes, embedding and reranker models, enterprise conversational AI platforms.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Strong Python and modern software engineering | The assistant (FastAPI, Pydantic, pytest, ruff, 58 tests); Programming row |
| DevOps, CI/CD, Git | CI runs lint and 58 tests; Docker, Terraform, GitHub Actions; DevOps row |
| APIs, integrations, distributed systems | HTTP API and web client; the MCP tool driving a headless browser; the live price stream over WebSocket. **Distributed systems weak:** Kubernetes on the skills row (two-node home cluster, entry not included) |
| GenAI, LLMs, conversational AI: prompting, retrieval, context management | Supervisor and specialist agents, each within five rounds of tool calls; hybrid retrieval; judge merging findings with sources; fine-tuned Gemma and Qwen at Himode. **Multi-turn conversation not claimed** |
| Agent workflows: retrieval, tool use, context management, orchestration | The assistant's first two bullets; GenAI row |
| Security, privacy, robustness, observability from the start | Guardrails in code (source or refusal, no data after the question's date, one read-only SELECT on one view); rate limit; structured logs to a dashboard of latency, tokens and cost |
| "You build it, you run it" | Designed, built and deployed alone; kept one instance warm after cold starts slowed first answers (commit f020ebb); out-of-memory failures traced and fixed at Himode |
| Reusable components, LLM gateways | Model and cloud access behind adapters in one module, agents unchanged if the provider changes. **"LLM gateway" not claimed** |
| MCP, agent architectures, evaluation frameworks | MCP server; multi-agent assistant; labelled evaluation (25 of 25 against 18 of 25, 6 of 7 refused, no leaks) |
| Turn customer and advisor needs into solutions; work with business | Partille: found out what colleagues needed and built Power BI reports and an OCR test |
| Explain complex topics pragmatically | Himode: weekly progress to the team, findings to the founder |
| Highly regulated enterprise | Partille: daily payments of up to SEK 100 million in a municipality. Not an insurer. (The motor fleet pricing case is insurance, but actuarial, so left out) |
| English and a Scandinavian language | Languages row: Swedish native, English fluent |
| Advantage: JavaScript | Live Stock Prices (TypeScript, React, Node.js) |
| Advantage: embedding models | E5 embeddings in hybrid retrieval. **No reranker** |
| Advantage: Docker, Kubernetes | Docker on Cloud Run; Kubernetes on the skills row |
| Advantage: Azure, Databricks, Boost.ai or other enterprise conversational platforms | **Not met** |
| NATO rule | NATO in one bullet |

## How the CV was tailored

One page in English, ordered Profile, Experience, Projects, Education, Skills (as the Redeploy CV).

- Profile: building and running GenAI services in Python, the assistant's tool calling, guardrails, evaluation, CI and
  cost logs; Partille; relocating to Malmö.
- Himode in three bullets: fine-tuning, serving with vLLM and SGLang plus the out-of-memory fixes, presenting.
- Partille in one bullet (as Redeploy).
- The assistant in six bullets: agents and orchestration; retrieval; guardrails; evaluation; operation and
  observability with the warm instance; adapters.
- MCP server, Live Stock Prices and NATO in one bullet each. MSc thesis in one bullet, BSc without bullets.

Left out: TabPFN, forecasting, pricing case, statistics coursework, password manager, drawing program, home cluster,
tutoring, earlier jobs, MSc courses.

## Notes

- Facts checked 2026-12-07 against `new_repos/Swedish-Disclosure-RAG` (commit f020ebb): `disclosures/agents/base.py`
  (`MAX_STEPS = 5`), `disclosures/cloud/llm.py`, `infra/run.tf` (one instance kept warm, the commit message on cold
  starts), 58 tests from `pytest --collect-only`. The rest as in the Redeploy CV.
- My wording, for Douglas to check: "Kept one instance warm after cold starts slowed first answers", "so the agents
  stay unchanged if the provider changes", "Presented progress weekly to the team and the findings to the founder".
- For an interview: Boost.ai and how an LLM layer sits next to a conversational platform; multi-turn context
  management; LLM gateways (routing, quotas, logging across teams); rerankers; Azure.

## Log

- 2026-12-07: created, CV built (one page)
- 2026-12-07: short cover letter written and built (one page), plain text copy alongside
- 2026-12-07: applied (sent via Tryg careers site with CV and cover letter)
