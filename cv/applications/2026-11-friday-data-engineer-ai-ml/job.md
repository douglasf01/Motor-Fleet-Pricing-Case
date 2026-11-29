# Friday: Data Engineer med fokus på AI/ML

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31657613 (Platsbanken, ad id 31657613)
- Apply through: https://pnty-apply.ponty-system.se/friday?id=5332&pnty_src=platsbanken
- Location: Norrort, Stockholm. Consulting assignment of initially 6 months, employed by Friday
- Deadline: 2026-11-29. Ongoing selection, the ad may close early
- Start: "Omgående"
- Contact: recruiter Nora Sundberg
- Language: the ad is in Swedish, so the CV is in Swedish

## Process notes

- **No cover letter asked for.** The ad only says to apply through the link. `cover-letter.tex` from the
  Swedish template was removed for that reason.
- Checked against the tracker on 2026-11-24: no earlier Friday application.
- Security vetting with a register check before employment. Swedish citizenship may be required (it is on the CV).
- Friday is a recruitment and consulting company. The client is not named.

## Ad

The full ad is in `pdf_prints/` (printed 2026-11-24). Summary:

- Data pipelines for collecting, processing and transforming data from internal and external sources.
  Data quality, validation, automated workflows (Apache Airflow), integration with analysis and BI tools.
- AI/ML for classification, enrichment and analysis, with traditional ML and LLM-based methods.
- Existing stack: Python, Pandas, PySpark, Apache Airflow.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| University or civil engineering degree in a relevant field | MSc mathematical statistics (January 2027), BSc mathematics |
| 1-3 years of experience in a similar role | **Not met.** Himode summer 2026 only. Partille is finance, not data engineering |
| Strong Python and data engineering | The pipeline project (two external sources, SQLite, BigQuery, scheduled job), Himode datasets from PostgreSQL |
| Understanding of ML and LLMs, applied to data problems | Himode: the same events classified with CatBoost and with fine-tuned language models. RAG assistant |
| Pipelines, data quality, validation | Pipeline bullets 1 and 3 (date filter in code, tests). **Partly**: no separate data quality checks named |
| Automated workflows (Airflow) | **Partly.** Scheduled job on Cloud Run, weekly thesis runs. No Airflow |
| Pandas, PySpark | pandas in the skills row. **No PySpark** |
| Integration with BI | Partille: Power BI reports for the departments. BI skills row |
| Documentation, knowledge transfer, explaining to others | Himode: documented experiments, weekly meetings |

## How the CV was tailored

One page in Swedish, ordered Erfarenhet, Projekt, Utbildning, Kompetenser:

- The RAG project is renamed "Datapipeline och RAG-assistent för svenska börsbolag" and told from the data
  side: two external sources, SQLite, search indexes, BigQuery, scheduled job, Terraform, tests. The agents
  come last.
- Himode is told as datasets plus classification, comparing CatBoost with fine-tuned language models.
- Partille leads with the Power BI reports (the ad asks for BI integration) and the OCR evaluation.
- Live stock prices as a real-time pipeline. NATO for classification and clutter filtering.
- Skills lead with a "Data engineering" row and add a "BI" row.
- Header: "Göteborg, flyttar till Stockholm" (Douglas wants Stockholm roles).
- Left out: TabPFN, MCP server, password manager, home cluster, forecasting, tutoring.

## Notes

- Facts checked 2026-11-24 in the RAG repository (commit f020ebb): two external sources (Nasdaq's news
  service and Finansinspektionen), SQLite store, two indexes, trades to BigQuery, 53 tests. The repository
  does not use pandas, so pandas is only in the skills row, not in the project's tech stack.
- Start is "omgående", but Douglas studies until January 2027. Worth raising if Friday calls.
- My wording, for Douglas to check:
  - Profile: "Bygger datapipelines i Python som hämtar, bearbetar och laddar data från flera källor och körs
    automatiskt enligt schema."
  - Himode: "Klassificerade händelserna med två metoder och jämförde dem på samma data".

## Log

- 2026-11-24: created, CV built (one page), no cover letter (not asked for)
- 2026-11-24: on hold, Douglas chose to leave this one for now (still a draft)
- 2026-11-25: "datan" removed from the RAG project (two sentences reworded), CV rebuilt
