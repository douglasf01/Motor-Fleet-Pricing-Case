# Ericsson: AI/ML/Gen AI Developer, Ericsson Wallet Platform (Karlskrona)

- Link: Ericsson's careers site (SuccessFactors), **Requisition ID 793734**, posted 2026-11-20
- Location: Karlskrona, Sweden. At least 60 % work from the office
- Deadline: not stated
- Contact: not stated. No applications by e-mail
- Team: the BFIN AI core team of the Ericsson Wallet Platform (fintech, mobile financial services). Two positions
- Language: the ad asks for a CV in English
- Ad saved as `pdf_prints/Career Opportunities_ AI ML Gen AI Developer (793734)_1.pdf` (print from 2026-12-05, moved
  from `applications/`)

## Process notes

- Tenth Ericsson application. Checked 2026-12-05 against the tracker and all job.md files: requisition 793734 and the
  Wallet Platform appear nowhere, so this is not a repeat.
- Started from the AI Lead Engineer CV (Linköping, sent 2026-12-03). Every entry was checked again against this ad.
- **The Lead Engineer letter says Douglas will move to Linköping; this CV says "Relocating to Karlskrona".** Both are
  Ericsson. If the same recruiters see both, be ready to say that the move depends on which offer comes.
- No cover letter asked for ("your application with CV in English"), but one was written at Douglas's request
  (2026-12-05): `cover-letter.tex`, built to `Cover_Letter_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt`.
  "Dear hiring team,", no date, subject or requisition line. The assistant (deployment, safety rules, the measured
  comparison, logging), the finance side (Partille payments, Himode), the move to Karlskrona, the 60 % office rule and a
  start in February 2027. My wording, for Douglas to check: "The safety rules are enforced in code", "Before calling the
  design a success I measured it" (as in the Lead Engineer letter), "a slightly higher cost" (USD 0.064 against 0.058),
  "so the trade-off between quality, speed and cost can be followed after release as well", "I also know the finance
  side", "working from the office most of the week suits me".

## Ad (summary of the saved PDF)

The Ericsson Wallet Platform delivers fintech for financial inclusion. The BFIN AI core team brings AI to the platform
and helps the organisation build the next fintech products faster.

What you will do: develop, integrate and evaluate AI/ML solutions with generative AI, LLMs, RAG and agents; take use
cases from experiment to proof of concept and production readiness; build reusable components and patterns that make
AI safer and easier for MFS teams to adopt; define measurable outcomes and assess quality and risks; contribute to
responsible AI, security, governance and knowledge sharing; work with developers, architects and managers to connect
AI with business needs.

What you will bring: a bachelor's or master's in AI/ML, software engineering or similar; solid software development
and hands-on AI/ML experience (Python, APIs, cloud-native a plus); a good grasp of LLMs, RAG and agents; an engineering
mindset (structure uncertain problems, test assumptions, build maintainable solutions); curious, proactive,
ownership-driven, shares knowledge; explains technical risks and value in business terms; strong collaboration in
international, cross-functional teams.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in AI/ML or similar | MSc mathematical statistics, specialisation in statistical learning and AI (January 2027) |
| Develop, integrate and evaluate gen AI, LLMs, RAG, agents | The multi-agent RAG assistant (first project, four bullets). LLM fine-tuning at Himode. MCP server |
| Experiment to proof of concept to production readiness | The assistant: deployed with a live demo on Cloud Run, logging, CI with 58 tests. Thesis: from research question to weekly paper trading |
| Reusable components and patterns that make AI safer and easier to adopt | Safety rules in code (source or refusal, bounded read-only SQL, service accounts, daily cap). MCP server: a tool any MCP client can use. SGLang engine for the Himode team |
| Define measurable outcomes, assess quality and risks | 32 labelled questions: answered and refused, quality against latency and cost, team against one agent |
| Responsible AI, security, governance | Safety-rules bullet. No formal governance framework claimed |
| Knowledge sharing | Himode: every experiment documented, including negative results |
| Connect AI with business needs; explain risks and value in business terms | Himode: presented to the founder which ideas held up and which did not. Partille: needs in the finance office turned into Power BI reports and an OCR evaluation |
| Fintech domain (the team's product) | Partille: payment files of up to SEK 100 million per day, accounting for about SEK 1 billion in funds. Himode: investment startup. In the profile too |
| Python, APIs, cloud-native | Python throughout; FastAPI; Cloud Run, BigQuery, Terraform, Docker, GitHub Actions |
| Engineering mindset, test assumptions, maintainable solutions | The measured comparison; negative results at Himode; 58 tests against a scripted model |
| International, cross-functional teams | **Weak.** Himode team, Partille departments. Nothing international claimed |
| NATO rule | NATO in one bullet |

## How the CV was tailored

One page in English, ordered Profile, Projects, Experience, Education, Skills (the assistant is the closest match to the
role, so projects come first):

- Profile: gen AI from prototype to a deployed service, safety rules in code, measured on quality, latency and cost;
  the finance background (the team builds fintech); "Relocating to Karlskrona".
- The assistant in four bullets that follow the ad: deployed with a live demo; safety rules; measured outcomes;
  logging and tests.
- MCP server in one line (a reusable tool for LLM assistants). NATO in one bullet.
- Himode in three bullets: data and models, evaluation and the presentation, the SGLang engine for the team.
- Partille in two bullets: payments and fund accounting first (fintech), then the tools.
- MSc and BSc as in the Lead Engineer CV.
- Skills: generative AI first, with guardrails and evaluation sets; Claude Code in the engineering row.

Left out: TabPFN, forecasting, pricing case, statistics coursework, live stock prices, password manager, drawing
program, tutoring, earlier jobs. Hybrid search losing to embeddings (in the Lead Engineer CV) was cut for space.

## Notes

- Facts checked 2026-12-05 in `new_repos/Swedish-Disclosure-RAG` (commit f020ebb): the live demo limited to 50
  questions per day, read-only SQL on one view with at most 50 rows, the service accounts in `infra/*.tf`, the answers
  table (25 of 25, 6 of 7, 18 of 25, 3.4 s against 2.7 s, USD 0.064 against 0.058 for 32 questions).
- The README calls the 32 questions a smoke test. In an interview, say so: the set is small, and the numbers show the
  direction, not a benchmark.
- My wording, for Douglas to check:
  - Profile: "Experience taking generative AI from prototype to a deployed service", "Background in finance from four
    years in a municipal finance office".
  - Assistant: "Safety rules enforced in code", "a daily cap limits use".
  - Himode: "so the team could swap LoRA adapters per request".

## Log

- 2026-12-05: created, CV built (one page)
- 2026-12-05: cover letter written and built (one page), plain text copy alongside
- 2026-12-05: applied (sent via Ericsson's careers site (Requisition ID 793734) with CV and cover letter)
