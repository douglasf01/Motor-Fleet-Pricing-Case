# CGI: AI Engineer

- Link: not saved. The print is from CGI's careers site (cgi.com), position J1026-0203
- Location: Stockholm, full time
- Category: Software Development/Engineering
- Deadline: none given
- Contact: none given
- Language: the ad is in Swedish and requires fluent Swedish in speech and writing, so the CV is in Swedish

## Process notes

- CGI is a consulting firm, so the work is at customers in the private and public sector.
- All recruitment includes a mandatory background check and credit evaluation.

## Ad

The full ad is in `pdf_prints/Careers _ CGI.com_1.pdf` (added 2026-11-15). Summary:

- An engineering role across the whole technical life cycle of AI solutions for customers: prototype,
  integration, production, evaluation and further development.
- Tasks: solutions on generative AI and LLMs, AI applications and agents that use data, APIs and tools, RAG,
  integration with existing systems, prompt and context engineering, embeddings and vector search, evaluation
  (quality, precision, performance, cost, security), logging, monitoring and tracing, APIs and backend
  components, automated deployment with CI/CD and MLOps/LLMOps.
- The ad's own questions: how does the model get the right data, how is quality evaluated, how is the solution
  integrated, how are latency and cost handled, how is it monitored in production.

## What they ask for

They expect experience in several of these, not all:

| Requirement | Where the CV answers it |
| --- | --- |
| Python and modern software engineering | Throughout. The assistant with unit tests, REST API and infrastructure as code |
| Generative AI and LLMs | The assistant, Himode |
| Azure OpenAI, Azure AI Foundry or equivalent | Equivalent only: Gemini on Google Vertex AI. No Azure |
| RAG, embeddings and vector databases | RAG and hybrid search with embeddings. No vector database (the indexes are files in memory) |
| Prompt and context engineering | Skills row. The date limit and the cited sources are context control |
| AI agents and agentic workflows | The assistant's coordinating agent and specialist agents |
| Semantic Kernel, LangChain/LangGraph | LangGraph |
| REST API and integrations | The assistant's REST API. The MCP server |
| Git, CI/CD and containers | Docker, GitHub Actions, Git in Skills |
| Cloud, preferably Azure | Google Cloud |
| Databases and data processing | SQL (PostgreSQL, BigQuery), the datasets at Himode |
| Evaluation, monitoring, observability | The 32 test questions, latency and cost per answer, the dashboard |
| Docker, Kubernetes, MLflow, PyTorch, Hugging Face, Databricks (plus) | All but Databricks |
| Fluent Swedish | Native. The CV is in Swedish |

## How the CV was tailored

One page in Swedish, started from the Accenture via Academic Work version:

- Order is Erfarenhet, Projekt, Utbildning.
- Profile follows the ad's own point that AI engineering is the whole solution around the model: search in own
  data, API, evaluation of quality and cost, logging.
- The assistant has five bullets that each answer one of the ad's questions: agents and tools, retrieval, the
  rules in code, evaluation with latency and cost, and operation with REST API, logging and Terraform.
- Figures updated from the Swedish pool: all 25 answerable questions and 6 of 7 refusals (README, measured
  2026-11-12), where the pool text still says 24 of 25.
- Himode: the fine-tuning pipeline, SGLang as inference engine, then the datasets and the weekly reporting.
- Partille is one line without the Power BI reports.
- Skills start with "Generativ AI" and "Utvärdering och drift".
- Left out: the home server on Kubernetes (file kept, commented out for space), NATO, the thesis figures.
- Swedish rules applied: no ", och", no semicolons, "fine-tuning med LoRA", decimal comma.

## Cover letter

Written 2026-11-15 at Douglas's request (`cover-letter.tex`, built to `Personligt_brev_Douglas_Fernstedt.pdf`,
plain-text copy in `cover-letter.txt`). The ad does not ask for one, and the form was not seen. It opens with the
ad's own line that a working demo is only the start, tells the assistant through the ad's questions, then Himode
and the MCP server, then the gaps (no Azure, no customer IT environment), then why CGI and the practical details.
"Modellen var den minsta delen av arbetet" is my framing.

## Open points

- No Azure. An interviewer will ask. The honest answer is the same building blocks on Google Cloud.
- "Flyttar till Stockholm" in the profile is my wording.
- New Swedish wording that Douglas has not reviewed: the whole profile, the retrieval and evaluation bullets,
  "avstod från 6 av de 7 som saknar svar", "0,2 amerikanska cent", and the Skills rows.
- The shared file `sv/entries/projects/disclosure-rag.tex` still says 24 of 25.

## Log

- 2026-11-15: created
- 2026-11-15: one-page Swedish CV tailored, not yet sent
- 2026-11-15: personligt brev drafted, not yet sent
- 2026-11-15: applied (sent via CGI careers site with CV and personligt brev)
