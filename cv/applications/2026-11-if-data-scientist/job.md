# If: Data Scientist, Commercial pricing (Stockholm)

- Link: https://if.wd502.myworkdayjobs.com/en-US/Careers/job/Nordic/Data-Scientist_JobReqID11643-1
- JobReqID11643. "Posted 9 days ago" on 2026-11-29
- Location: Bergshamra (Stockholm), Ballerup (Copenhagen) or Turku. Applying for Stockholm. Hybrid possible
- Deadline: **2026-11-30**. Screening and interviews start immediately
- Start: as soon as possible or by agreement
- Contact: Fredrik Gløckner, Nordic Head of Commercial Analysis, fredrik.glockner@if.no
- Language: the ad is in English, so the CV is in English
- Ad saved as `pdf_prints/Data Scientist_1.pdf` (print from 2026-11-29, moved from `applications/`)

## Process notes

- Second If application. `2026-11-if-generative-ai-specialist` (JobReqID11595, Copenhagen or Finland) was sent
  on 2026-11-29 through the same Workday account. Both CVs keep "Gothenburg, Sweden" in the header and say "Open
  to relocating to ..." in the profile: Copenhagen there, Stockholm here (Douglas's choice, 2026-11-29).
- Apply with the resume and a questionnaire in Workday. No cover letter asked for. The questions are not in the print.
- "Fluent proficiency in the local language is required, as well as English." Stockholm means Swedish, which is
  Douglas's native language.
- If's extended fit and proper requirements, including background checks.

## Ad (summary of the saved PDF)

Commercial lines pricing team (pricing, reserving and use of insurance data). Tasks: tools and systems for
pricing insurance, and predicting the claim cost of the insurance sold. Ownership of systems that support
pricing. Work with colleagues in product development across the Nordics. The team mixes senior insurance
profiles with recent hires who bring new ways to work with data.

Who you are: curious and analytical, hands-on in SQL, R or Python; a master's in mathematics, statistics,
engineering or computer science (some in the team are actuaries); structured, gets things done, plans own
work; communication and cooperation; fluent local language and English.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's in mathematics, statistics, engineering or CS | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| Hands-on in SQL, R or Python | All three, plus SAS: Himode datasets in SQL, statistics coursework in R and SAS, forecasting and thesis in Python |
| Predicting claim cost (pricing models) | Motor fleet pricing case: claim count and claim cost for 2026 as a compound Poisson model with exposure, estimation error and random variation, premium at an expected loss ratio of 65 % (profile and first project). Also: Poisson GLM with a log-exposure offset and a dispersion test (the structure of a claim frequency model), car price regression with model selection, GLMs and survival analysis in the Statistics row. **No insurance pricing experience** |
| Tools and systems that support pricing | Thesis: data pipeline to automated weekly runs. The deployed service with a scheduled pipeline, SQL on BigQuery and tests |
| Mathematically challenging work | MSc and BSc courses, thesis validation, Bayesian methods |
| Structured, independent, plans own work | Thesis carried end to end; documented experiments at Himode |
| Communication and cooperation | Himode weekly meetings and journals; Partille reports used by the departments |
| Business understanding | Four years in a finance office (payments, accounting for SEK 1 billion in funds), Financial Accounting course |
| Fluent local language and English | Swedish native, English fluent |

Not covered: insurance work experience, actuarial training, a fitted severity model (gamma or Tweedie GLM; the case used the observed amounts), reserving.

## How the CV was tailored

One page, ordered Profile, Education, Experience, Projects, Skills, started from the Nordea and Resurs Bank
credit risk CVs (statistics-heavy roles):

- Profile: GLMs with the Poisson exposure offset named, survival analysis, Bayesian methods, the four languages
  in the ad and SAS, the motor insurance pricing case (frequency, severity, a premium with its uncertainty), the
  finance office, open to relocating to Stockholm.
- Thesis framed as a model from data pipeline to weekly runs, with its validation and result.
- MSc courses lead with Statistical Learning with Regression Models and Bayesian Statistics. BSc names
  Statistical Inference, Experimental Planning and Financial Accounting.
- Himode: the SQL datasets and CatBoost classifiers, then documentation and weekly meetings. No LLM work.
- Partille with two bullets: payments and investment accounting, then reports and tools.
- Projects: the motor fleet pricing case first (added 2026-11-29, from `new_repos/Motor-Fleet-Pricing-Case`),
  then statistics coursework (car prices, Poisson GLM, survival, mixed models) and the forecasting interval
  comparison. The deployed question-answering service was cut to make room for the case.
- Left out: the question-answering service (cut for the case), NATO, TabPFN, MCP server, live stock prices, password manager, home cluster, tutoring, earlier jobs.

## Notes

- Coursework facts checked 2026-11-29: Statistics-Coursework (commit a4e8484), `poissonControllers.R` fits
  `glm(family = poisson(link = "log"), offset = log(size))` with a dispersion test. Forecasting README
  (commit 3306866): the original summed one-day quantiles covered 100 %, GARCH filtered historical simulation
  covered 93-96 % and had the best interval score of five methods.
- My wording, for Douglas to check:
  - Profile: "Poisson regression with an exposure offset" (the exercise is air traffic controller errors with
    `log(size)` as offset).
  - Forecasting: "Compared five interval methods in a rolling backtest and chose GARCH filtered historical
    simulation".
- Workday questions answered in `form-answer-motivation.txt`, `form-answer-fit.txt`,
  `form-answer-expectations.txt` and `form-answer-languages.txt` (the same four questions as the GenAI role).
  My wording, for Douglas to check: the motivation and expectations answers, which are my guesses at what
  he wants. Fit facts come from the coursework and thesis checks above.

## Log

- 2026-11-29: created, CV built (one page), no cover letter (not asked for)
- 2026-11-29: header back to "Gothenburg, Sweden", profile ends "Open to relocating to Stockholm" (as in the GenAI CV), CV rebuilt
- 2026-11-29: answers to the four Workday questions written
- 2026-11-29: pricing case added (profile, first project, fit answer), question-answering service cut, CV rebuilt (one page)
- 2026-11-29: motivation answer reworded around the pricing case (my wording, for Douglas to check)
- 2026-11-29: applied (sent via If careers site (Workday) with CV and the four form answers in the folder (motivation, fit, expectations, languages))
