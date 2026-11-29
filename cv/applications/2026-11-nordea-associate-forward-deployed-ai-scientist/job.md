# Nordea: Associate Forward Deployed AI Scientist

- Link: https://careers.nordea.com/job/Stockholm-Associate-Forward-Deployed-AI-Scientist-111-46/1444243133/
- Job ID: 6226
- Location: Stockholm, Helsinki, Copenhagen, or Gdańsk / Gdynia / Warsaw; hybrid
- Deadline: 2026-12-30 ("as soon as possible")
- Contact: none named in the ad; applications only through the form
- Department: AI & Advanced Analytics (Group Technology); team: Forward
  Deployed AI

## Process notes

- Full-time, permanent. Not part of Nordea's Graduate Programme.
- Aimed at recent graduates and final-year students (graduating by summer
  2027), around three years of experience or less.
- Recruitment (from "How we recruit"): one to three interviews, possibly
  work-related assessments, and background checks on final candidates.
  Applying for several positions at once is covered in their FAQ; the
  Quantitative Risk Analyst application
  (`2026-11-nordea-quantitative-risk-analyst-credit-risk`) is open at the
  same time, so the two CVs should not contradict each other.
- The Polish GDPR consent clause in the ad applies only to candidates in
  Poland and is not on the CV.
- The transcript in this folder is the same file as
  `res/Transcript_Douglas_Fernstedt.pdf`.

## Form questions

- "This position follows a hybrid working model and requires regular office
  presence. Are you able and willing to work from one of our office locations
  in Stockholm, Helsinki, Gdańsk / Gdynia / Warsaw or Copenhagen?" A yes or no
  question with no way to pick the office. Answer yes: any of the offices is
  fine, and the letter says so.

## Ad

Text from the listing, printed 2026-11-11 (PDF in `pdf_prints/`, together with
the Nordea pages on recruitment, strategy, values and sustainability copied
from the Quantitative Risk Analyst folder).

> Welcome to Group Technology, where we pride ourselves on engineering
> solutions and platforms with a direct impact on Nordea's 2030 goals to
> modernize data technology state and accelerate AI across the organization.
>
> We are looking for a collaborative Associate Forward Deployed AI Scientist
> (Graduate / Junior Data Scientist), at the start of their tech career, with
> foundational technical skills and eagerness to learn to join our Forward
> Deployed AI team at Nordea. You will learn to design and build scalable AI
> solutions under the guidance of experienced professionals.
>
> **About our team**
>
> Meet the Forward Deployed AI team. We are a collaborative and result-driven
> team working closely with every part of the bank to execute AI use cases.
> [...] In this role, you will be embedded with the business areas with senior
> guidance, building strong partnerships and gaining deep domain expertise.
> This collaboration creates natural pathways for future career development,
> including potential transitions into business teams where your AI expertise
> will be highly valued.
>
> **What you will be doing**
>
> - Learn to design, develop, and scale transformative AI applications from
>   concept to production to create technology that makes a real impact
> - Contribute to development of AI applications that solve meaningful
>   problems, partnering with cross-functional teams throughout the
>   development lifecycle under mentorship
> - Support engineers and product teams in translating business needs into
>   practical AI solutions
> - Explore emerging AI tools and frameworks with guidance; share insights and
>   assist in building proof-of-concepts to drive AI execution
> - Develop foundational skills and knowledge covering advanced machine
>   learning models and algorithms for various business applications
>
> **Who you are**
>
> You bring a growth mindset, collaborative problem-solving skills and strong
> communication abilities. [...] around three or less years of professional
> experience.
>
> - BSc or MSc in Computer Science, Engineering Physics, Data Science,
>   Statistics, Mathematics, or equivalent (completed or graduating by summer
>   2027)
> - Academic projects, internships, or personal projects involving AI/ML
>   concepts and basic implementation
> - Foundational software engineering skills with basic proficiency in Python
>   and willingness to learn scalable, maintainable coding practices
> - Eagerness to learn model implementation and optimization for production
>   use
> - Basic understanding or willingness to learn cloud platforms (AWS, Azure or
>   GCP), particularly AI/ML and data services
> - Excellent collaboration skills and enthusiasm for working with diverse
>   teams including data scientists, engineers, and product stakeholders
>
> **It would be ideal if you also have**
>
> - Academic interest or coursework in Generative AI and Machine Learning
>   technologies
> - Project experience from agile environments or participation in tech-driven
>   transformation projects
> - Academic exposure or personal projects with agent development frameworks
>   and harnesses such as LangGraph, Deep Agents, AutoGen, CrewAI or similar,
>   including multi-agent coordination and sub-agent delegation
> - Basic understanding of testing methodologies and interest in learning
>   performance monitoring and maintaining reliability in production
>   environments

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| BSc or MSc in statistics or mathematics, graduating by summer 2027 | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| AI/ML projects, internships or personal projects | Himode; thesis; MCP server, NATO challenge, TabPFN |
| Python and maintainable coding practices | Python throughout; unit tests, pinned dependencies, reproducible runs; Engineering skills row |
| From concept to production | Thesis bullet: concept to a running system in live paper trading with automated weekly runs |
| Model implementation and optimisation | Himode fine-tuning pipeline with vLLM inference and multi-GPU training |
| Generative AI | Himode (Gemma and Qwen, LoRA, GRPO); Generative AI skills row; Deep Machine Learning course |
| Agent frameworks and harnesses | Disclosure project: LangGraph, a supervisor delegating to three specialist agents, a final agent merging. MCP server as a tool an LLM assistant calls |
| Cloud platforms (AWS, Azure or GCP) | Disclosure project deployed on Google Cloud (Cloud Run, BigQuery, Vertex AI, Terraform) |
| Testing, monitoring, reliability | Disclosure project: evaluation set, unit tests in CI, dashboard of latency and cost; offline tests for the MCP server; automated weekly reports in the thesis |
| Translating business needs; working with non-technical stakeholders | Profile; Partille second bullet; Himode reporting; tutoring |
| Banking domain | Partille payments and investment accounting; financial data at Himode and in the thesis |

Partly covered: cloud. Lightning AI (rented H100 GPUs at Himode) is on the CV
and in the letter. Not covered: AWS, Azure or GCP directly, agent frameworks proper
(LangGraph, AutoGen, CrewAI, multi-agent coordination) and agile project
work. Nothing in the source material supports these, so they are left off.
The ad accepts "willingness to learn" for cloud, which belongs in the form or
an interview answer; Docker, Kubernetes and MLflow are the nearest things
listed.

## How the CV was tailored

Started from the Quantitative Risk Analyst version for the same bank;
differences:

- Profile rewritten around building AI applications from concept to a running
  system, naming language models and LLM tools, with the finance office as
  evidence of working with people outside the field.
- Thesis framed as concept to running system; the validation detail (seeds,
  folds, model-search correction) is cut to the holdout and reproducibility.
- MSc courses lead with Deep Machine Learning and Applied Machine Learning;
  regression and time series courses dropped.
- BSc: Financial Accounting replaced by Introduction to Data Science and AI.
- Himode leads with the language-model pipeline, which the risk version left
  out entirely.
- Partille: second bullet reworded as needs turned into tools. Payment figure
  matches the risk analyst CV (up to SEK 100 million per day).
- Projects: MCP server first (new to this version), NATO with the transformer
  models, TabPFN for foundation models and testing. Forecasting and statistics
  coursework dropped.
- Skills: a "Generative AI" row and an "Engineering" row; the statistics row,
  SAS, Power BI and Excel are dropped.

Update on 2026-11-12, after the application was sent. The note above on what
is not covered predates it: LangGraph, multi-agent coordination and GCP are
now covered by the disclosure project. AWS, Azure and agile project work are
still not.

- Projects: the Swedish Disclosure RAG project added first. The MCP server
  cut to one bullet and TabPFN dropped to stay on one page.
- Profile: "tools for LLM assistants" replaced by "multi-agent LLM systems".
- Skills: LangGraph, RAG and Gemini API lead the Generative AI row; Google
  Cloud and Terraform lead the Engineering row. GRPO, Lightning AI, SQLite,
  uv and Linux dropped from the rows for space.
- Letter: the Sendify paragraph rewritten to lead with the multi-agent
  assistant, since it said the shipment server was the closest thing to agent
  work. Dated 12 November.
- The files as first sent are kept as `CV_Douglas_Fernstedt_sent-2026-11-11.pdf`
  and `Cover_Letter_Douglas_Fernstedt_sent-2026-11-11.pdf`.

## Open points

- MCP server dates "2025 -- 2026" come from the repository README (December
  2025 to February 2026).
- Cover letter drafted (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`); to be read and adjusted by Douglas.
  The ad does not ask for one. It says he would work from Stockholm and can
  start in February 2027.

## Log

- 2026-11-11: created
- 2026-11-11: CV drafted from the Quantitative Risk Analyst version, not yet sent
- 2026-11-11: payment figure set to up to SEK 100 million, same as the risk analyst CV
- 2026-11-11: cover letter drafted
- 2026-11-11: shipment server named as the Sendify code challenge in the CV and the letter
- 2026-11-11: Lightning AI (cloud GPUs at Himode) added to the CV and the letter
- 2026-11-11: letter now names Stockholm as the office and confirms regular office presence
- 2026-11-11: letter changed to any of the listed offices
- 2026-11-11: review pass: profile reworded, TabPFN named as a team project, letter paragraphs reordered
- 2026-11-11: Douglas confirmed the Databases course will be completed; open point closed
- 2026-11-11: letter: paragraph on missing AWS/Azure/GCP and LangGraph cut, Lightning AI moved into the Himode paragraph, "Since then" and the strategy sentence reworded
- 2026-11-11: applied (sent via Nordea careers form)
- 2026-11-12: CV and letter updated with the Swedish Disclosure RAG project
- 2026-11-12: applied (sent via Nordea careers form; CV and cover letter replaced 2026-11-12 with the versions that add the Swedish Disclosure RAG project)
