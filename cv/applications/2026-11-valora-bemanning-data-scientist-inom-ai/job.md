# Valora Bemanning: Data Scientist inom AI (client unnamed, Stockholm)

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31795338 (Platsbanken, Annons-Id 31795338)
- Apply: email the CV to maroa@valorabemanning.se, or through valorabemanning.se. Selection is ongoing
- Deadline: **2026-12-03**
- Contact: maroa@valorabemanning.se (no name given)
- Employer: Valora Bemanning AB, a staffing agency. Assignment at a client in Stockholm, on-site
- Form: temporary employment, 3 to 6 months, full time. Period "omgående–mars 2027"
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/Data Scientist inom AI - Valora bemanning AB - Platsbanken_1.pdf` (print from 2026-11-30,
  moved from `applications/`)

## Process notes

- **Timing.** The assignment runs from now to March 2027, full time and on-site in Stockholm. The MSc ends in
  January 2027. Douglas needs to decide whether he can start in December or only after graduation, and say so in
  the email. Nothing on the CV promises a start date.
- The application is an email with the CV attached, so the email text works as the cover note. Not written yet.
- `cover-letter.tex` from the Swedish template was removed.
- Header keeps "Göteborg". The profile ends "Flyttar till Stockholm" (Douglas's wording, 2026-11-30).

## Ad (summary of the saved PDF)

A Data Scientist who takes AI and machine learning solutions from idea to production. Tasks: develop and evaluate
prototypes and put the best ones into production; contribute to the target architecture of a scalable AI platform
in Azure; build cloud infrastructure, data pipelines and CI/CD; find new use cases and help the business put its
needs into words.

Requirements: a degree in computer science, engineering, mathematics or similar; experience with Python, machine
learning, a cloud platform and databases or a data warehouse; understands how language models are used; fluent
Swedish and English. Merits: Azure AI Search, Databricks, Docker, SQL, CI/CD, Streamlit or React.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in computer science, engineering, mathematics or similar | Kandidatexamen i matematik (completed 2025), named in the profile. Masterexamen i matematisk statistik, January 2027 |
| Python | Every project and Himode. Programmering row |
| Machine learning | Himode CatBoost classifiers and fine-tuned language models; NATO transformer models and per-radar correction models; thesis. Maskininlärning row |
| A cloud platform | Google Cloud: the assistant on Cloud Run with BigQuery and Terraform; Himode training on cloud GPUs (Lightning AI). **Not Azure** |
| Databases or a data warehouse | Himode datasets in SQL from PostgreSQL; BigQuery in the assistant; SQLite in Live Stock Prices; the Databases course |
| Understands how language models are used | The multi-agent assistant; fine-tuning Gemma and Qwen at Himode. Språkmodeller row |
| Fluent Swedish and English | Språk row |
| Develop and evaluate prototypes, put the best into production | Himode: CatBoost and language models on the same events, tested in a backtest. The assistant: search methods compared, 32 test questions, deployed. Thesis: 40 seeds, walk-forward, sealed test period, then weekly runs |
| Cloud infrastructure, data pipelines, CI/CD | The assistant: scheduled job into BigQuery, Docker on Cloud Run, Terraform, 58 tests on every change. Thesis data pipeline |
| Help the business put its needs into words | Partille: "Tog reda på vad kollegorna behövde", Power BI reports used in budget planning |
| Merit: Azure AI Search | **Not covered.** Hybrid search (BM25 and embeddings) built by hand is the nearest |
| Merit: Databricks | **Not covered** |
| Merit: Docker, SQL, CI/CD | All three, in the assistant and the skills rows |
| Merit: Streamlit or React | Live Stock Prices (React dashboard) |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser:

- Profile: both degrees (the ad asks for a degree, and the BSc is completed), prototype and evaluation to production
  in the cloud with pipelines, CI and infrastructure as code, the agents and the fine-tuning, "Flyttar till
  Stockholm".
- Himode as data science: the question, SQL datasets, two kinds of model on the same events, the backtest and the
  presentation to the founder, then the cloud GPU training with vLLM and MLflow.
- Partille in one bullet for the business needs.
- The assistant in four bullets: agents, the search comparison with its finding, the evaluation, the pipeline and
  deployment (Docker, Cloud Run, tests on every change).
- NATO in the technical Swedish version (two bullets, the declutter sentence cut): ML on real sensor data with
  held-out validation. Live Stock Prices in one bullet for React.
- MSc: the thesis system, its validation and result, pace and courses. BSc with the thesis grade.
- Skills: machine learning, language models, programming, cloud and CI/CD, languages. No Azure or Databricks.

Left out: MCP server (language models are covered by the assistant and Himode), TabPFN, forecasting, pricing case,
statistics coursework, password manager, drawing program, home cluster, tutoring, earlier jobs.

## Notes

- Facts checked 2026-11-30 in `new_repos/Swedish-Disclosure-RAG` (commit f020ebb): a Dockerfile for Cloud Run,
  58 collected tests, BM25 and E5 fused by reciprocal rank fusion, 25 of 25 answerable answered, 6 of 7 refused,
  hybrid search worse than embeddings alone on press releases for lack of Swedish stemming.
- My wording, for Douglas to check:
  - Profile: "Tar AI- och maskininlärningslösningar från prototyp och utvärdering till drift i molnet".
  - MSc: "sju walk-forward-fönster" for the seven walk-forward folds.
- An interviewer will ask about Azure and Databricks. The honest answer: the same building blocks on Google Cloud
  (Cloud Run, BigQuery, Vertex AI, Terraform), and in the assistant only one module talks to the cloud.

## Log

- 2026-11-30: created, CV built (one page), no email text yet
- 2026-12-01: Himode described as "en nystartad investeringsfirma" and the NATO standing added (23 of 57, ahead of several defence contractors), both from Douglas, CV rebuilt
- 2026-12-05: NATO standing updated to 15 of 79 (Douglas), CV rebuilt
