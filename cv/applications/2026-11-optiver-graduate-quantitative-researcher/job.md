# Optiver: Graduate Quantitative Researcher (2027 Start)

- Link: https://www.optiver.com/join-us/jobs/quantitative-research-and-machine-learning/amsterdam/graduate-quantitative-researcher-2027-start/
- Location: Amsterdam
- Department: Quantitative Research & Machine Learning
- Level: Graduate
- Deadline: none stated
- Contact: recruitment inquiry form on the site (no applications by email)

## Process notes from the ad

- CV must be in English, submitted through the form on the job page.
- If selected, online assessments follow, and applying confirms you can take
  them **within 7 days**. Apply when you have a free week.
- Re-apply rule: after an online assessment or interview for any Optiver
  quantitative graduate or intern role, there is an 8-month wait before
  applying again, at any office. One attempt counts for all locations.
- Visa sponsorship and relocation are offered where needed (not needed for a
  Swedish citizen in the Netherlands).

## Ad

Full text from the listing, printed 2026-11-10 (PDF in `pdf_prints/`).

> If you enjoy using mathematics and code to investigate difficult questions,
> you could make a direct contribution to Optiver's success in global markets.
> As a Graduate Quantitative Researcher, you'll work across the full research
> process, from framing the question and choosing the data to building,
> testing and deploying models. Machine Learning is central to the work,
> whether you're extracting signals, forecasting prices or modelling
> relationships. Our data, compute and production infrastructure let you test
> ideas quickly, understand where they fail and decide what to investigate
> next.
>
> Our researchers believe in academic discourse and invite fellow researchers,
> traders and engineers to challenge each hypothesis. Different perspectives
> help improve the question, the model and how it performs in production.
> Through constant testing, analysis and refinement, you'll help our
> quantitative models adapt as markets evolve.
>
> **Your onboarding**
>
> You'll participate in Global Optiver Academy, a structured onboarding
> programme for graduates. It gives new joiners a shared foundation in how
> Optiver trades, builds systems, and manages risk before they move into their
> teams. As part of your onboarding, you'll gain exposure to the AI tools and
> technologies that support research and development across the business.
>
> **Your responsibilities**
>
> Depending on the team you join, you'll own the research end to end. That
> could include:
>
> - Building models for pricing, forecasting and signal discovery, choosing
>   the statistical, mathematical or Machine Learning methods that best fit
>   the problem.
> - Working across petabytes of market, order-flow and unstructured data to
>   find signals that improve strategies as conditions change.
> - Monitoring models in production and using live behavior to refine your
>   assumptions and decide what to investigate next.
> - Using deep learning and AI-enabled workflows to shorten the loop from
>   hypothesis to evidence.
> - Working directly with researchers, traders and engineers to shape problems
>   and understand how system constraints affect performance.
>
> **Who you are**
>
> We're looking for aspiring Quantitative Researchers who are versatile and
> creative in innovating and suggesting new solutions. In return, we'll give
> you the freedom to pursue your ideas and implement them right into our
> production systems.
>
> - An academic degree in Engineering, Physics, Maths, Econometrics, Computer
>   science or equivalent, with outstanding academic achievements
> - Programming experience in any language (preferably Python, but C, C++,
>   Basic, JAVA, etc. are also a plus)
> - Ability to apply concepts of probability, calculus and linear algebra
> - Competitive attitude and eagerness to constantly improve
> - Ability to learn quickly
> - Excellent verbal and written English language skills

## Background: the four Optiver pages

From the other PDFs in `pdf_prints/` (About us, How we work, Education, "We
believe in the power in numbers"). These are marketing pages with little
detail; the points that matter for an application:

- What the firm does: a market maker. "We continuously quote buy and sell
  prices across global financial markets", using its own capital.
- Scale they quote: co-location at 70+ exchanges, petabyte-scale research
  infrastructure, systems processing over 1 million trades daily.
- Values: take ownership, aim for excellence, do our best work together,
  challenge the status quo, do the right thing.
- "Delta structure": team training, shared profit pool, flat hierarchy,
  transparent teams, market leadership. Ideas are "challenged openly and
  refined through rapid iteration".
- Graduates start in the Global Optiver Academy, run by former traders,
  researchers and engineers.
- Recent news on the About page: majority stake in the energy trader Northpool
  (announced August 2026, completed November 2026).

None of these pages describes the assessments or interviews. The site links a
"Applying to Optiver Europe: Recruitment FAQ" that is not saved here and is
worth reading before applying.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in maths or similar, outstanding academic achievements | MSc Mathematical Statistics, BSc Mathematics, master's grade average, final semester at 225% pace |
| Programming, preferably Python; C++ and Java a plus | Python throughout; C++ and Java listed second and third under Programming |
| Probability, calculus, linear algebra | BSc course line; Statistics skills line |
| Full research process, from question and data to tested, deployed models | Profile; thesis from point-in-time data to paper trading; Himode from data preparation to backtest |
| Signals, forecasting prices, modelling relationships | Himode news signals; thesis stock selection; forecasting project with cross-series lags |
| Monitoring models in production | Thesis strategy in live paper trading |
| Awareness of system constraints (costs, execution) | Thesis costs, spreads, market impact, hourly execution, capacity to SEK 100 million |
| Competitive attitude | NATO data challenge |
| Hypotheses challenged openly | Negative results documented at Himode |

## How the CV was tailored

Started from the Jane Street version; differences:

- Profile rewritten around the full research process and financial data,
  where the Jane Street one led with deep learning.
- Thesis entry leads with costs, spreads, market impact and execution (a
  market maker's concerns) and adds the capacity result; the architecture and
  reproducibility details are dropped.
- BSc gets a course line (probability, inference, analysis, linear algebra)
  because the ad asks for those by name.
- Himode leads with the tradeable-information question, gradient boosting and
  the backtest; the LLM work is second. It no longer says "multi-GPU": the
  Himode repo describes the ROCm machine as a single GPU. Skills says "GPU
  training".
- Projects: the Financial Time Series forecasting project is added and comes
  first; NATO and TabPFN are cut to one bullet each.
- Skills: C++ and Java moved up; Statistics before Machine learning; Qlib and
  LEAN added.

## Open points

Resolved:

- Grades: master's average added to the MSc entry (see log).
- The forecasting repository is public on GitHub and in step with the local
  copy (checked 2026-11-10).

Settled in the pre-send check on 2026-11-10:

- Partille: SEK 100 million per day is correct (confirmed by Douglas; the
  SEK 10 to 50 million in older notes is out of date).
- "Final semester at 225% of full-time pace" and "sealed" holdout: kept as
  written, by decision.
- Forecasting project: the CV now says the price series are synthetic.

## Log

- 2026-11-10: created
- 2026-11-10: CV drafted from the Jane Street version, not yet sent
- 2026-11-10: forecasting entry rewritten to match the cleaned project repository (results verified there)
- 2026-11-10: master's grade average added to the MSc entry (7.5 out of 10 so far, converted; method in `cv/grades.md`)
- 2026-11-10: pre-send check done; four points raised and settled, listed under open points; courses moved to their own bullet; forecasting data marked as synthetic
- 2026-11-10: applied (sent via Optiver job page form; print of the submitted form in pdf_prints)
