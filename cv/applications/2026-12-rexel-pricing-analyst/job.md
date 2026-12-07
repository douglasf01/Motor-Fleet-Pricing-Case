# Rexel (via Bravura): Pricing Analyst, Göteborg / Mölnlycke

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31801100 (Platsbanken, Annons-Id 31801100, published
  2026-12-01)
- Apply: https://ledigajobb.bravura.se/jobs/8779300-pricing-analyst-till-rexel/applications/new?promotion=2322199-arbetsformedlingen
- **Reference to give in the application: teamtailor-8779300-2322199**
- Deadline: 2027-05-30, but "löpande urval": the ad comes down when enough people have applied. Apply soon
- Contact: info@bravura.se, 010-171 47 10 (no name given)
- Employer: Rexel, recruited by Bravura Sverige AB. Direct recruitment: employed by Rexel, not by Bravura
- Form: full time, "tillsvidare- eller tidsbegränsad anställning", 6 months or longer. Start by agreement. A new role
- Place: Göteborg, Mölnlycke, or Rexel's nearby office
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/Pricing Analyst till Rexel - Bravura Sverige AB - Platsbanken_1.pdf` (print from
  2026-12-03, moved from `applications/`)

## Process notes

- First application to Rexel or Bravura.
- Douglas lives in Gothenburg, so no relocation line. Header "Göteborg".
- The process is competence-based, with a first phone interview. No cover letter asked for; `cover-letter.tex` from
  the Swedish template was removed.
- Short cover letter as plain text at Douglas's request (2026-12-03): `cover-letter.txt`, to paste into the Bravura
  form. No date or subject line. It gives the reference, a start in February 2027 (as in the other letters; the ad
  says start by agreement) and says plainly that price sensitivity is new. My wording, for Douglas to check: "för
  bättre prisbeslut", "Priskänslighet är därför det jag vill lära mig av kollegorna som kan affären".
- Started from the Deloitte CV (Swedish, analyst role, pricing case, business courses), with every entry checked
  again against this ad.

## Ad (summary of the saved PDF)

A new role developing Rexel's data-driven pricing. Strong analytical and technical skills matter more than pricing
expertise. Work with large datasets using SQL, Python or R, statistical methods and data modelling to find patterns,
test hypotheses, build models and simulate the effects of different price decisions. Close work with colleagues who
know the business and pricing, while the analyst brings the technical side.

Tasks: analyse large datasets for patterns, relationships and business opportunities; develop statistical models of
price sensitivity and simulate the effects of price changes; build and automate analysis flows with SQL, Python and
BI tools; produce decision support and visualisations for pricing decisions; help develop new data-driven ways of
working and analysis tools.

Requirements: a degree in for example data science, statistics, mathematics or industrial engineering and
management; experience analysing large, complex datasets; very good SQL and good Python, R or similar; Power BI or
similar; understanding of data modelling, data quality and how data from several sources is structured and combined.
Merits: machine learning, AI, optimisation, segmentation or predictive analytics. Fluent Swedish and English.

Person: curious about why things work, wants to dig into underlying relationships, works independently, takes
initiative, ready to revise conclusions, without prestige, explains technical results clearly.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in data science, statistics, mathematics or similar | Masterexamen i matematisk statistik (January 2027), kandidatexamen i matematik |
| Simulate the effects of different price decisions | Pricing case: 100,000 bootstrap years, the probability that claims exceed each premium level, a recommended premium with its loss ratio and its gap to the competitor. Pricing case bullet (the profile names the case) |
| Statistical models (price sensitivity) | Pricing case (Poisson frequency, exposure, inflation adjustment); car prices modelled with regression in R; thesis where every decision carries costs and market impact. Statistik row. **Not price elasticity of demand**: see Notes |
| Test hypotheses | Statistics coursework (model selection, ANCOVA); Statistical Analysis and Experimental Planning (VG); pricing case checks of inflation and the years used |
| Large, complex datasets | Himode event datasets; the assistant's 3,045 press releases, 682 report PDFs and 3,725 insider trades; thesis data |
| Very good SQL | Himode datasets with SQL from PostgreSQL; BigQuery in the assistant; Databases course. Data och analys row leads with SQL |
| Good Python, R or similar | Python in the pricing case, Himode and the assistant; R in the car price regression; SAS. Data och analys row |
| Power BI or similar | Partille: Power BI reports on IT purchasing costs, used by the departments in budget planning. Profile. Data och analys row |
| Data modelling, data quality, several sources structured and combined | The assistant: three sources structured as passages with company, date and page plus a table in BigQuery. NATO: reports from four kinds of sensor combined |
| Build and automate analysis flows | Thesis: weekly run and reporting automated. Himode datasets in SQL |
| Decision support and visualisations | Pricing case: a recommendation with its reasons; Power BI reports used in budget planning. Profile: "från rådata till ett beslutsunderlag" |
| Merit: ML, AI, optimisation, predictive analytics | CatBoost and fine-tuned language models at Himode; the multi-agent assistant; NATO; thesis; Large-Scale Optimization dropped from the course list for space |
| Ready to revise conclusions, curious about why | Himode: every experiment documented, negative results too, and which ideas held up. Pricing case: every assumption given a reason and tested |
| Explains clearly, works with business colleagues | Himode presentation to the founder (a C-suite executive at Plejd); Partille: found out what colleagues needed, reports presented to the departments |
| Business understanding | Partille: payments up to SEK 100 million a day and accounting for the municipal investments. Financial Accounting (B) in the BSc |
| Fluent Swedish and English | Språk row |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser:

- Profile: statistical models in Python, R and SQL up to a decision basis (the ad's "beslutsunderlag"), most recently
  for pricing a motor fleet, and the four years in a finance office (accepted Deloitte wording).
- Himode as analysis: SQL datasets, the models and the backtest, the presentation and the documented negative results.
  The GPU and LLM engineering detail is left out.
- Partille in two bullets: the Power BI reports first, then payments and accounting for the business side.
- Pricing case first among the projects, in three bullets, with the probability per premium level (from the README).
- Statistics coursework in one line for R and regression on prices.
- The assistant in one bullet framed as data from three sources structured for analysis, with SQL.
- NATO in one plain bullet with the standing (the NATO rule), framed as combining several sources.
- MSc: thesis with its trading costs and the automated weekly run; regression, big data and Databases courses.
  BSc with Financial Accounting and the statistics courses (grades from Ladok, as in the Deloitte CV).
- Skills: SQL first, then Python, R, SAS, Power BI, Excel. Statistik with GLM, Poisson, bootstrap and simulation.

Left out: forecasting (cut for space: hypothesis testing and simulation are covered by the pricing case and the
statistics coursework), MCP server, TabPFN, live stock prices, password manager, drawing program, home cluster,
tutoring, earlier jobs. The thesis results (cut for space, not asked for), the Ekonomi skills row (Partille shows it).

## Notes

- Facts checked 2026-12-03: pricing case README (probability per premium level, 400,000 SEK, loss ratio 65 %, 11 %
  under the competitor); `new_repos/Statistics-Coursework/README.md` (car prices in R, `carAnalysis.R`); the
  assistant's README (3,045, 682 and 3,725, twice per weekday).
- **Price sensitivity.** The pricing case is cost-based (what the claims will cost), not how customers react to a
  price. Nothing on the CV claims price elasticity. In an interview: the same tools apply (regression or a GLM of
  volume on price with controls, simulation of scenarios), and this is the part of the role Douglas would learn.
- **SQL.** The ad asks for "mycket goda kunskaper i SQL". The evidence is Himode, BigQuery and the Databases course.
  Expect SQL questions or a test.
- My wording, for Douglas to check:
  - Profile: "Bygger statistiska modeller i Python, R och SQL, från rådata till ett beslutsunderlag, senast för
    prissättningen av en fordonsflotta". "Har simulerat effekten av olika premienivåer i ett prissättningscase" was
    rejected as weak (Douglas, 2026-12-03).
  - Himode: "som ger köp-, behåll- eller säljsignaler utifrån nyheter och nyckeltal".
  - Pricing case: "tog fram sannolikheten att skadorna överstiger varje premienivå".
  - Assistant: "Strukturerade tre datakällor ... som textavsnitt med bolag, datum och sida samt en tabell i BigQuery".
  - MSc: "en agent för förstärkningsinlärning som viktar en portfölj av svenska aktier" and "Automatiserade den
    veckovisa körningen och rapporteringen".

## Log

- 2026-12-03: created, CV built (one page), no cover letter (not asked for)
- 2026-12-03: weak profile sentence on the pricing case folded into the sentence before it, CV rebuilt
- 2026-12-03: short cover letter written as plain text (`cover-letter.txt`)
- 2026-12-03: applied (sent via Bravura (Teamtailor, ref teamtailor-8779300-2322199) with CV and cover letter)
