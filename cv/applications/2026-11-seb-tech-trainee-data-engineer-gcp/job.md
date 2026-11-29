# SEB: Tech Trainee Programme 2027-28, Data Engineer with GCP developer skills

- Link: https://jobs.eu.lever.co/seb/d5fafc8a-20b3-42b9-a1d8-cef3c0fefb9a
- Location: Stockholm
- Deadline: 10 January 2027, 23:59 CET
- Programme start: 1 September 2027, six months, then full-time employment in the role
- Contact: none given
- Language: the ad is in English and asks for the CV in English

## Process notes

- Read from SEB's job board on Lever on 2026-11-17. There is no PDF print of this ad in `pdf_prints/`, and
  the tool that read the page returned a summary with short quotes, not the full text. Print the ad if
  the exact wording is needed later.
- The form asks for a short cover letter of at most 100 words: `form-answer-short-cover-letter.txt`.
  A full one-page letter is also in the folder (`Cover_Letter_Douglas_Fernstedt.pdf`), in case it can be
  uploaded.
- The form also asks for the university GPA and its scale. Answer used for the AI Research Analyst form:
  master's about 4.0 and bachelor's about 3.6 on a 3 to 5 scale, converted (see `cv/grades.md`).
- Same recruitment process as the other SEB trainee roles: psychometric tests, interviews, a case exercise
  with a presentation, SEB Day, background checks.
- The postings do not say whether a candidate may apply to several trainee roles.

## Ad

Summary:

- Equities Business Intelligence team within Tech Trading Equities, which develops the Markets Data
  Warehouse. A cross-functional team of eight with GCP developers and colleagues who maintain commercial
  and SaaS systems used in equity trading.
- Data engineering on Google Cloud, "using AI as a key tool", through the whole development cycle from
  requirements to deployment, close to business stakeholders. BI solutions for trading decisions.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Graduated within two years, or before 1 September 2027 | MSc finished January 2027 |
| Analytical and problem-solving skills, ownership | The degree, the thesis, the pipeline as own project |
| Communication, working in English | Himode weekly presentations, reports for the departments at Partille |
| Basic programming skills in Python | Throughout |
| Interest in data engineering and cloud technologies | The pipeline project, first in Projects |
| Advantage: Google Cloud Platform | BigQuery, Cloud Run, Cloud Scheduler, Vertex AI |
| Advantage: Terraform | Infrastructure of the pipeline |
| Advantage: GitHub | GitHub Actions runs linting and tests on every push |
| Advantage: JavaScript | Live stock price dashboard (TypeScript/JavaScript) |
| Team context: equity trading | Thesis on Swedish equities, Himode, the equity price dashboard |
| Team context: BI for decisions | Power BI reports used for budget planning |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills:

- The assistant project is retitled "Data Pipeline and AI Service on Google Cloud" and written from the
  data side: the scheduled job, BigQuery, Terraform with access limited per part, then the agents on top.
- Himode leads with the datasets built with SQL from PostgreSQL. Partille leads with the Power BI reports.
- The thesis bullet names the point-in-time data pipeline and the automated weekly reporting.
- Skills have rows for data engineering and Google Cloud.
- Cut: the machine learning detail, the NATO project, the MCP server.

## Notes

- My wording, for Douglas to check:
  - Letter: "The role combines the two things I have worked with most this year".
  - Letter: "built on point-in-time data so that no decision uses information that was not available at
    the time".
  - Letter: "I have not worked on a data warehouse that a trading business depends on".
  - CV: "the service can only read the data, and only the ingestion job can write it" (from the SAS
    Machine Learning Engineer letter) and "twice every weekday" (from the Saab AI developer CV).

## Ranking among the four SEB trainee applications

Recommended order of preference, set 2026-11-17 (my recommendation, for Douglas to confirm):

1. AI Engineer with passion of AIOps (`2026-11-seb-tech-trainee-ai-engineer-aiops`). Uses the strongest
   skills on the CV: practical AI and ML, agents, a Python backend, PostgreSQL, React and cloud.
2. Data Engineer with GCP developer skills (`2026-11-seb-tech-trainee-data-engineer-gcp`). Every listed
   requirement and advantage is met (Python, Google Cloud, Terraform, GitHub, JavaScript), and the team
   works with equities. Less modelling than the first.
3. AI Research Analyst (`2026-11-seb-tech-trainee-ai-research-analyst`). Fits the research training, but
   asks for a computer science foundation and organisational research, which are not there.
4. Junior Engineer, AI, Innovation and Cross-Team Delivery
   (`2026-11-seb-tech-trainee-junior-engineer-ai-innovation`). A reasonable fit, but the ad is vague and
   names no technologies, so it is the hardest to argue for.

If the aim is the best chance of an offer and not the preferred work, swap 1 and 2.

**This application is ranked 2 of 4.**

## Log

- 2026-11-17: created, CV, full cover letter and 100-word letter written
- 2026-11-17: applied (sent via SEB careers form with CV, 100-word cover letter and GPA answer; SEB preference rank 2 of 4)
