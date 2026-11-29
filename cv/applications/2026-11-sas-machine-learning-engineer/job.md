# SAS: Machine Learning Engineer

- Link: not recorded. Douglas pasted the ad text into the chat on 2026-11-13.
- Location: SAS headquarters, Frösundavik, Solna (Stockholm). Full time, on
  site, flexible arrangements "may be available".
- Deadline: 2026-11-16. Applications are reviewed continuously and the
  position may be filled earlier.
- Contact: none given. No applications by e-mail.
- Team: AI & Automation, a central function within SAS Digital & IT
- Language: the ad is in English, so the CV and the letter are in English.

## Process notes

- **Experience gap.** The ad asks for 2 to 5 years in machine learning
  engineering, MLOps or a related role. Douglas is a new graduate. A long
  shot, applied for because the engineering practices in the ad match what he
  has built.
- **Second SAS application.** The first is
  `2026-11-sas-data-scientist-revenue-management`, sent 2026-11-12, which
  appears to sit in the same AI function. The two CVs and letters must not
  contradict each other. The first letter says he has not built drift
  detection or automated retraining and that his cloud experience is Google
  Cloud, not Azure. This application says the same.
- A background check is done at the final stage, because the role touches
  security-classified systems. The letter states Swedish citizenship.

## Ad

Text as pasted by Douglas on 2026-11-13, shortened where marked.

> **Challenges you will work on**
>
> At SAS, machine learning has moved well beyond experimentation. As part of
> our ongoing Digital & IT transformation, we are expanding our investments in
> machine learning, automation, data platforms, and Generative AI. We design,
> deploy, and operate production models that support pricing decisions,
> personalize customer experiences, and make our operations smarter every day.
>
> As a Machine Learning Engineer, you will play an important role in
> developing, deploying, and maintaining machine learning solutions that
> create real business value. You will work closely with data scientists, data
> engineers, and AI engineers to help bring models from development into
> production and ensure they perform reliably at scale. [...]
>
> **Key Responsibilities**
>
> - Design, develop, test, deploy and monitor end-to-end pipelines for machine
>   learning models in Azure.
> - Apply MLOps best practices, including version control, continuous
>   integration, continuous delivery, continuous training, testing, and
>   monitoring, to ensure the quality and reliability of the machine learning
>   solutions.
> - Monitor model performance and help identify issues related to model
>   quality, drift, and reliability.
> - Support automation of model training, deployment, and retraining
>   processes.
> - Contribute to best practices for machine learning engineering, testing,
>   documentation, and deployment.
> - Work with Data Engineering and IT teams to ensure solutions are scalable,
>   secure, and reliable.
> - Help develop and improve CI/CD processes for machine learning
>   applications.
> - Participate in troubleshooting and resolving issues in production ML
>   systems.
> - Stay up to date with developments in machine learning, MLOps, and cloud
>   technologies.
>
> **The Team**
>
> We are a central AI & Automation function within SAS Digital & IT that
> develops and operates solutions across machine learning, automation, MLOps,
> and Generative AI. Our team consists of data scientists, AI engineers, ML
> engineers, and automation specialists [...]
>
> **To be successful we believe you have**
>
> - Master's Degree in Computer Science, Engineering, Machine Learning,
>   Mathematics, or a related field.
> - 2-5 years of experience in Machine Learning Engineering, MLOps, or a
>   related role.
> - Experience developing, deploying, and operating machine learning solutions
>   in production environments.
> - Hands-on experience with Azure ML, Azure Databricks, Azure Data Factory,
>   or similar cloud-based ML platforms.
> - Proficiency in Python, SQL, Git, and Bash.
> - Experience deploying and serving machine learning models through APIs, as
>   well as monitoring model performance in production.
> - Understanding of model evaluation techniques, hyperparameter tuning, and
>   validation approaches such as back-testing.
> - Familiarity with Infrastructure as Code, preferably Terraform on Azure.
> - Solid understanding of software engineering practices, including testing,
>   version control, and CI/CD principles.
> - Strong communication skills and the ability to explain and document
>   technical concepts clearly and effectively.
> - Experience with Generative AI, LLMs, or AI agents is considered a plus.
>
> We believe you are a curious and pragmatic engineer [...] Most importantly,
> you understand that successful machine learning is not only about models,
> but about delivering solutions that work in the real world and continue to
> provide value over time.
>
> **Additional information**
>
> Apply by November 16, 2026. We review applications continuously [...] due to
> GDPR regulations, we cannot accept applications via email. This is a
> full-time position (100%) based at our headquarters in Frösundavik, Solna,
> Stockholm. [...] As this role contributes to security-classified systems and
> business-critical capabilities, a background check will be conducted as part
> of the final stage of the recruitment process.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's in mathematics or a related field | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| 2 to 5 years in ML engineering or MLOps | Not met. One summer at Himode and a thesis written with them |
| ML solutions in production environments | Partly. The deployed service and the thesis in live paper trading are his own systems, not a business system |
| Azure ML, Databricks, Data Factory or similar cloud platforms | Google Cloud only (Cloud Run, BigQuery, Cloud Scheduler). The profile says so plainly |
| Python, SQL, Git, Bash | Programming row. Bash rests on the deploy and run scripts in his repositories |
| Serving models through APIs and monitoring | Disclosure service: FastAPI on Cloud Run, request logs, dashboard. vLLM serving at Himode |
| Evaluation, hyperparameter tuning, back-testing | Thesis: 40 seeds, walk-forward folds, sealed holdout. Forecasting: rolling backtest |
| Infrastructure as Code, preferably Terraform on Azure | Terraform on Google Cloud |
| Testing, version control, CI/CD | GitHub Actions with linting, 58 unit tests and deployment |
| Explain and document technical concepts | Himode experiment journals. Partille reports for colleagues who do not program |
| Generative AI, LLMs or agents (plus) | The multi-agent service, Himode fine-tuning, the Generative AI row |

Not covered: drift detection, automated retraining and continuous training.
Hyperparameter tuning is not described on the CV.

## How the CV was tailored

One page in English. Differences from the SAS Data Scientist version:

- Profile is about engineering: from experiment to a tested service, with
  pipelines, back-testing, an API, infrastructure as code, CI/CD and
  monitoring. It states that the cloud experience is on Google Cloud.
- The disclosure project is retitled "Multi-Agent RAG Service on Google
  Cloud" and has three bullets: serving, CI/CD with Terraform and service
  accounts, monitoring and evaluation.
- Thesis written as a system that runs every week, then the back-testing.
- Himode: the training pipeline first, with serving, tracking and
  versioning.
- Projects: the forecasting backtest in one bullet and the Kubernetes home
  server. NATO is left out.
- Skills: Bash and Git in the first row, then "MLOps and cloud".

## Cover letter

Drafted 2026-11-13 (`cover-letter.tex`, with a plain-text copy in
`cover-letter.txt`). It opens with the ad's closing point about solutions
that work in the real world, describes the thesis and the deployed service,
says the cloud is Google and not Azure, names the experience gap and the
missing drift and retraining work in one sentence, and mentions the Data
Scientist application.

## Form questions

Three questions, each limited to 200 characters. Answers as drafted on
2026-11-14 (Douglas may have adjusted them before sending):

1. A solution you helped deploy into production: "With the investment firm
   Himode I built an RL trading model and its weekly pipeline (Python,
   PyTorch), now in live paper trading. Automated runs, reports and
   reproducible results keep it reliable."
2. MLOps practices: "CI/CD in GitHub Actions: tests run before every deploy,
   so a broken change never ships. Terraform for infrastructure, MLflow for
   experiments, a dashboard for latency and cost. No retraining yet." A
   shorter variant without the last sentence was also offered.
3. Generative AI, LLMs and agents: "Fine-tuned Gemma and Qwen (SFT, GRPO,
   LoRA) at Himode to read company news. Built and deployed a multi-agent
   assistant in LangGraph with retrieval, tool use and a labelled evaluation
   set."

## Open points

- The letter says he is willing to relocate to Stockholm and can start in
  February 2027, as in the first SAS letter.
- The first SAS letter offered to be considered for a junior position. This
  one does not repeat that.

## Log

- 2026-11-13: created from the pasted ad text
- 2026-11-13: one-page English CV and cover letter drafted, not yet sent
- 2026-11-14: applied (sent via SAS careers site with CV, cover letter and three form answers)
