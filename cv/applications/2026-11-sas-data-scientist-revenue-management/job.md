# SAS: Data Scientist (Revenue Management & Network Optimization)

- Link: https://scandinavian-airlines-system-sas.contactrh.com/jobs/9669/44557220
- Listing: https://arbetsformedlingen.se/platsbanken/annonser/31696218 (Platsbanken, ad id 31696218)
- Reference to state in the application: 4167-44557220
- Location: SAS headquarters, Frösundavik, Solna (Stockholm)
- Deadline: 2026-11-16, 23:59. Applications are reviewed continuously and the
  position may be filled earlier.
- Contact: none given in the ad
- Team: AI Team, working with the Operations Research team

## Process notes

- Applications only through the SAS careers site, not by e-mail.
- Full-time, on site in Solna. Flexible arrangements "may be available".
- A background check is done at the final stage, because the role touches
  security-classified systems.
- The ad is in English, so the CV is in English.

## Form questions

- "Describe a machine learning, forecasting, pricing, or optimization
  solution you have developed. Answer size should be 200 characters or less."
  Draft answer (185 characters): "Reinforcement learning system that weights
  a Swedish equity portfolio weekly: 18.1% per year vs 12.9% for the index
  after all costs, confirmed on unseen data, now live in paper trading."

- "Tell us about a complex, loosely defined business problem that you
  translated into a data science solution. How did you approach the problem?
  Answer size should be 200 characters or less." Draft answer (186
  characters): "Himode asked if company news holds tradeable information. I
  turned it into dated events with a defined target, trained classifiers, and
  judged each idea in a backtest with trading costs."

- "Describe a machine learning model or analytical solution that you helped
  take from development into production. Answer size should be 200 characters
  or less." Draft answer (183 characters): "An LLM assistant for Swedish company disclosures, live on Google Cloud: scheduled data pipeline, Terraform, tests in CI, a labelled evaluation set and a dashboard of latency and cost."

## Ad

Text from the Platsbanken listing, printed 2026-11-12 (PDF in `pdf_prints/`).

> **Data Scientist Focused on Revenue Management & Network Optimization**
>
> At SAS, we're passionate about transforming aviation with cutting-edge
> technology. As part of our ongoing Digital & IT transformation, we are
> expanding our investments in AI, machine learning, advanced analytics, and
> data-driven decision-making to create smarter customer experiences and
> stronger commercial performance. As part of our AI Team, you'll shape the
> future of air travel by creating innovative, data-driven solutions that
> maximize revenue.
>
> You will work on one of the most challenging and rewarding problems in the
> industry: finding the right price, for the right customer, at the right
> time. Your work will ensure that the airline's Revenue Optimization remains
> scientifically robust, operationally scalable, and commercially impactful,
> directly shaping how revenue is optimized in a dynamic, competitive
> marketplace.
>
> Your responsibilities will center on turning business challenges into
> well-defined analytical problems and building end-to-end machine learning
> solutions that deliver measurable impact. You will design, train, and
> maintain models that power SAS's revenue optimization, ensuring they are
> accurate, scalable, and production-ready.
>
> A priority will be to deliver dynamic pricing, a groundbreaking shift in how
> SAS competes in the marketplace. At the same time, we are developing
> AI-driven revenue optimization at scale, ensuring our models continuously
> learn, adapt, and evolve with industry dynamics. [...]
>
> **Challenges You Will Work On**
>
> *Machine Learning & Optimization Techniques.* Build and deploy algorithms
> that power revenue and network decisions. Among other solutions, you'll
> develop demand forecasting, purchase probability, and revenue optimization
> models, leveraging a broad spectrum of AI methods. From classical ensemble
> methods to deep learning architectures and reinforcement learning
> frameworks, you'll select the most effective approach for each complex
> problem.
>
> *Operations Research.* Beyond building models, you'll explore new
> formulations, test novel algorithms and findings that push the boundaries of
> airline revenue optimization. You will convert advanced research into
> production-ready optimization and modeling solutions, collaborating with the
> Operations Research team to embed novel algorithms into initiatives that
> deliver measurable business impact.
>
> *MLOps.* Leverage end-to-end ML infrastructure to take models from research
> to production at scale. This includes designing reproducible training and
> inference pipelines, integrating CI/CD workflows for seamless deployment,
> and ensuring robust monitoring to detect drift and trigger automated
> retraining, keeping models stable and accurate in production.
>
> **To be successful we believe you have**
>
> - Master's Degree or higher with strong mathematics focus (Data Science,
>   Statistics, Econometrics, Applied Mathematics, Optimization, Computer
>   Science) or related field.
> - At least 3 years of industry experience within the Data Science domain.
> - Proven record of taking on loosely defined problems and translating them
>   into practical applications.
> - Strong mathematical background (e.g., linear algebra, calculus,
>   statistics, optimization).
> - More than 3 years' experience with Python, SQL and popular machine/deep
>   learning libraries.
> - Proficient with statistical and machine learning models (both supervised
>   and unsupervised learning).
> - Well-versed in cloud computing. Prior experience with Azure is a big plus.
>
> We believe you share our passion for data and algorithms. You're
> self-driven, persistent, creative, and curious, with a strong passion for
> learning. You seek to understand both the big picture and the intricate
> details that make it up. Like us, you get excited by commercial
> opportunities and proactively strive to create business value.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's with strong mathematics focus | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| At least 3 years of industry experience in data science | Not met. One summer at Himode and a thesis written with them |
| Loosely defined problems turned into practical applications | Profile; thesis framed as question, system, result; Himode first bullet |
| Linear algebra, calculus, statistics, optimisation | BSc course line; MSc courses lead with Nonlinear and Large-Scale Optimization |
| More than 3 years with Python, SQL and ML libraries | Python and SQL throughout. The CV states no number of years |
| Supervised and unsupervised models | Gradient boosting, deep learning, time series; BSc thesis on matrix completion |
| Reinforcement learning | Thesis (PPO); Himode (GRPO) |
| Demand forecasting | Nearest match: forecasting project (five interval methods compared in a rolling backtest, coverage 93-96%, related series used to cut error) |
| Forecasts turned into decisions with measurable value | Forecasting project third bullet (trading rule tested against costs); thesis |
| Ensemble methods, deep learning | CatBoost and XGBoost at Himode and in the NATO challenge; transformers; PyTorch |
| Reproducible pipelines, CI/CD, monitoring | Thesis reproducibility and automated weekly runs; disclosure project (CI, evaluation set, dashboard) |
| Cloud computing, Azure a plus | Disclosure project on Google Cloud. Not Azure |

Not covered: the three years of industry experience, airline or pricing
domain knowledge (dynamic pricing, revenue management, purchase probability
models), operations research as such (only optimisation coursework), drift
detection and automated retraining, and Azure. Nothing in the source material
supports these, so they are left off. The experience gap is the main risk and
belongs in the cover letter, stated plainly.

## How the CV was tailored

Started from the McKinsey version; differences:

- Profile rewritten around loosely defined questions, machine learning and
  optimisation models in use, and reproducible pipelines with cloud
  deployment.
- Thesis: the McKinsey framing (question, system, result) with the
  reproducibility and automated weekly runs from the Saab version.
- MSc courses lead with Nonlinear Optimization and Large-Scale Optimization,
  then Financial Time Series. Databases added for SQL.
- BSc gets a course line (linear algebra, analysis, probability, inference,
  numerical analysis), because the ad names that background.
- Himode: first bullet adds the PostgreSQL datasets; second adds cloud GPU
  training and MLflow.
- Partille cut to one bullet. Tutoring dropped for space.
- Projects: forecasting first with two bullets; the Swedish Disclosure RAG
  project framed as idea to a live cloud service with CI, evaluation and
  monitoring; NATO as one bullet. TabPFN and the statistics coursework dropped.
- Skills: a "MLOps and cloud" row; the statistics row leads with time series
  and names nonlinear optimisation (coursework).

## Open points

- Cover letter drafted (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt`); to
  be read and adjusted by Douglas. The ad does not ask for one. It states
  plainly that the three-year requirement is not met and asks to be
  considered for a junior position if the role needs someone more senior.
- The letter says he is willing to relocate to Stockholm (carried over from
  the Nordiska letter, not confirmed for this role), that he is a Swedish
  citizen (confirmed for Saab on 2026-11-10) and that he can start in
  February 2027 (carried over from the other letters).
- The reference 4167-44557220 must be stated in the application.

## Log

- 2026-11-12: created
- 2026-11-12: CV drafted from the McKinsey version, not yet sent
- 2026-11-12: cover letter drafted
- 2026-11-12: election forecast (statistics coursework) added to the CV and the letter as a second forecasting example
- 2026-11-12: election forecast removed again (a course exercise with no accuracy result); forecasting project expanded to three bullets instead
- 2026-11-12: applied (sent via SAS careers site with CV, cover letter and three form answers)
