# OpenAI: Applied AI Engineer - Startups (Stockholm)

- Link: https://openai.com/careers/applied-ai-engineer-startups-london-uk/
- Team: AI Deployment Engineering (Technical Success)
- Location: London, Berlin, Munich, Stockholm or Paris. Applying for Stockholm
- Deadline: none stated
- Contact: none given
- Language: the ad is in English, so the CV is in English
- Ad saved as `pdf_prints/Applied AI Engineer - Startups _ OpenAI_1.pdf` (print from 2026-11-29, moved from
  `applications/`)

## Process notes

- Checked against the tracker on 2026-11-29: no earlier OpenAI application.
- The form has an optional "Additional Information" field (motivation or context). Answer in
  `form-answer-additional-information.txt`. My wording, for Douglas to check: "What draws me to this role is
  the loop it describes" and "can start in Stockholm in February" (as in the other letters).
- This CV does not name the model the assistant calls (Gemini). It was left out of the tech stack for space, not
  hidden; the repository and other CVs name it.

## Ad (summary of the saved PDF)

The AI Deployment Engineering team works with frontier startups as technical advisors, and turns what it learns
into evaluation systems, product improvements and better model behaviour.

Tasks: work with startup customers on critical workflows, uncover failure modes and find high-impact
improvements; prototype and iterate on prompts, agents and workflow designs; turn real usage into clear,
reproducible evals, benchmarks and technical artifacts for Product and Research; build repeatable tools and
evaluation approaches; judgment in ambiguous settings; relationships in the startup ecosystem.

You'll thrive if you: have strong software engineering and AI fundamentals (startup CTO, software engineer, ML
engineer, data scientist or equivalent; shipping production systems end to end is a strong plus); have been a
technical founder or engineer at an early-stage startup; know or are interested in model training pipelines and
reinforcement learning; have built AI applications, agents or evaluation systems and can reason about model
behaviour in complex workflows; work well with highly technical users; move between prototyping, debugging,
evaluation design and collaboration; communicate across technical and non-technical audiences; high agency,
product sense, durable improvements over one-off fixes.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Software engineering and AI fundamentals (engineer, ML engineer, data scientist) | MSc (January 2027); Himode summer; deployed assistant with tests and CI. **No full-time engineering role** |
| Shipping production systems end to end (strong plus) | **Partly.** The assistant is deployed as a demo service; the thesis system runs every week |
| Technical founder or early-stage startup engineer | **Not met** |
| Model training pipelines and reinforcement learning | Himode: GRPO with LoRA on top of SFT for Gemma and Qwen, vLLM and SGLang; thesis: PPO; skills row |
| AI applications, agents, evaluation systems | The assistant (supervisor, search and SQL agents, judge), labelled test set, single-agent baseline; MCP server |
| Reason about model behaviour in complex workflows, uncover failure modes | Assistant: why hybrid search lost to embeddings (no Swedish stemming), specialists cannot see each other's findings; TabPFN attention study |
| Reproducible evals and benchmarks | Thesis (40 seeds, seven folds, correction for models tried, sealed holdout); TabPFN (five datasets, eight seeds, 40 settings); CI tests with a scripted fake model |
| Prototyping, debugging, evaluation design | Out-of-memory debugging and the shared-GPU setup at Himode; the evaluation design above |
| Work with highly technical users, communicate to all audiences | Himode weekly meetings and journals; Partille reports for the departments |
| Durable improvements over one-off fixes | Rules in code rather than prompts; the SGLang backend instead of reloading the model for every checkpoint |

Not covered: years as an engineer, startup or founder experience, customer-facing technical work, OpenAI's API
specifically.

## How the CV was tailored

One page, ordered Profile, Experience, Projects, Education, Skills, started from the If Generative AI Specialist CV
(2026-11-29):

- Profile: "both sides of the model" (RL training and serving, and a deployed agent application with an evaluation
  set that shows where it fails), then evaluation habits from research.
- Himode with three bullets, the training pipeline first: GRPO on top of SFT with a CatBoost baseline, vLLM and
  training on one GPU with the out-of-memory fixes, the SGLang backend and the journals.
- Assistant with four bullets: agents, rules in code, evaluation with the failure analysis from the README,
  operations and CI with a fake model.
- TabPFN as a study of model behaviour. NATO as one bullet (transformers on real sensor data, validated on held-out
  scenarios; added on Douglas's request). MCP server for tool design aimed at the model.
- Thesis cut to its evaluation design.
- Skills: "Agents and evaluation" and "Model training" rows first.
- Left out: live stock prices, forecasting, pricing case, password manager, drawing program, home cluster,
  tutoring, earlier jobs. The daily Claude Code line used in other CVs is also left out.

## Notes

- My wording, for Douglas to check:
  - Profile: "Experience on both sides of the model".
  - Assistant: "Traced why hybrid search did worse than embeddings alone (no Swedish stemming)". The README states
    the cause; check that Douglas traced it himself.

## Log

- 2026-11-29: created, CV built (one page)
- 2026-11-29: answer to the Additional Information field written
- 2026-11-29: NATO added as a one-bullet project (Douglas's request), CV rebuilt (one page)
- 2026-11-29: applied (sent via openai.com careers with CV and the Additional Information text in the folder (Stockholm))
