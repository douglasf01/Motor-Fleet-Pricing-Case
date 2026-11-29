# SEB: Tech Trainee Programme 2027-28, AI Engineer with passion of AIOps

- Link: https://jobs.eu.lever.co/seb/14a58170-781b-4a67-921a-fb45f596a288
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

- A small AIOps team whose solutions detect anomalies, automate labour-intensive tasks, enable
  agent-driven operations and simplify searches for internal teams.
- "help design, build, maintain and secure scalable AIOps services across SEB - from experimentation to
  production."

## What they ask for

The first three are required. The rest are under "We also believe you".

| Requirement | Where the CV answers it |
| --- | --- |
| Graduated within two years, or before 1 September 2027 | MSc finished January 2027 |
| Analytical and problem-solving skills, ownership | The degree, the projects taken to a running service |
| Communication, working in English | Languages row, Himode |
| Turn ideas into practical, well-engineered solutions | The assistant: tests, CI, infrastructure as code |
| Design patterns, architecture, microservices operations | Not met. Single services only, said in the letter |
| Cloud architecture and cloud services | Google Cloud (Cloud Run, BigQuery, Vertex AI), Terraform |
| Compute-intensive data architectures from ingestion to inference | Partly. Himode: datasets, GPU training and serving. The assistant's ingestion job |
| Backend development, preferably Go and Python | Python (FastAPI). No Go, said in the letter |
| Relational databases such as PostgreSQL and MySQL | PostgreSQL at Himode, SQL throughout |
| React.js and JavaScript | Live stock price dashboard |
| Small cross-functional team | Himode team, team coursework |
| Practical experience in AI or machine learning | Himode, the assistant, the NATO project, the thesis |
| Team context: anomaly detection | Partly. NATO: models that separate drones from clutter |
| Team context: agent-driven operations | The multi-agent assistant, the MCP server |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills:

- Profile: AI from experiment to a running service, then Python with PostgreSQL and React.
- Himode has three bullets: fine-tuning with PostgreSQL datasets, the SGLang serving backend, and the
  out-of-memory failures traced and fixed.
- The assistant has three bullets: agents, failure modes handled in code, and operations (logging,
  dashboard, Terraform, tests).
- NATO is one bullet about separating signal from clutter, as the nearest thing to anomaly detection.
- The React dashboard, the MCP server and the home Kubernetes cluster are one bullet each.

## Notes

- My wording, for Douglas to check:
  - Letter: "that is the path I have followed in my own work this year".
  - Letter: "When training runs failed because they ran out of memory, I traced each failure to its cause
    and fixed it".
  - Letter: "The closest I have come to anomaly detection is a NATO data challenge".
  - Letter: "I have not written Go" and "I learn languages quickly".
  - CV profile: "machine learning that separates signal from noise in sensor data".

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

**This application is ranked 1 of 4.**

## Log

- 2026-11-17: created, CV, full cover letter and 100-word letter written
- 2026-11-17: applied (sent via SEB careers form with CV, 100-word cover letter and GPA answer; SEB preference rank 1 of 4)
