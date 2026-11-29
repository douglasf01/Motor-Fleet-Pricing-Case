# Nordiska: AI Engineer

- Link: https://career.nordiska.com/jobs/8219921-ai-engineer
- Location: Stockholm
- Deadline: none given; "We review and interview continuously"
- Contact: Lydia Cezar, lydia.cezar@nordiska.com (questions about the role)
- Team: Data & AI, department Tech
- Language: the ad is in English, so the CV is in English. Nordiska's own
  site is in Swedish, and the ad counts knowledge of Swedish as valuable.

## Process notes

- Background checks are part of the final stage.
- Nordiska (Bankaktiebolaget Nordiska) is a bank: savings accounts, real
  estate and corporate financing, and an Embedded platform that lets partners
  build saving, lending, payments and cards into their own products
  (Card-as-a-Service partnerships with SAS, Porsche, Miles & More). Banking
  licence since 2024; 224 employees and a loan portfolio of SEK 11.4 billion
  per Q3 2026 (from the front page print).

## Ad

Text from the listing, printed 2026-11-11 (PDF in `pdf_prints/`, together with
Nordiska's Swedish front page).

> **AI Engineer** (Tech, Stockholm)
>
> Ready to combine strong engineering skills, an entrepreneurial mindset and
> a passion for AI to help redefine the future of digital banking? As an AI
> Engineer at Nordiska, you'll build production-ready AI solutions that
> improve our products, transform how we work and create new business
> opportunities. [...]
>
> **About the Role**
>
> As an AI Engineer, you will join our Data & AI team and play an important
> part in Nordiska's AI ambitions. We have a strong focus on integrating AI
> into how we build products, improve operations, and develop our business.
> [...] You will work closely with engineers, data specialists, product teams,
> and business stakeholders to turn that potential into practical solutions.
>
> This is an entrepreneurial role in a fast-moving field. You will have the
> opportunity to explore new ideas, influence technical decisions, and take
> solutions from early concepts to production. At the same time, you will
> balance speed and experimentation with the security, reliability, and
> regulatory expectations of a bank.
>
> In the role, you will:
>
> - Identify and develop AI use cases that create measurable value for
>   customers, partners, and internal teams.
> - Design, build, test, and deploy generative AI and machine learning
>   solutions.
> - Develop applications and services using large language models,
>   retrieval-augmented generation, agentic workflows, and related
>   technologies.
> - Integrate AI capabilities into Nordiska's products, platforms, and
>   internal workflows.
> - Build evaluation and monitoring processes for solution quality,
>   performance, cost, and reliability.
> - Experiment with emerging models, frameworks, and approaches, turning
>   promising ideas into practical solutions.
> - Write maintainable, well-tested code and contribute to shared engineering
>   standards, documentation, and code reviews.
>
> **Your Professional Profile**
>
> - Curious and adaptable [...]
> - Entrepreneurial and product-minded: You take initiative, identify
>   opportunities, and focus on turning ideas into solutions that create real
>   business value.
> - Collaborative and responsible: You take ownership of your work,
>   communicate openly, and understand the importance of quality, security,
>   and trust.
>
> We believe that you have:
>
> - A degree in computer science, engineering, data science, or another
>   relevant technical field, or equivalent practical experience.
> - Strong programming skills in Python, C#, or a comparable language,
>   together with sound software engineering fundamentals.
> - Knowledge of machine learning, generative AI, and the principles behind
>   modern AI systems.
> - Practical experience from professional work, academic projects,
>   internships, open-source contributions, or personal AI projects.
> - Familiarity with relevant frameworks and tools, such as PyTorch,
>   TensorFlow, scikit-learn, or large language model APIs.
> - An entrepreneurial mindset and the ability to move from an initial idea to
>   a working solution.
> - Strong communication skills in English and the ability to collaborate
>   effectively across technical and non-technical teams.
>
> Experience building agentic AI systems using frameworks such as LangGraph,
> Goose, or similar orchestration tools is considered an advantage. Experience
> with LLM application development, MLOps, data engineering, C#/.NET, or
> designing and operating cloud infrastructure at scale in Azure, AWS, or GCP
> is also valuable, as is knowledge of Swedish or financial services.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in a relevant technical field | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| Python and sound software engineering | Python throughout; tests, pinned dependencies, reproducible runs; Live Stock Prices (TypeScript) as a second language |
| Machine learning and generative AI | Himode fine-tuning pipeline (Gemma, Qwen, LoRA, GRPO); Generative AI skills row; Deep Machine Learning course |
| Practical experience from work and projects | Himode; thesis; three projects with repositories |
| PyTorch, scikit-learn | Skills rows; TabPFN project |
| From an initial idea to a working solution | Profile; thesis bullet: concept to a running system with automated weekly runs |
| Evaluation and monitoring | Disclosure project: labelled evaluation set, dashboard of latency and cost; thesis: sealed holdout, automated weekly scoring and reporting |
| Maintainable, well-tested code | Disclosure project: unit tests in CI; MCP server offline tests |
| LLM application development, RAG, agentic systems, LangGraph (advantage) | Disclosure project: LangGraph, supervisor and three specialist agents, hybrid retrieval, Gemini API. MCP server as a tool an LLM assistant calls |
| Cloud infrastructure in Azure, AWS or GCP (valuable) | Disclosure project on Google Cloud (Cloud Run, BigQuery, Terraform). One small service, not at scale |
| MLOps, data engineering (valuable) | MLflow, Docker, Kubernetes, PostgreSQL in the Engineering row; Himode pipeline |
| Financial services, Swedish (valuable) | Partille payments and investment accounting; financial data at Himode and in the thesis; Swedish (native) |
| Technical and non-technical teams | Profile; Partille second bullet |

Not covered: C#/.NET, TensorFlow, Azure and AWS, and cloud infrastructure at
scale. Nothing in the source material supports these, so they are left off.

## How the CV was tailored

Started from the Nordea Forward Deployed AI Scientist version; differences:

- Profile: "generative AI and machine learning solutions ... from a first idea
  to a tested system", and the finance office line now names payments, since
  Nordiska's products are payments, lending and savings.
- Himode: second bullet adds that the classifiers were evaluated in a backtest
  with costs (wording from the Quantitative Risk Analyst CV).
- Projects: Live Stock Prices added as a web application built end to end,
  for the product and software engineering side. The NATO challenge and the
  tutoring line are dropped for space.

Update on 2026-11-12, before sending:

- Projects: the Swedish Disclosure RAG project added first, since the ad
  names RAG, agentic workflows, LangGraph, evaluation and monitoring, and
  GCP. The MCP server cut to one bullet and TabPFN dropped to stay on one page.
- Profile: "tools for LLM assistants" replaced by "multi-agent LLM systems".
- Skills: LangGraph, RAG and Gemini API lead the Generative AI row; Google
  Cloud and Terraform lead the Engineering row. GRPO, Lightning AI, SQLite,
  uv and Linux dropped from the rows for space.

## Open points

- Cover letter drafted (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`); to be read and adjusted by Douglas.
  The ad does not ask for one. It is addressed to Lydia Cezar, the contact
  named for questions about the role.
- The letter says he is willing to relocate to Stockholm (his decision) and
  can start in February 2027, which is carried over from the other letters
  and should be confirmed. The relocation sentence was moved there from the
  CV profile.
- The letter calls Himode an investment firm, as the sent Nordea letter does.

## Log

- 2026-11-11: created
- 2026-11-11: CV drafted from the Nordea Forward Deployed version, not yet sent
- 2026-11-12: CV updated with the Swedish Disclosure RAG project as the lead project, not yet sent
- 2026-11-12: profile states willingness to relocate to Stockholm
- 2026-11-12: cover letter drafted; relocation sentence moved from the profile to the letter
- 2026-11-13: applied (sent with CV and cover letter)
