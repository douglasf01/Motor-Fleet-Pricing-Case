# Vasa Vind: Dataingenjör inom förnybar elproduktion (Solna)

- Link: https://www.vasavind.se/dataingenjor-inom-fornybar-elproduktiion/ (published 2026-10-27)
- Apply: **by e-mail with CV and personligt brev to erik.holmgren@vasavind.se**
- Deadline: not stated. Selection and interviews happen continuously
- Contact: Erik Holmgren, chef för teknik, analys och system
- Place: the head office in Solna, with some travel to offices and sites in Sweden. Douglas lives in Gothenburg.
  Header keeps "Göteborg" and the profile ends "Flyttar till Stockholm"
- Employer: Vasa Vind, one of Sweden's leading owners and developers of large onshore wind power, growing in solar and
  batteries (171 turbines, about 530 MW, a 14 MW solar park, a 20 MW battery). About 25 employees
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/Dataingenjör inom förnybar elproduktion - Vasa Vind_1.pdf` (print from 2026-12-06, moved from
  `applications/`)

## Process notes

- First application to Vasa Vind (checked against the tracker and all application folders 2026-12-07).
- Built fresh from the Swedish pool and the Axfood CV, with the weight on data flows, databases, forecasting and
  visualisation rather than on agents.
- The ad asks for "ett starkt intresse för förnybar energi". Neither the CV nor the letter claims one, since nothing
  on record shows it. Douglas can add a sentence if it is true.
- Short personligt brev written 2026-12-07: `cover-letter.tex`, built to `Personligt_brev_Douglas_Fernstedt.pdf` (one
  page, about 235 words), plain text in `cover-letter.txt`. "Hej Erik," (Erik Holmgren, named in the ad), no date or
  subject line. The data flow (two external sources, SQLite and BigQuery, documented with diagrams, a service account
  per part); forecasting with gap filling and calibrated intervals; the thesis with decisions under trading costs, run
  and reported automatically; Power BI at Partille; the move to Stockholm and a start in February 2027.
- Letter, my wording for Douglas to check: "nära både drift och elhandel", "Visualisering och beslutsstöd känner jag
  från fyra år på Partille kommuns ekonomiavdelning".

## Ad (summary of the saved PDF)

A broad role between data engineering and analysis in the department for technology, analysis and systems
development, working with operations, electricity trading, finance and business development on wind, solar and
battery sites.

Tasks: collect, structure, quality-assure and store data from several sources; develop and maintain databases, data
flows and integrations between production systems, trading platforms and external systems; build and maintain
interactive visualisations and decision support; use AI and ML for forecasting, anomaly detection and optimisation and
to make programming and analysis more efficient; develop KPIs and analysis methods and automate recurring analyses and
reporting.

Requirements: master's or civilingenjör in computer engineering, mathematics, engineering physics, energy or similar;
good Python and SQL and experience setting up and maintaining databases and automated data flows with APIs; analysing,
quality-assuring and visualising large and complex data; understanding of AI and ML and responsible use of modern AI
tools; documenting data flows and communicating analyses in Swedish and English. Merit: structured systems development,
information security and cyber security; data work in wind, solar, storage, electricity trading, forecasting or
optimisation. Person: analytical, structured, takes initiative, explains complex relationships plainly.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's in mathematics or similar | Masterexamen i matematisk statistik (January 2027); kandidatexamen i matematik |
| Python and SQL; databases and automated data flows with APIs | The disclosure project: a scheduled flow twice per weekday from Nasdaq's news service and Finansinspektionens register into SQLite and BigQuery; Live Stock Prices (WebSocket API into SQLite); Himode datasets with SQL from PostgreSQL |
| Process, quality-assure and visualise large data | Forecasting: series with gaps and placeholder values, gaps filled with 22 % lower error; Power BI at Partille; the React dashboard; NATO filter removing 89--97 % of clutter reports |
| Visualisations and decision support | Power BI reports used in budgeting; React dashboard with live charts |
| AI and ML (forecasting, anomaly detection, optimisation); responsible AI tools | Forecasting project; CatBoost and fine-tuned models at Himode; the assistant's source rule and read-only SQL; Claude Code daily. Optimisation courses. **Anomaly detection not claimed** (the NATO clutter filter is the nearest) |
| Automate recurring analyses and reporting | Thesis: runs automatically every week with order planning and reporting; the scheduled data flow |
| Document data flows | "dataflödena är dokumenterade med diagram" (the README's diagrams) |
| Swedish and English | Språk row |
| Merit: information and cyber security | A service account per part; read-only SQL agent; "tjänstekonton med begränsad behörighet" on the skills row. The password manager is not included (space) |
| Merit: forecasting or optimisation | Forecasting project; Nonlinear and Large-Scale Optimization courses; the thesis decides under trading costs |
| Merit: wind, solar, storage, electricity trading | **Not met** |
| Interest in renewable energy | **Not claimed** (see process notes) |
| NATO rule | NATO in one bullet |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser.

- Profile: automated data flows from APIs to databases in Python and SQL, with forecasts, visualisations and AI on
  top; Partille; the move to Stockholm.
- Himode in two bullets: SQL datasets and models; backtest, documentation and the presentation.
- Partille in two bullets, as in the Axfood CV.
- The disclosure project renamed "Dataflöde och AI-assistent för svenska börsbolag", in three bullets: the data flow;
  the assistant on top; Google Cloud, Terraform, service accounts, tests and the diagrams.
- Forecasting in two bullets (data quality first), Live Stock Prices and NATO in one each.
- MSc: the thesis as an automated weekly system; courses with the optimisation ones. BSc with its thesis.
- Skills: Data, Analys och AI, Drift och säkerhet, Språk.

Left out: TabPFN, pricing case, statistics coursework, MCP server, password manager, drawing program, applied ML
coursework, home cluster, tutoring, earlier jobs, the evaluation numbers.

## Log

- 2026-12-07: created, CV and short personligt brev built (one page each), plain text copy of the letter alongside
