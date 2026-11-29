# Saab: Data & Machine Learning Engineer

- Link: https://www.saab.com/career/job-opportunities/data--machine-learning-engineer
- Location: Gothenburg
- Organisation: Airborne Early Warning (AEW), the GlobalEye AEW&C system
- Deadline: 15 November 2026
- Contact: none given in the ad

## Process notes from the ad

- They ask for a CV, a cover letter, and relevant transcripts or certificates.
  The official transcript is `res/Transcript_Douglas_Fernstedt.pdf` and the
  bachelor's degree certificate is `res/Bachelor_Degree_Douglas_Fernstedt.pdf`.
- The position requires passing a security vetting, and citizenship
  requirements may apply.

## Ad

Text from the listing, printed 2026-11-10 (PDF in `pdf_prints/`).

> We are looking for a talented and driven Data & Machine Learning Engineer to
> join our Airborne Early Warning (AEW) organization and help shape the future
> of data-driven development, testing, verification, and evaluation for one of
> the world's most advanced Airborne Early Warning & Control (AEW&C) systems,
> GlobalEye.
>
> This is an opportunity to work at the intersection of Data Engineering,
> Analytics, and Machine Learning, helping establish and grow our data and
> machine learning capabilities. As part of an emerging area within the
> organization, you will develop technical solutions, explore new ways of
> working, and support the adoption of modern data-driven methods across
> engineering teams.
>
> The primary focus of this role is to build and improve data pipelines,
> analytics capabilities, and machine learning solutions using data generated
> throughout the development and testing of the GlobalEye system. You will
> collaborate closely with test engineers, systems engineers, software
> developers, product owners, and domain experts to transform complex
> technical data into actionable insights and scalable solutions.
>
> As a Data & Machine Learning Engineer, you will:
>
> - Design, develop, and maintain scalable data pipelines for engineering and
>   product data.
> - Develop and improve machine learning workflows and supporting
>   infrastructure.
> - Analyze complex datasets and create solutions that generate measurable
>   value for engineering and development teams.
> - Collaborate with systems engineers, software developers, product owners,
>   and domain experts across the organization.
> - Help establish and mature data-driven ways of working.
> - Identify opportunities where analytics, automation, and machine learning
>   can improve engineering processes, product quality, and decision-making.
> - Contribute to initiatives from concept through implementation and
>   operational use.
> - Support colleagues and stakeholders in understanding and adopting data,
>   analytics, and machine learning methodologies.
>
> **Your profile**
>
> We believe that success in this role is driven as much by mindset as by
> technical expertise. You are a self-driven, problem-solving, and proactive
> person who takes ownership of your work and thrives in environments where
> structures and ways of working continue to evolve. With a curious mindset
> and a passion for continuous learning, you enjoy exploring new technologies
> and approaches.
>
> You are comfortable navigating ambiguity, creating clarity when needed, and
> driving initiatives forward both independently and together with others.
> Most importantly, you are motivated by solving complex challenges, creating
> value through practical solutions, and helping others embrace opportunities
> within data, AI, and machine learning.
>
> **Required qualifications**
>
> - Master's degree in Computer Science, Engineering Physics, Electrical
>   Engineering, Data Science, Applied Mathematics, or a related engineering
>   discipline.
> - Experience in software development, data engineering, analytics, machine
>   learning, or a similar technical field.
> - Experience developing solutions using Python and modern data processing or
>   machine learning frameworks.
> - Understanding of data pipelines, data modeling, and modern data processing
>   concepts.
> - Ability to communicate and collaborate effectively with stakeholders
>   across technical and executive business domains.
>
> **Meritorious experience**
>
> - Experience with sensor data, sensor fusion, or real-time data processing.
> - Experience working with complex technical products or systems in highly
>   engineered environments.
> - Knowledge of MLOps practices, model deployment, and workflow automation.
> - Experience with cloud-based Data & AI platforms.
> - Experience with technologies such as Delta Lake, Iceberg, Kafka, Spark,
>   Airflow, Dagster, MLflow, PyTorch, Pandas, JAX or other large-scale data &
>   machine learning tools.
> - Military service and/or defence-related experience.

## Background: the other pages

From the other PDFs in `pdf_prints/`:

- Saab: defence and security company, about 30,000 employees, headquartered
  in Sweden. Purpose: "to help nations keep their people and society safe".
- Emma Berglund profile: heads the Giraffe radar programme in Gothenburg.
  Themes: technology going straight into use, teamwork ("you don't have to be
  the best on your own"), a down-to-earth culture, saying yes before feeling
  fully ready.
- Innovation page: innovation "starts with someone identifying a problem";
  small, short projects with a "fail fast" motto.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's degree in applied mathematics or similar | MSc Mathematical Statistics, graduating January 2027 |
| Experience in software, data engineering, analytics or ML | Himode; thesis; projects |
| Python and data processing or ML frameworks | Python throughout; PyTorch, pandas, scikit-learn |
| Data pipelines, data modelling | Profile; thesis pipeline; Himode training pipeline and PostgreSQL; Databases course |
| Collaboration with stakeholders | Partille (reports for several administrations); shared journals at Himode; tutoring |
| Sensor data, sensor fusion, real-time processing | NATO challenge (radar, RF, EO/IR, acoustic; online tracker on 0.2 s frames) |
| MLOps, deployment, workflow automation | MLflow, reproducible runs, automated weekly scoring in paper trading; Docker, Kubernetes; disclosure project (scheduled ingestion job, Terraform, CI) |
| Cloud-based Data & AI platforms | Disclosure project on Google Cloud: Cloud Run, BigQuery, Vertex AI |
| MLflow, PyTorch, Pandas | All three named |
| Defence-related experience | NATO NCIA challenge |
| Security vetting and citizenship | "Swedish citizen" in the profile |

Not covered: Spark, Kafka, Airflow, Dagster, Delta
Lake, Iceberg, JAX, and military service. Nothing in the source material
supports these, so they are left out.

## How the CV was tailored

Started from the Optiver version; differences:

- Profile rewritten around pipelines and ML systems end to end, names sensor
  fusion, and states Swedish citizenship for the security vetting.
- Thesis entry describes the pipeline, reproducibility and automated live
  operation; the finance results are cut to one clause.
- Himode leads with the training pipeline and tooling (Hugging Face Hub, vLLM,
  MLflow, PostgreSQL); finance terms are reduced.
- Partille gets a bullet with the Power BI reports and the OCR evaluation.
- Projects: NATO first with three bullets and the sensor names a radar
  engineer uses; Live Stock Prices added for real-time data; the forecasting
  project is dropped and TabPFN cut to one bullet.
- Skills: a "Data and MLOps" row second; Swedish listed first.
- No grade average: the 1-to-10 conversion was for a Dutch reader, and Saab
  gets the transcript.

Update on 2026-11-12, after the application was sent:

- Projects: the Swedish Disclosure RAG project added second, framed as a
  cloud data pipeline and deployed service. Live Stock Prices and TabPFN
  dropped to stay on one page (their files remain in the folder).
- Skills: Google Cloud (Cloud Run, BigQuery) and Terraform added to the
  "Data and MLOps" row; SQLite, uv and Linux dropped to keep it on one line.
- The CV as first sent is kept as `CV_Douglas_Fernstedt_sent-2026-11-10.pdf`.
- The cover letter is unchanged.

## Open points

- "Swedish citizen" confirmed by Douglas on 2026-11-10.
- Cover letter drafted (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`); to be read and adjusted by Douglas.
  It states a start in February 2027, which is an assumption.
- Military service is listed as a merit; add it if applicable.

## Log

- 2026-11-10: created
- 2026-11-10: CV drafted from the Optiver version, not yet sent
- 2026-11-10: pre-send check; Himode wording corrected (data was read from PostgreSQL, not prepared in it; "versioned" dropped)
- 2026-11-10: cover letter drafted
- 2026-11-10: applied (sent via Saab career page with CV, cover letter, transcript and bachelor's degree certificate)
- 2026-11-12: CV updated with the Swedish Disclosure RAG project (cloud pipeline on Google Cloud)
- 2026-11-12: applied (sent via Saab career page with CV, cover letter, transcript and bachelor's degree certificate; CV replaced 2026-11-12 with the version that adds the Swedish Disclosure RAG project)
