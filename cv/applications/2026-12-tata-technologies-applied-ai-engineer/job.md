# Tata Technologies: Applied AI Engineer

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31838395 (Platsbanken, Annons-Id 31838395, published 2026-12-10)
- Employer: Tata Technologies Nordics AB, Gustaf Larsons Väg 15, Gothenburg. Full time, permanent, on-site
- Deadline: **2027-01-09**
- Contact: apply by e-mail to isabelle.perry1@tatatechnologies.com (draft in `email.txt`)
- Only candidates under consideration are contacted, within 10 working days after the closing date

## Ad

The full ad is in `pdf_prints/` (printed 2026-12-10). The ad is in English. An Engineering AI team that builds AI
tools, automation and agents for engineers, with a focus on the migration from CATIA V5 to 3DEXPERIENCE (3DX): a 3DX
Help agent, a Methods agent and a Script Migration agent with a coordinator, built in Copilot Studio and Azure AI
Foundry and connected to SharePoint, Jira, Azure DevOps and engineering systems. The role sits with 3DX experts and
method owners, turns vague asks into scoped problems, agrees with experts on what a good answer is and turns that
into evals and release gates, measures time saved, handles environments, access, DLP and cost, and coaches engineers
to build their own agents. Platsbanken lists 2-4 years as a systems developer as a merit.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Production-quality Python, data wrangling, ML fundamentals (evaluation, experimental design, problem decomposition) | Himode (CatBoost baseline, journals with negative results), RAG ingestion from two sources and 73 tests, NATO leave-one-scenario-out |
| Shipping LLM applications: RAG, instruction design, tool calling, agent orchestration, evals | The RAG assistant: supervisor and specialist agents, search and SQL tools, guardrails, evals of one agent against the team |
| Evals and release gates, measure before and after | RAG: 25 of 25 against 18 of 25, a deploy goes ahead only if the retrieval evaluation passes |
| Environments, access, DLP and cost | RAG: one service account per part, keyless deploys, read-only SQL on one view, dashboard of latency, tokens and cost |
| Azure and Microsoft 365 / Power Platform, or a new stack picked up quickly | **Partial.** Power BI and Excel (Microsoft row), Google Cloud and Terraform. No Azure, Copilot Studio or SharePoint |
| A new domain learned well enough to change how its experts work | Partille Power BI reports used in budget planning, NATO (sensor fusion, ahead of defence contractors) |
| Ownership: driven to production through blocked access, unclear owners or messy data | RAG deployed as an own project, with the production fixes bullet. Thesis taken from idea to automated weekly runs |
| Clear English with engineers and managers | Himode: weekly presentations to the team, findings to the founder |
| Nice to have: generative models, MCP or multi-agent systems | Himode fine-tuning, the MCP server, the multi-agent RAG |
| Nice to have: 3D modelling, hardware engineering, knowledge graphs, VBA, C# | Not met |

## Notes

- Started from the Sandvik AI Enablement Engineer CV (2026-12-09). Profile rewritten without third-person verbs (the
  Sandvik profile had "Builds and runs" and "Uses"). Gothenburg job, so no relocation line.
- RAG entry rebuilt against the repo at commit 3ddeab3: "sends each question to the specialist agents it needs",
  new bullets for ingestion twice every weekday, the deploy gate and the production fixes (ingestion restart, warm
  instance). CI test count is 73 (`pytest --collect-only`). The pool entry says 69, counted before today's commit.
- Deploys through GitHub Actions have not run yet (README, Status). The CV says "A deploy goes ahead only if the retrieval
  evaluation passes", which is what `deploy.yml` does. Be ready to say that in an interview.
- Dropped from Sandvik: the tutoring entry (only for coaching, and the page was full). Dropped for space: the answer
  diagram bullet (commit f4ed7dd). It can replace the production fixes bullet if Douglas prefers it.
- Added a Microsoft skills row with only Power BI and Excel. The letter says the cloud work is on Google Cloud rather
  than Azure, since the ad offers "or a proven habit of picking up a new stack quickly".
- Letter: 220 words, "Dear hiring team," as in other English letters. The ad names only an e-mail address, so
  "Dear Isabelle," is an option. My wording, for Douglas to check: "To check that the agent team was worth it" and
  "I look forward to building in Copilot Studio and Azure AI Foundry".
- Ask Douglas: any Azure, Microsoft 365, SharePoint, Jira, VBA or C# use (for example VBA in Excel at Partille)?
  None is on file, so none is claimed.

## Log

- 2026-12-10: created, CV (one page) and short cover letter built
- 2026-12-10: Himode called "a startup firm" instead of "an investment firm" (CV header, profile, letter), also in the pool entry
- 2026-12-10: applied (sent by e-mail to isabelle.perry1@tatatechnologies.com)
