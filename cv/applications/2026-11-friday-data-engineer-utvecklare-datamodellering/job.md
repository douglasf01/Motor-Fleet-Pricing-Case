# Friday: Data Engineer/Utvecklare med intresse för datamodellering (client: unnamed tech company)

- Link: Friday's ad page (URL not saved). Apply through the link in the ad, not by email
- Location: Solna Strand, Stockholm. Consulting assignment, employed by Friday
- Published: 2026-10-12. Deadline: not given. Ongoing selection, may be filled before the deadline
- Start: by agreement. Salary: market rate
- Contact: recruiter Mattias Isik
- Language: the ad is in Swedish, so the CV is in Swedish

## Process notes

- **No cover letter asked for**, but Douglas wanted one (2026-11-25). `cover-letter.tex` builds to
  `Personligt_brev_Douglas_Fernstedt.pdf` (one page).
- **Security vetting required**, and citizenship requirements may apply. "Svensk medborgare" is in the profile.
- Same recruiter as the draft `2026-11-friday-data-engineer-ai-ml` (different client and contact).
- The client is "an established tech company that builds products and systems for critical services"
  (samhällsviktiga verksamheter). Not named. The team is new: data and AI engineers.

## Ad

Structuring and linking data from several technical systems: data modelling, information structures,
ontologies and semantic layers. Experience with these is explicitly *not* required, interest in
programming, logic and complex problems is.

Tasks: solutions for structuring and handling data, modelling information and linking data sources and
systems, programming, data processing and data quality, ontologies and semantic data models, working with
data and AI engineers.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in e.g. computer science, mathematics, engineering physics | MSc mathematical statistics (January 2027), BSc mathematics. Both in the profile's first sentence |
| Programming, e.g. Python or SQL | Programmering row, the pipeline project, Himode datasets with SQL |
| Data structures, data modelling or databases | Databases project (ER model, FDs, BCNF and 4NF, PostgreSQL schema with views). Datamodellering row |
| Interest in practical technical work and complex problems | Pipeline project running in production on Google Cloud. NATO challenge |
| Very good Swedish and English | Språk row |
| Merit: data engineering, data integration | Pipeline project: two external sources, SQLite, BigQuery, scheduled job, 53 tests |
| Merit: information modelling | Databases project |
| Merit: ontologies, semantic data, knowledge graphs | **Not met.** Not claimed |
| Merit: graph databases, RDF, OWL, SPARQL | **Not met.** Not claimed |
| Merit: similar questions in earlier work, thesis or projects | NATO: radar, radio, camera and acoustic reports joined into tracks (linking sources). Thesis pipeline |
| Data quality | Pipeline: date filter enforced in code, tests, evaluation against test questions with answers |

## How the CV was tailored

Built from the Friday AI/ML version and the database work, one page in Swedish:

- Profile: both degrees, pipelines in Python and SQL, the Databases course, joining sensor data, citizenship.
- New project entry `databases.tex` first under Projekt: the DIT622 database design task. Facts checked
  2026-11-25 in `dit622/task1` and `task2` (ER diagram, FD.txt with BCNF and 4NF, tables.sql, views.sql with
  PathToGraduation).
- The RAG project told from the data side (unchanged from the Friday AI/ML version, checked at commit f020ebb).
- NATO kept for linking four kinds of sources and for the critical-services client.
- Himode: datasets with SQL first, then classification, then documentation and weekly meetings.
- Partille cut to one bullet. Its BI and finance detail matters less here.
- Skills: a "Datamodellering" row. No BI or Ekonomi rows.
- Left out: live stock prices, TabPFN, MCP server, forecasting, tutoring.

## Open points for Douglas

- The Databases course is written as finished (Douglas, 2026-11-25). The entry still only claims what tasks 1
  and 2 contain.
- Nothing on ontologies or knowledge graphs. If you have read up on RDF/OWL or tried a graph database, a line
  in the profile about it would hit the merits list.
- My wording, to check:
  - Profile: "Har läst kursen Databases med ER-modellering, funktionella beroenden och normalisering."
  - Profile: "Slog samman rapporter från fyra olika typer av sensorer till gemensamma spår i en datautmaning från NATO."
  - Databases: "Gjorde en ER-modell utifrån en beskrivning av hur ett universitet registrerar studenter på kurser."
  - Databases: "Vyer räknar fram varje students väg till examen direkt ur tabellerna."

## Cover letter, to check

Paragraphs: degrees, the Databases course (ER model, FDs, BCNF and 4NF, the login key as an example of what the
FDs showed, PostgreSQL with views), linking sources (the pipeline and NATO), the honest gap on ontologies and
graph databases, citizenship and security vetting, moving to Stockholm, start February 2027.

My wording, not checked against anything Douglas has written:

- The Databases paragraph says "jag" for the steps. If the tasks were done in a pair, they should say "vi".
- "Där var den svåra delen att avgöra vilka rapporter som hör till samma föremål." (NATO, data association.)
  Confirm that this was the hard part.
- "… har jag inte arbetat med men vill gärna lära mig." and the last two sentences of that paragraph (motivation).
- Start "februari 2027", as in the Saab letter. The ad says start by agreement.

## Log

- 2026-11-25: created, CV built (one page), no cover letter (not asked for)
- 2026-11-25: Databases course written as finished ("Har läst", "hösten 2026"), CV rebuilt (one page)
- 2026-11-25: "datan" removed from the RAG project (two sentences reworded), CV rebuilt
- 2026-11-25: cover letter written and built (one page)
- 2026-11-25: letter: short bridging sentences removed ("Så arbetade vi …", "Det är just därför …")
- 2026-11-25: applied (sent via Friday's ad link with the CV and the cover letter)
