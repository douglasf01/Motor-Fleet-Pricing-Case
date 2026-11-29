# FMV: AI-utvecklare

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31749720 (Platsbanken, ad id 31749720)
- Apply through: https://web103.reachmee.com/ext/I009/632/main?site=5&validator=c6f61e06140a11dea49f645bd32cc38d&lang=SE&rmpage=job&rmjob=7535
  (FMV only takes applications through its own site or registry)
- Location: Stockholm (115 53), full time, infrastrukturstaben. Hybrid.
- Reference: 26FMV
- Deadline: 2026-12-09
- Contact: Lena Lundevall (the role) via FMV's switchboard 08-782 40 00. Carina Eyoma (the process) 073-086 22 75.
- Language: the ad is in Swedish, so the CV is in Swedish

## Process notes

- **No cover letter and no photo.** The ad asks for neither, "för att skapa en mer inkluderande
  rekryteringsprocess". No `cover-letter.tex` in this folder for that reason.
- The CV must itself "tydligt" describe how each qualification and merit is met. That is why the skills
  section sits right after the profile with the ad's own headings. The first version was two pages for
  the same reason. It was cut to one page on 2026-11-24 (all CVs are one page), and the two-page version is
  kept in `two-page-version/`.
- Attach **betyg och intyg på svenska** together with the CV. The transcripts in `res/` are the English
  prints, so Swedish ones from Ladok are needed (registreringsintyg/resultatintyg and the examensbevis).
- Requires Swedish citizenship and security vetting (säkerhetsprövning). The employee is krigsplacerad.
  Probationary employment.
- Published 2026-11-18. Checked against the tracker 2026-11-19: no earlier FMV application.

## Ad

The full ad is in `pdf_prints/`: the Platsbanken print (2026-11-19) and a print from FMV's own site
(2026-11-24, same text plus the reference number). Summary:

- Build AI services from generative AI and language models for FMV's IT environment: document
  processing, information retrieval, RAG. Also the groundwork for AI development (platform, tools, methods).
- System development in Python, integrations and data handling. Test and evaluate solutions with
  colleagues from the business side, then implement, deploy and maintain them with secure information handling.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Post-secondary education in computer science or similar, or equivalent competence | MSc in mathematical statistics (statistical learning and AI), January 2027. BSc in mathematics |
| Several years of system development in Python | **Partly.** "Python sedan 2023" in the skills row, top grade in Programming with Python, every project. Not several years as an employed developer |
| Practical experience of generative AI and language models, incl. RAG, document processing, information retrieval | The RAG assistant (bullets 1 and 2), Himode |
| Tools and frameworks for AI development and model serving | LangGraph, Hugging Face, vLLM and SGLang (Himode), the local E5 embedding model, Whisper |
| System and application integration, API, data handling, databases | The assistant's REST API and scheduled data flow to BigQuery, MCP server, PostgreSQL at Himode, the course Databases |
| Integrating AI functionality in applications | The assistant as a deployed service with a web client, the MCP server |
| Testing and evaluating AI solutions | The assistant's evaluation bullet, 53 unit tests |
| Implementation and deployment, cloud or on-premise | Cloud Run, Terraform. Himode on H100 (cloud) and AMD machines. Thesis system in operation |
| Version control, Git | Skills row "Drift" |
| Information security, access control, secure information handling | **Partly.** The assistant's "Säker informationshantering" bullet: rules in code, read-only SQL on one table, a service account with least privilege for each part. Keyless deploys. The skills row "Informationssäkerhet". No work under formal security requirements |
| Merit: AI-assisted development, agent-based coding tools | Claude Code daily, own skills row. The MCP server |
| Merit: full stack, TypeScript, prototyping | Live stock prices, "Fullstack i TypeScript" in the skills. "från prototyp till driftsatt tjänst" in the profile |
| Merit: documented test cases for search relevance, source fidelity and answer quality | The assistant's evaluation bullet: 21 of 21 retrieval questions, 25 of 25 answered, 21 of 21 cite the right source, 6 of 7 refused |
| Merit: larger AI platforms, tools for RAG, document processing, model management | Partly. Hugging Face Hub and MLflow at Himode. No enterprise AI platform |
| Merit: containers, CI/CD, DevOps/MLOps | Docker, GitHub Actions (CI/CD, keyless deploys), Terraform, MLflow, Kubernetes in the skills row |
| Merit: private or hybrid AI environments, large organisations with high security demands, air-gapped | **Weak.** Open models on own GPUs (Himode AMD machines), E5 embeddings. Never air-gapped. Whisper was cut for space |
| Merit: defence sector or other security-sensitive activity | **Weak.** The NATO counter-drone data challenge only |
| Personal: curious, takes initiative, structured, explains technical matters clearly, sees the business need | Himode (debugging, experiments in MLflow, weekly meetings), Partille Power BI reports for the administrations |

## How the CV was tailored

One page in Swedish (cut from two on 2026-11-24). Started from the Saab AI developer version (closest ad:
RAG, API, integrations):

- Order is profile, skills, experience, projects, education. Skills come second and use the ad's
  headings, since there is no letter to make the match explicit. New row "Informationssäkerhet".
- The RAG assistant is the main entry with five bullets: agents, document processing and search, secure
  information handling (rules in code and least-privilege service accounts), evaluation, deployment.
- Himode has three bullets: fine-tuning, running open models on GPU with vLLM and SGLang, datasets and MLflow.
- One bullet each for the MCP server (integration, agent tools), live stock prices (TypeScript, full
  stack) and NATO (defence domain).
- Cut for one page (all in `two-page-version/`): tutoring, Whisper, the password manager and the home
  Kubernetes cluster as entries (AES-256-GCM and Kubernetes stay in the skills rows), the second Partille bullet.
- Left out from the start: TabPFN, image classification, time series, statistics coursework, the thesis
  results, the Qlib and LEAN bullet, CatBoost. None answers a row above.

## Notes

- Figures for the assistant were checked 2026-11-19 against the repository README and `results/`
  (commit f020ebb): 53 tests, 3,045 press releases, 682 report PDFs, retrieval hit@8 with embeddings 1.00
  on 17 + 4 questions, answers 25 of 25, cited 21 of 21, refused 6 of 7.
- Access control checked 2026-11-24 in the repository's `infra/*.tf`: separate service accounts for the
  service (BigQuery dataViewer), the ingestion job (dataEditor) and the deployer. GitHub Actions deploys
  through workload identity federation, limited to the main branch, with no stored keys.
- My wording, for Douglas to check:
  - Assistant: "Tjänsten, dataflödet och driftsättningen har var sitt tjänstekonto med minsta behörighet"
    and "GitHub Actions kör 53 enhetstester och driftsätter utan lagrade nycklar".
  - Skills: "Tjänstekonton med bara nödvändiga rättigheter, driftsättning utan lagrade nycklar".
  - Skills: "Systemutveckling i Python sedan 2023 (studier, anställning och egna system)". The year is
    from the transcript (Programming with Python passed 2023-03-22). Change it if Python started earlier.
  - (The Himode memory-share sentence, "Tre regler ligger i koden" and the E5-on-CPU sentence were cut
    on 2026-11-24.)
  - Assistant: "Med embeddings fanns rätt passage bland de åtta första träffarna för alla 21 sökfrågor".
    The README shows hybrid search scoring lower on press releases (0.82), so the sentence names embeddings.
  - Bachelor: "Högsta betyg även i kursen Programming with Python" (VG on the transcript).
- The AMD ROCm machines at Himode are not called "lokala" or "on-premise" on the CV, since the sources
  here do not say where they stood. If they were Himode's own machines on site, saying so would
  strengthen the on-premise row.

## Log

- 2026-11-19: created, CV built (two pages). No cover letter, the ad asks for none.
- 2026-11-24: cut to one page, access control added, second ad print added to pdf_prints/
- 2026-11-24: Informationssäkerhet row reworded (no repeated "behörighet", no jargon)
- 2026-11-24: AI-assisterad utveckling row shortened, TypeScript written as experience
- 2026-11-24: "passage/passager" replaced by "textavsnitt"
- 2026-11-24: evaluation sentence rewritten ("21 av 21" explained: the 21 questions whose answer key names a press release)
- 2026-11-24: form answer "Beskriv vad du kan bidra med i tjänsten" written (form-answer-bidra.txt)
- 2026-11-24: form answers "Beskriv vad du kan bidra med" (shortened) and "Berätta varför du är intresserad" (form-answer-intresse.txt) written
- 2026-11-24: form answer on education (form-answer-utbildning.txt)
- 2026-11-24: form answer on Python experience (form-answer-python.txt)
- 2026-11-24: form answer on generative AI and RAG (form-answer-genai-rag.txt). Repo has one contributor (douglasf01)
- 2026-11-24: Python and GenAI/RAG answers rewritten to overlap less (Python: system development, GenAI: RAG)
- 2026-11-24: form answer on implementation and deployment (form-answer-drift.txt). Deploy gate and monitoring checked in the repo (.github/workflows/deploy.yml, infra/monitoring.tf)
- 2026-11-24: applied (sent via FMV's site (reachmee) with the one-page CV and the form answers in the folder (bidra, intresse, utbildning, python, genai-rag, drift))
