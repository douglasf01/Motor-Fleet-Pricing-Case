# Stilta: AI Engineer (Stockholm, on-site)

- Link: https://jobs.ashbyhq.com/stilta/886ba376-3299-4113-971b-982350014a4e (Ashby)
- Apply: "Apply for this Job" on the Ashby page (Application tab)
- Deadline: not stated in the saved print
- Contact: none named
- Form: full time, on-site in Stockholm, Engineering. Salary and equity
- Place: Stockholm. Douglas lives in Gothenburg. Header keeps "Gothenburg, Sweden" and the profile ends "Relocating to
  Stockholm"
- Employer: Stilta builds agentic AI for intellectual property (invalidity search, infringement analysis, freedom to
  operate) for IP firms and Fortune 500 IP teams. $10.5M seed led by Andreessen Horowitz, with Y Combinator. Founded by
  four ex-QuantumBlack engineers; this is one of the first hires outside the founding team
- Language: the ad is in English, so the CV is in English
- Ad saved as `pdf_prints/AI Engineer @ Stilta_1.pdf` (print from 2026-12-06, moved from `applications/`)

## Process notes

- First application to Stilta (checked against the tracker and all application folders 2026-12-07). Douglas applied to
  McKinsey QuantumBlack on 2026-11-11, where the founders come from; not mentioned in the letter.
- Started from the Tryg CV (English, agentic AI, made the same day). Every entry was checked again against this ad.
- "Exceptional matters more than experienced": no years are claimed. "Shipped agentic systems to production" is met by
  a deployed public demo, not a customer system, and the letter does not claim more.
- Short cover letter written 2026-12-07 at Douglas's request: `cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf` (one page, about 280 words), plain text in `cover-letter.txt`. "Dear hiring
  team,", no date or subject line. Sketch to production alone; numbered sources and refusals; the date cut-off
  compared with a prior-art search bounded by a priority date; the evaluation with traps and the stemming finding; the
  scale gap (thousands of documents, indexes in memory, no vector database) said plainly; Himode; Claude Code daily;
  the move to Stockholm and a start in February 2027.
- Letter, my wording for Douglas to check: "much like a prior-art search is bounded by a priority date", "Retrieval at
  your scale is where I would have the most to learn", "answers were published too late to use".

- Form question "Why do you want to join Stilta? What makes you great for this role?": `form-answer-why-stilta.txt`
  (2026-12-07, short, about 150 words). Why: trustworthy, source-backed agents and owning the AI core early. Why
  great: the assistant built alone (refusal without a source, date cut-off, labelled questions with traps, 25 against
  18), Claude Code daily, the scale gap said plainly. My wording, for Douglas to check: "what my latest project taught
  me to care about", "the responsibility I want early in my career".

## Ad (summary of the saved PDF)

The AI Engineer owns the AI core of the product: multi-agent reasoning pipelines, retrieval over hundreds of millions of
patents and scientific literature, and the evaluation systems that prove the output holds up for practitioners.
Tasks: build and improve the multi-agent architecture for invalidity search, infringement analysis and freedom to
operate; own features from talking to customers to watching them used in production; push code to production daily;
build retrieval, reasoning and evaluation systems that run autonomously over millions of documents with reliable
source-backed results; set standards for building, evaluating and shipping AI systems.

Looking for: exceptional over experienced; strong engineering fundamentals and opinionated about product; writes
software with and for AI agents and has shipped agentic systems to production (context engineering, retrieval, evals);
can take an AI capability from sketch to production single-handedly (specs, evals, agent pipeline, deploy); Python and
TypeScript; enough infrastructure (vector databases, distributed compute, cloud orchestration) that none of it slows
them down. Plus: enterprise requirements (SOC 2, data residency, access controls). Offer includes unlimited Claude Code.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Multi-agent architecture | The assistant: supervisor, specialist agents calling search and SQL tools in parallel, judge agent |
| Retrieval over large document sets with source-backed results | 3,045 press releases and 682 report PDFs; hybrid retrieval (E5 and BM25), report passages cited by page; numbered sources, refusal without a citation. **Scale: thousands, not hundreds of millions** |
| Evaluation systems | 49 labelled questions with traps; dev split 25 of 25 and 6 of 7 with no leaks against 18 of 25; CI with 58 tests against a scripted fake model |
| Context engineering | Context rules in code: numbered sources, date cut-off inside every search, read-only SQL on one view |
| Software with and for AI agents | Claude Code daily (profile, GenAI row); MCP server with errors written for the model |
| Shipped agentic systems to production | The assistant is deployed on Cloud Run and answering (public demo). **Not a customer system** |
| Sketch to production single-handedly | Profile: "Single-handedly built and deployed ... from the evaluation set to the cloud setup" |
| Python and TypeScript | Python throughout; Live Stock Prices in TypeScript, React and Node.js |
| Vector databases | **Not met.** The indexes are files loaded into memory (said in the letter) |
| Distributed compute, cloud orchestration | Multi-GPU training on cloud H100s at Himode; Slurm GPU clusters; Cloud Run with Terraform; Kubernetes on the skills row |
| Talk to customers, opinionated about product | Partille: found out what colleagues needed and built it. Himode: which ideas held up and which did not |
| Plus: access controls | A service account per component; the answering service only reads the data. **SOC 2 and data residency not claimed** (model calls use the Vertex AI "global" location) |
| NATO rule | NATO in one bullet |

## How the CV was tailored

One page in English, ordered Profile, Experience, Projects, Education, Skills.

- Profile: the assistant built single-handedly from evaluation set to cloud setup, source for every claim; software
  with and for AI agents; Partille; relocating to Stockholm.
- Himode in three bullets: fine-tuning on cloud H100s; serving with vLLM and SGLang and the out-of-memory fixes; every
  experiment documented and which ideas held up.
- Partille in one bullet.
- The assistant in five bullets: architecture and corpus; context rules in code; retrieval; the evaluation set with
  traps; operation, access and CI.
- MCP server, Live Stock Prices and NATO in one bullet each. MSc thesis in one bullet, BSc without bullets.
- Skills: GenAI (Claude Code daily), Programming, Infrastructure, LLMs, Languages.

Left out: TabPFN, forecasting, pricing case, statistics coursework, password manager, drawing program, home cluster,
tutoring, earlier jobs, MSc courses.

## Notes

- Facts checked 2026-12-07 against `new_repos/Swedish-Disclosure-RAG` (commit f020ebb): README, `disclosures/agents/base.py`,
  `infra/` (four service accounts, region europe-north1 but Vertex AI location "global"), 58 tests.
- For an interview: retrieval at the scale of hundreds of millions of documents (vector databases, sharding,
  rerankers); patent concepts (priority date, prior art, claims); SOC 2.

## Log

- 2026-12-07: created, CV built (one page)
- 2026-12-07: short cover letter written and built (one page), plain text copy alongside
- 2026-12-07: form answer "Why do you want to join Stilta?" written
- 2026-12-07: applied (sent via Ashby with CV, cover letter and the form answer (why Stilta))
