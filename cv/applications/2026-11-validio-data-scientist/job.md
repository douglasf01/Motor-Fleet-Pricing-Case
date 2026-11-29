# Validio: Data Scientist (Algorithm team)

- Link: https://jobs.ashbyhq.com/validio/ae35ed21-bcd2-4203-87e3-41d1316e1674
- Location: Stockholm, hybrid. Full time.
- Department: Product & Engineering
- Deadline: none given
- Contact: none given
- Language: the ad is in English, so the CV and the letter are in English.

## Process notes

- Validio is a data quality platform (data quality, lineage, cataloging),
  founded in Sweden in 2019, about 40 people, USD 30 million Series A in
  2026. Customers named: Nordea, Canva, Truecaller, Traveloka, Deutsche
  Glasfaser.
- No years of experience are stated.
- A second Validio ad, Forward Deployed Engineer, was looked at the same day
  and not applied for. It asks for a strong data engineering background,
  fluency with the modern data stack and customer-facing work. Applying to
  both at a company of 40 would weaken this one.
- Their stack: Rust for most of the engine, Python for prototyping in the
  Algorithm team, SQL in every warehouse dialect, Postgres and Redis,
  Kubernetes and Helm. Claude, Gemini and Codex in daily use.

## Ad

Full text in `pdf_prints/` (printed 2026-11-14). Summary:

- The Algorithm team builds the anomaly detection at the centre of the
  product. A model decides for each new value of a metric whether it is
  anomalous. The models run on tens of thousands of time series at once,
  unattended and without labels.
- Tasks: anomaly detection, data profiling, SQL generation, lineage parsing,
  change point detection. Take a method from a research paper to a tested
  prototype and then to a production model running online. Work out why a
  validator over-alerts and reshape how it forms its expected range. Judge
  whether a model change improved detection without a labelled set. Keep
  metrics correct and fast in SQL across warehouses. Join customer calls.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| ML models built and deployed to production, serving real predictions to users | Partly. The deployed LLM service and the thesis in live paper trading are his own systems. The letter says so |
| Statistical modelling: assumptions, uncertainty, how methods fail | MSc Mathematical Statistics. Profile. Forecasting project: interval coverage, the wrong interval method |
| Fluent Python, some Rust or the appetite to learn it | Python throughout. No Rust. C++ project and the letter for the appetite |
| SQL well beyond SELECT: window functions, query plans, dialects | Partly. SQL at Himode (PostgreSQL) and in BigQuery. No window functions or query plans to show, so none are claimed |
| Instinct for performance: CPU, memory, bottlenecks | Weak. The online tracker and the C++ project are the closest |
| From a vague need through prototype to measured impact, and directing AI tools | Thesis path. Claude Code in the Engineering row |
| Time series, signal processing, anomaly detection, unsupervised methods (bonus) | Forecasting project, Kalman filter tracker, the data errors found, the declutter stage, BSc thesis on matrix completion |
| Inference engineering (bonus) | Not covered |

Not covered: Rust, change point detection, lineage parsing, Redis, Helm.

## What the company pages added

Two more pages were printed on 2026-11-14 and are in `pdf_prints/`: the
"About" page and the product page.

- **The founding story:** the founder saw as a consultant that AI rarely
  reached production, and that the reason every time was bad data. The
  letter now opens its data paragraph with that, since both the forecasting
  project and the NATO project needed the data fixed before any model was
  worth building.
- **The product is built around agents:** agentic data profiling, AI-assisted
  setup, agentic root-cause analysis, LLMs for semantic search. Together
  with "SQL generation" in the ad's task list, this makes the SQL-writing
  agent more relevant than first judged. The CV bullet for the deployed
  service is rewritten around it, and the letter has two sentences on it.
- Not used: the regulatory angle (BCBS 239, DORA, EU AI Act), the security
  certifications, the self-hosted option and the four company values. None
  of them is something the CV can show.

## Himode performance work (added 2026-11-14)

Douglas pointed out that the ad's performance and inference points were not
answered, and that the Himode repository documents this work. It does. Source:
the private repository `quantbert/alphamodel-news-rl`, branches `douglasf_rl`
(README and `journals/journal_qwen.md`, `journal_gemma.md`) and
`douglasf_sglang` (README), read with `gh` on 2026-11-14. What the CV now
states, and where it comes from:

- vLLM colocated with training on one GPU, with `vllm_gpu_memory_utilization`
  0.3 and sleep mode that releases the KV cache during the backward pass
  (`douglasf_rl` README, "vLLM on ROCm").
- An out-of-memory failure where Gemma-3's vision encoder tried to allocate
  about 64 GiB at startup on ROCm, fixed by disabling image support (same
  section). Also an evaluation that failed on memory because the default asked
  for 85 GiB with 79.85 GiB free, fixed by pinning 0.7 (`journal_qwen.md`).
- A cost model for run time, samples x generations x prompt tokens x passes,
  measured on 2026-08-13 after a run at about 74 minutes per step. Total work
  was cut about 4x (generations 16 to 8, samples 325 to 160). A later run was
  predicted at 25 minutes per step and took 21.6 (`journal_qwen.md`).
- An SGLang inference backend that loads the base model once and selects a
  LoRA adapter per request, instead of a full reload per checkpoint
  (`douglasf_sglang` README).

Also in the repository and not on the CV: vLLM built from source for ROCm,
flash attention on ROCm, a fix for an over-reported GPU count, and the result
that the same weights score differently on CUDA and ROCm.

This answers "an instinct for performance: CPU, memory, bottlenecks" well.
It answers "inference engineering on general-purpose hardware" only partly,
since the work is on GPUs.

## How the CV was tailored

One page in English. Built for this role, not from an earlier version:

- **Section order:** Education, Experience, Projects. Changed on 2026-11-14
  from Projects before Experience, once the Himode entry carried the
  performance work the ad asks for.
- Profile is about statistical models of time series and signals, in the
  ad's own terms: what a method assumes, how its uncertainty holds up, what
  happens when the data breaks the assumptions.
- The forecasting project comes first and is retitled "Time Series
  Forecasting with Tested Uncertainty", with three bullets: interval
  coverage, the wrong interval method that was found, and the data errors.
- NATO is written around the online tracker that carries state between
  frames, and the declutter stage.
- The BSc thesis is described as an unsupervised method.
- The deployed service and the C++ project are one bullet each.
- Skills: Statistics first, with state-space models and Kalman filtering.

## Cover letter

Drafted 2026-11-14 (`cover-letter.tex`, plain text in `cover-letter.txt`). It
answers three things in the ad with one example each: the expected range
(forecast intervals that covered everything), bad data that looks real (the
false 30 % returns), and online models with state (the Kalman tracker). One
idea in it is Douglas's to stand behind: that an expected range can be
tested without labels by checking its coverage.

## Open points

- The letter says he has not had a model in production serving paying
  customers, and that he would move to Stockholm and can start in February
  2027.
- "Learning Rust is something I look forward to" is in the letter.

## Log

- 2026-11-14: created
- 2026-11-14: one-page English CV and cover letter drafted, not yet sent
- 2026-11-14: CV bullet and letter updated after reading the About and product pages
- 2026-11-14: the form has no cover letter field. It asks "Why is Validio and this role interesting to you?". Answer drafted in `form-answer-why-validio.txt`. The cover letter stays in the folder but is not sent
- 2026-11-14: Himode entry rewritten from the repository's journals (memory, run time, SGLang). C++ project dropped for space, C++ removed from the profile
- 2026-11-14: applied (sent via Validio careers page with CV and the form answer; no cover letter field)
