# H&M: Senior Data Scientist, Markdown Retail (Stockholm)

- Link: https://career.hm.com/job/62ba4299-5709-41c0-863e-4c191e9ae90f/
- Location: Mäster Samuelsgatan, Stockholm. Full-time
- Deadline: not stated in the saved ad
- Contact: none given
- Ad saved as `pdf_prints/H&M Careers_1.pdf` (print from 2026-11-29, moved from `applications/`). The print has
  no title line; the role name comes from the body ("As a Senior Data Scientist on the team").
- Language: the ad is in English, so the CV is in English

## Process notes

- Checked against the tracker on 2026-11-29: no earlier H&M application.
- A **senior** role. The ad states no number of years, but the title is the main risk: Douglas graduates in
  January 2027 and has one summer at Himode.
- "We will not be able to offer relocation ... not able to proceed with candidates living/working outside of
  Sweden." Douglas lives in Sweden, so this does not exclude him. The header says "Gothenburg, moving to
  Stockholm", as in the Black Sheep CV.
- The ad does not mention a cover letter.
- The form has a field "Message to the Hiring Team" ("Let the company know about your interest working
  there"). Answer in `form-answer-message-to-hiring-team.txt`. My wording, for Douglas to check: the
  sentence offering a more junior level, and "can start in February 2027" (as in the other letters).

## Ad (summary of the saved PDF)

The Markdown Retail (MDR) team builds the models and pipelines that decide when and how much to discount
articles during sale, across stores and markets (sell-through, revenue, space for new collections). The role
owns the problem end to end, from data and model to the decision in production, and helps shape how the team
uses agentic AI to run experiments.

What you will do: own data science initiatives end to end; design, deploy and operate ML models and pipelines
on GCP (Vertex AI) with evaluation, monitoring and continuous improvement; statistics, ML and advanced
analytics for product and business decisions; quality, scalability and maintainability; monitoring and
troubleshooting after deployment; exploratory and ad hoc analysis presented clearly; work with business
experts and the product manager on the roadmap; contribute to standards and knowledge sharing.

Who you are: Bachelor's or Master's in statistics, engineering, CS or related; strong theory and practice in
statistics and ML; hands-on building and deploying AI applications (ML models, optimisation/decision systems,
agentic workflows) with rigorous experiment design, evaluation against business KPIs and measurable impact;
Python and LightGBM, CatBoost, scikit-learn or similar; MLOps, CI/CD and model monitoring, ideally on GCP
(Vertex AI); dbt or similar and SQL. Knowledgeable in evaluation for business impact, good communicator,
takes ownership, comfortable with ambiguity.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Bachelor's or Master's in statistics, engineering, CS or related | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| Strong statistics and ML, in theory and practice | MSc courses (Statistical Learning for Big Data, Regression Models, Bayesian Statistics, optimisation); BSc thesis; Statistics row |
| Building and deploying ML models | Himode CatBoost classifiers, thesis model in live paper trading |
| Optimisation and decision systems | Thesis: the RL system sets the portfolio every week, each decision paying costs. Nonlinear and Large-Scale Optimization courses |
| Agentic workflows | RAG assistant: supervisor, search and SQL agents, judge agent, deployed on Cloud Run |
| Rigorous experiment design | Thesis: 40 seeds, seven walk-forward folds, sealed holdout, correction for models tried. BSc Statistical Analysis and Experimental Planning (highest grade). Power analysis in the Statistics row (statistics coursework) |
| Evaluation against business KPIs, measurable impact | Thesis: return after all costs against the index, capacity up to SEK 100 million. Himode: account-level backtest with costs. Forecasting: the lead-lag rule stops paying at 25--50 bp |
| Python; LightGBM, CatBoost, scikit-learn | Python throughout; CatBoost at Himode; LightGBM, XGBoost and scikit-learn in skills. LightGBM added on Douglas's request (2026-11-29); no entry on the CV shows it in use |
| MLOps, CI/CD, model monitoring, GCP (Vertex AI) | **Partly.** RAG assistant: Cloud Run, Terraform, GitHub Actions CI/CD, deploy gate on retrieval quality, dashboard of volume, latency and cost. MLflow at Himode. Vertex AI only for calling Gemini, not for training or pipelines. No drift monitoring |
| dbt or similar, and SQL | SQL: Himode datasets from PostgreSQL, BigQuery, the SQL agent. **No dbt** |
| Exploratory analysis, presenting insights | Partille Power BI reports used for budget planning; Himode weekly presentations |
| Work with business experts and product manager | Partille (four years in a finance office); Himode |
| Ownership, comfortable with ambiguity | Himode first bullet (open question turned into a defined target); thesis from concept to live paper trading |
| Knowledge sharing | Himode: documented every experiment, negative results included |

Not covered: seniority and years in industry, retail or pricing domain knowledge (markdown, price elasticity,
sell-through), dbt, Vertex AI for model training and serving, drift monitoring and retraining.

## How the CV was tailored

One page, ordered Profile, Education, Experience, Projects, Skills (as the SAS revenue management CV, the
closest earlier role). New wording throughout, since the SAS profile uses third-person verbs.

- Profile: models used to make decisions, judged by the outcome of those decisions. The
  three examples match the ad's "ML models, optimisation/decision systems and agentic workflows".
- Thesis folded into the MSc entry and framed as a weekly decision system with costs. The evaluation bullet
  answers "rigorous experimentation design" and "evaluation against business KPIs", with the capacity result.
- MSc courses lead with statistical learning, regression and Bayesian statistics, then the two optimisation
  courses. BSc names Statistical Analysis and Experimental Planning (highest grade, from `grades.md`).
- Himode: the open question turned into a defined target (wording from the SAS form answer), CatBoost judged
  in a backtest with costs, then the GRPO fine-tuning with MLflow and the weekly reporting.
- Partille: one bullet, Power BI reports for decision makers first.
- RAG assistant with three bullets: the agents, the evaluation set and deploy gate, and CI/CD with a
  dashboard (the ad's MLOps and monitoring asks). Facts reused from the Swedbank CV (checked 2026-11-24).
- Forecasting kept as one bullet: markdown decisions rest on forecasts, and it shows a result judged by cost.
- Skills: CatBoost and LightGBM first in ML (scikit-learn moved there from Programming), "Experiment design and power analysis" first in Statistics, an "MLOps and
  cloud" row with Vertex AI.
- Left out: NATO (tried, cut for space as the weakest link to this ad), TabPFN, MCP server, live stock prices,
  password manager, home cluster, statistics coursework entry, tutoring, earlier jobs.

## Notes

- My wording, for Douglas to check:
  - Profile: "building models that are used to make decisions, and judging them by the outcome of those decisions rather than by accuracy alone".
  - Thesis: "A decision system (PPO) that sets a Swedish equity portfolio each week".
  - Himode: "Ported a model to Qlib and LEAN" (the pool entry says "a long-only direction model").

## Log

- 2026-11-29: created, CV built (one page), not yet sent
- 2026-11-29: LightGBM added to the skills row (Douglas's request), CV rebuilt (one page)
- 2026-11-29: message to the hiring team written
- 2026-11-29: applied (sent via career.hm.com with CV and the message to the hiring team in the folder)
