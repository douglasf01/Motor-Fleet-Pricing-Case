# Knowit: Junior AI-utvecklare till försvarsindustrin (Linköping)

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31806640 (Platsbanken, Annons-Id 31806640, published
  2026-12-02)
- Apply: https://careersweden.knowit.se/jobs/8825228-junior-ai-utvecklare-till-forsvarsindustrin/applications/new?promotion=2324563-arbetsformedlingen
- **Reference to give in the application: teamtailor-8825228-2324563**
- Deadline: 2027-05-31 (no rolling selection mentioned, but five positions in a new team: apply early)
- Contact: none named
- Employer: Knowit AB (consultancy). Assignment for a defence industry client in Linköping: training and technology
  transfer with the client's team first, then work from Knowit's office (Sankt Larsgatan 16, Linköping)
- Form: full time, tillsvidare- or tidsbegränsad anställning. Five positions. Up to about two years of experience
- **Security clearance RK2 (säkerhetsklass 2) must be approved before the assignment starts. Swedish citizenship
  required**
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/Junior AI-utvecklare till försvarsindustrin - Knowit Aktiebolag (publ) - Platsbanken_1.pdf`
  (print from 2026-12-03, moved from `applications/`)

## Process notes

- First application to Knowit. Earlier defence applications: Saab (three), FOI and FMV (all sent in November). The FMV
  CV (Swedish, open models on GPU, information security) was the starting point; every entry was checked again.
- Header keeps "Göteborg". The profile ends "Svensk medborgare som flyttar till Linköping" (citizenship and on-site in
  Linköping are requirements).
- The ad asks applicants to give the title of their thesis and describe it briefly. The MSc entry gives the full
  title and a one-line description. A short text for the form can be written if there is a field for it.
- No cover letter asked for. `cover-letter.tex` from the Swedish template was removed.
- Short personligt brev as plain text at Douglas's request (2026-12-03): `cover-letter.txt`. It gives the reference,
  the thesis title and a one-sentence description (the ad asks for both), says plainly that the thesis is neither LLMs
  nor computer vision and points to the GRPO fine-tuning at Himode, says there is no .NET yet, and confirms
  citizenship, the security vetting and the move. Start in February 2027 as in the other letters. My wording, for
  Douglas to check: "medan .NET är nytt för mig och något jag gärna lär mig". Shortened on request the same day
  (244 to about 140 words): the paragraph on why the thesis is not LLMs or computer vision was cut down to the
  Himode sentence.

## Ad (summary of the saved PDF)

Backend for applied AI in the defence industry, in a new team of ten consultants (backend, AI, frontend, UX, test):
services, APIs and data flows that let AI models work in a larger system.

Requirements: a strong academic foundation in mathematics and machine learning, able to learn new technical areas and
turn theory into code that works in a system; some professional development experience; a bachelor's or master's
thesis on large language models or computer vision; experience developing in .NET and a basic understanding of system
architecture, API design and databases (SQL or NoSQL); wants to work with Python and ML frameworks such as PyTorch or
TensorFlow in closed networks; Swedish citizen who can work full time on site in Linköping. RK2 clearance required.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Strong academic foundation in mathematics and ML | MSc mathematical statistics (statistical learning and AI) and BSc mathematics, both in the profile; ML courses |
| Turn theory into code that works in a system | Profile. Thesis "nu i drift med automatiserad veckovis körning"; the assistant deployed as a service |
| Some professional development experience | Himode (summer position, Python pipelines, GPU runs). Partille: OCR evaluated in Python |
| Thesis on LLMs or computer vision | **Not met.** The MSc thesis is on reinforcement learning, the BSc thesis on matrix completion. Nearest: the LLM fine-tuning at Himode (SFT, then GRPO, which is reinforcement learning applied to an LLM) and the image classification course project (CNNs, transfer learning) |
| .NET development | **Not met.** Java (drawing program, model-view-controller) and C++ are the nearest. Not claimed |
| System architecture, API design | The assistant: REST API in FastAPI, a container on Cloud Run, a scheduled data flow, agents behind it. Live Stock Prices: a Node server between a WebSocket feed, SQLite and the browser. Drawing program in MVC |
| Databases (SQL or NoSQL) | PostgreSQL at Himode, BigQuery and read-only SQL in the assistant, SQLite in Live Stock Prices, Databases course |
| Python and PyTorch or TensorFlow | Python throughout; PyTorch in NATO, Himode and the image classification project. No TensorFlow |
| Closed networks | Not asked for as experience ("Du vill arbeta ... i slutna nätverk"). Open models (Gemma, Qwen) run with vLLM and SGLang (Himode, skills); the assistant's tests run against a scripted model with no network. Nothing more claimed |
| Backend: services, APIs, data flows that let AI models work in a larger system | The assistant (first bullet), Live Stock Prices. Backend och data row |
| Defence context | NATO NCIA challenge, ranked 23rd of 57, ahead of several defence contractors (the NATO rule applies anyway) |
| Swedish citizen, full time on site in Linköping | Profile: "Svensk medborgare som flyttar till Linköping" |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser:

- Profile: both degrees (the ad's mathematics foundation), theory into code in a larger system, backend, machine
  learning and language models in PyTorch, citizenship and the move. "öppna språkmodeller som körs på GPU utan externa
  tjänster" was removed on Douglas's question (2026-12-03): the ad does not ask for it, and part of the Himode
  training ran on cloud GPUs (Lightning AI), so "utan externa tjänster" was not accurate.
- Himode in three bullets: the fine-tuning pipeline with SFT and GRPO (the nearest thing to an LLM thesis), multi-GPU
  runs with vLLM and the SGLang engine, the out-of-memory fixes and the SQL datasets.
- Partille in one bullet: the OCR evaluation in Python (development at work).
- The assistant in three bullets: backend and data flow; agents, read-only SQL and the refusal; evaluation and tests
  without network.
- NATO with the standing and the technical bullet (PyTorch transformers, Kalman filter).
- Image classification (computer vision, which the ad names), Live Stock Prices (backend, WebSocket, SQLite) and the
  drawing program (Java, the nearest to .NET) in one line each.
- MSc with the full thesis title (the ad asks for it), courses with Databases. BSc with its thesis title.
- Skills: development (languages and tools), ML, language models, backend and data, languages.

Left out: MCP server (the assistant shows API work better), TabPFN, forecasting, pricing case, statistics coursework,
password manager, home cluster, tutoring, earlier jobs. Power BI at Partille. The service accounts, BM25 and E5
details of the assistant and the per-radar error result in NATO were cut for space.

## Notes

- Facts checked 2026-12-03 in `new_repos/Swedish-Disclosure-RAG` (commit f020ebb): FastAPI and Cloud Run, data twice
  per weekday, "Bounded SQL" (read-only), "Grounded or refuse", 25 of 25 and 6 of 7, pytest with no network or model,
  58 tests collected.
- In an interview, expect questions on .NET and the thesis topic. Honest answers: no .NET yet, but Java and C++ and
  quick to pick up a new stack. The thesis is reinforcement learning, and the LLM work is the GRPO fine-tuning at
  Himode, which uses the same family of methods.
- My wording, for Douglas to check:
  - Profile: "Omsätter teori i kod som fungerar i ett större system, från backend med API:er och dataflöden till
    maskininlärning och språkmodeller i PyTorch".
  - Assistant: "skriver SQL med bara läsrätt", "GitHub Actions kör 58 tester mot en simulerad språkmodell utan nätverk".
  - MSc: "En agent för förstärkningsinlärning (PPO) som viktar en aktieportfölj, nu i drift med automatiserad veckovis
    körning".

## Log

- 2026-12-03: created, CV built (one page), no cover letter (not asked for)
- 2026-12-03: "utan externa tjänster" removed from the profile (not asked for, not accurate), CV rebuilt
- 2026-12-03: vLLM and SGLang both named as inference engines (Douglas), here and in the shared entries; CV rebuilt
- 2026-12-03: short personligt brev written as plain text (`cover-letter.txt`)
- 2026-12-03: personligt brev shortened (Douglas)
- 2026-12-03: applied (sent via Knowit (Teamtailor, ref teamtailor-8825228-2324563) with CV and personligt brev)
