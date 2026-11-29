# Nordea: Quantitative Risk Analyst (Credit Risk)

- Link: https://careers.nordea.com/job/Helsinki-Quantitative-Risk-Analyst-%28Credit-Risk%29-00500/1456120333/
- Job ID: 6765
- Location: Stockholm, Helsinki, Oslo or Warsaw; at least 60% from the office
- Deadline: 2026-11-24
- Contact: Martin Quarcoo (Head of Real Estate portfolios,
  martin.amarquaye.quarcoo@nordea.com), Chris Datema (Head of Corporate
  Portfolios, chris.datema@nordea.com), Matteus Arriaza-Hult (Head of
  Quantitative Methods & Projects, matteus.arriaza-hult@nordea.com)
- Department: Credit and Risk management; team: Risk Models Methodology & IRB
  models

## Process notes

- Seniority (Assistant, Regular, Senior or Lead) and pay depend on experience.
- Recruitment: one to three interviews, possibly work-related assessments such
  as ability tests, and background checks on final candidates.
- Working language is English.
- The transcript in this folder (`Transcript_Douglas_Fernstedt.pdf`) is the
  same file as `res/Transcript_Douglas_Fernstedt.pdf`.

## Ad

Text from the listing, printed 2026-11-11 (PDF in `pdf_prints/`).

> Would you like to take a central role in shaping Nordea's credit risk
> modelling landscape and add real business value for Nordea?
>
> We are looking for a Quantitative Risk Analyst to join our IRB modelling
> functions and drive the design, enhancement, and implementation of credit
> risk models across the organisation. The role combines advanced modelling,
> practical implementation of the models in our IT infrastructure and a sound
> understanding of banking. You need to enjoy working with large datasets,
> solve problems and find new and innovative solutions.
>
> **About our team**
>
> Meet the Risk Models Methodology & IRB models team. Our role is to develop
> and maintain models [...] Given the nature of our data and regulatory
> requirements, we use advanced modelling techniques and big data technology.
> In addition to using leading techniques for modelling and data, the team's
> role is general risk governance within credit risk modelling and
> methodology, including management of models, model implementation, data
> quality, documentation and model use.
>
> Collaboration. Ownership. Passion. Courage.
>
> **Main responsibilities**
>
> - Develop technical tools that can be used for model development and other
>   analysis, using tools such as Python.
> - Work on a subset of model lifecycle related activities like: data
>   pipeline, data quality work, development, documentation, implementation,
>   maintenance, monitoring, requirement setting, and user acceptance tests
>   within credit and impairment models.
> - Contribute to methodological standards, modelling tools, coding practices,
>   and continuous improvement of the modelling framework.
> - Drive projects within the IRB Models, and manage stakeholder relationships
>   in the Risk, IT and Business organisations.
> - Present & justify analyses, results, and their implications to
>   stakeholders, either through periodic activities or through ad-hoc
>   requests.
> - Provide technical guidance, review the work of other modellers, and
>   support setting modelling strategy and priorities.
> - Stay informed on regulatory developments and industry practices.
>
> **Who you are**
>
> - Curious, enjoy learning and are excited about bringing your ideas to the
>   table. Take ownership of the task but enjoy collaboration with others.
> - Confident in advanced quantitative modelling and eager to challenge ideas
>   constructively.
> - Communicate complex statistical or methodological concepts clearly to both
>   technical and non-technical audiences.
> - Enjoy working with large datasets and navigate well in tools used to
>   analyse them.
> - Work well in a dynamic environment with varying workload.
> - Are keen to find solutions and not only raise concerns.
> - Able to think big picture but know that the devil is in the details.
> - Committed to deliver high-quality work.
> - Interested in coding and development of technical tools.
>
> **Your background and skills**
>
> - A Master's or PhD in a quantitative field, for instance economics,
>   engineering, business, mathematics, science, statistics, finance, or
>   similar.
> - Interest or hands-on experience working with data & modelling and
>   conducting complex data analysis in financial services.
> - Previous experience with large volumes of data and programming. We use
>   mainly Python / SQL.
> - Interest in understanding of regulatory requirements related to IRB, IFRS9
>   and stress testing and different modelling techniques.

The start of the team description is cut off in the print; see the PDF.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's in a quantitative field | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| Data and modelling in financial services | Himode; thesis with Himode; Partille finance office |
| Model lifecycle: data pipeline, data quality, development, documentation, implementation, monitoring | Thesis bullets use these words; forecasting data error; Himode journals |
| Large volumes of data, Python and SQL | Python throughout; PostgreSQL at Himode; SQL first after Python in the skills row; Databases course |
| Advanced quantitative modelling | Regression and GLMs, survival analysis, GARCH, Bayesian computation |
| Validation and attention to detail | Walk-forward folds, sealed holdout, correction for model search; interval coverage backtest |
| Present and justify results to technical and non-technical audiences | Himode reporting; Partille Power BI reports; tutoring |
| Coding and technical tools | Reproducible runs, Git, pytest, Docker, MLflow |
| Understanding of banking | Partille payments and investment accounting; Financial Accounting course |
| English | Languages row |

Not covered: credit risk models (PD, LGD, EAD), IRB, IFRS9 and stress testing.
Nothing in the source material supports these, and the ad asks for interest
rather than experience, so they are left off the CV. The interest belongs in
the cover letter or the form. No big data technology (Spark and similar)
either.

## How the CV was tailored

Started from the McKinsey version; differences:

- Profile rewritten around building and validating statistical models on
  financial data, with the ad's lifecycle words (data pipeline, data quality,
  documentation, monitoring) and the finance office work.
- Thesis framed as a model lifecycle and its validation, with the
  reproducibility line from the Saab version. Result numbers kept.
- MSc courses lead with Statistical Learning with Regression Models and
  Financial Time Series; Databases added for SQL.
- BSc cut to one bullet; Financial Accounting added to the course list (it is
  on the degree certificate).
- Himode: the news classifiers, the PostgreSQL datasets and the documentation;
  the language-model pipeline is dropped. No result numbers.
- Partille gets two bullets, including Visma and Excel.
- Projects: forecasting first with two bullets (GARCH interval coverage, and
  the data error found in the original notebooks); statistics coursework leads
  with regression, Poisson regression and survival analysis; NATO cut to one
  bullet on error correction and validation; TabPFN dropped for space.
- Skills: SQL second; statistics row moved up with the GLM types spelled out
  (logistic regression from the Applied Machine Learning coursework, Poisson
  from the regression project); a "Data and tools" row.

## Update 2026-11-13

Brought in line with the later applications:

- The NATO project is replaced by the Swedish Disclosure project (built
  2026-11-12), in one bullet: daily ingestion into BigQuery, an agent that
  answers with SQL, and a monitoring dashboard. It answers the ad's Python
  and SQL, large data and implementation points better than the drone
  tracker. `nato.tex` is in the folder but commented out in `cv.tex`.
- BigQuery and Google Cloud added to the "Data and tools" row.
- "in development" is now "over the development period (2019 to August
  2025)".
- Semicolons removed and long sentences split (profile, thesis, Himode,
  statistics coursework, tutoring line).
- Cut for space: the Hamiltonian Monte Carlo bullet, and the detail on what
  each run is reproducible from.
- The ad was checked online on 2026-11-13: still open, closing date
  24/11/2026.

## Open points

- Cover letter drafted 2026-11-13 (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`), to be read and adjusted by Douglas.
  It presents the statistics behind credit risk models and the wish to learn
  IRB, IFRS 9 and stress testing, without a sentence about missing
  experience (removed at Douglas's request). It names all four
  offices and gives February 2027 as the start. It mentions the
  earlier application to the Forward Deployed AI Scientist role in one sentence.
- Thesis bullet says the model is "monitored": this rests on the live paper
  trading with automated weekly runs and reports. Adjust if it overstates.

## Log

- 2026-11-11: created
- 2026-11-11: CV drafted from the McKinsey version, not yet sent
- 2026-11-11: forecasting named as a team course project
- 2026-11-11: Douglas confirmed the Databases course will be completed; open point closed
- 2026-11-13: CV updated (disclosure project in, wording fixes), still one page, not yet sent
- 2026-11-13: cover letter drafted, one page
- 2026-11-13: letter now acknowledges the Forward Deployed AI Scientist application
- 2026-11-13: applied (sent via Nordea careers form with CV and cover letter; Sweden as primary location)
