# Grasp: AI Engineer

- Link: not recorded. Douglas pasted the ad text into the chat on 2026-11-13.
- Location: Stockholm, in-person work model
- Deadline: none given
- Contact: none given
- Language: the ad is in English, so the CV and the letter are in English.

## Process notes

- Grasp is an agentic AI platform for finance that automates company and
  market research workflows. The ad says it is used by 250 finance
  institutions, including the four large audit firms, and is growing 4x per
  year.
- **Hiring at varying levels of seniority.** No years of experience are
  stated.
- Unlimited spend on Claude Code, Codex or Cursor, and they expect it to be
  used fully.
- This is the closest match of all the applications so far: the product is
  company research with LLM agents, which is what the disclosure project is.

## Ad

Text as pasted by Douglas on 2026-11-13, shortened where marked.

> **Role**
>
> As an AI Engineer at Grasp, you will develop and ship cutting-edge AI
> solutions and iterate them based on feedback from our users. We are
> currently hiring for varying levels of seniority [...]
>
> The role is based in Stockholm, Sweden. We use an in-person work model. We
> offer unlimited Claude Code/Codex/Cursor spend and expect you to use this
> to the fullest extent.
>
> Your responsibilities will include:
>
> - Product Iteration: Build novel AI-native workflows end-to-end, including
>   training use-case specific AI models, creating agentic workflows and
>   developing inference and data retrieval pipelines.
> - Performance: Architect and implement high performance systems that
>   operate efficiently at scale - minimizing latency and maximizing
>   throughput across millions of data points.
> - Stability: Deeply understand customer needs and identify product
>   improvements, evaluating and improving our systems over time.
> - Large Scale Data Processing: Work with a variety of large, unstructured,
>   data sources to develop our product, including Grasp's proprietary
>   private company datasets and licensed data.
> - Evaluation: Design and implement analytics-driven evaluation systems that
>   enable product growth.
>
> **Skills and requirements**
>
> - Have a strong track-record of building AI/ML-based systems or products.
> - Have experience in building with LLMs - both using existing models and
>   training/fine-tuning custom models.
> - Have experience building agentic systems with for example retrieval, tool
>   use, and structured outputs.
> - Be comfortable working with AI coding tools such as Claude Code, Cursor,
>   or Codex.
>
> Additionally, we think you will thrive in this role if you: are excited
> about building the future of AI systems in knowledge work, like to move
> fast, are a self-starter, have excellent problem-solving and analytical
> skills.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Track record of building AI/ML systems or products | The deployed assistant, the Himode pipeline, the thesis system. A short record: one summer and own projects |
| LLMs, both existing models and fine-tuning custom models | Gemini in the assistant. Gemma and Qwen fine-tuned at Himode (SFT, GRPO, LoRA) |
| Agentic systems with retrieval, tool use and structured outputs | The assistant: hybrid retrieval, agents calling search and SQL tools in a loop, the supervisor's plan as a structured output. All three checked in the code. MCP server |
| AI coding tools such as Claude Code | "AI coding tools" skills row and the letter |
| Evaluation systems | 32 labelled questions: answers, refusals, latency, cost |
| Latency and throughput at scale | Partly. Latency and cost are measured, but the corpus is thousands of documents, not millions |
| Large unstructured data sources | Partly. Press releases, report PDFs and insider trades, at small scale |
| Finance domain | Thesis, Himode, Partille, and the assistant's subject |

Not covered: systems at the scale of millions of data points, and work with
paying customers.

## How the CV was tailored

One page in English. Differences from the Nordnet version:

- **Section order changed:** Experience and Projects come before Education,
  because the ad asks for a track record and says nothing about degrees.
- Profile leads with LLM systems for finance and names retrieval, tool use
  and structured outputs, the ad's own three words.
- The assistant is retitled "Multi-Agent Company Research Assistant", which
  is what Grasp's product does. Four bullets: agents with tools and
  structured outputs, retrieval, evaluation with latency and cost,
  reliability and production. The corpus size is stated.
- Himode's first bullet opens with "Trained custom language models for a
  finance task".
- Partille is worded as automating manual finance work.
- Skills: "LLMs and agents" first, then "Model training", and a row for AI
  coding tools.

## Evaluation figures

The CV uses the figures in the project README, measured 2026-11-12: all 25
answerable questions answered, 6 of 7 unanswerable ones refused, 3.4 seconds
mean latency, USD 0.064 for 32 questions. Earlier CVs say "24 of the 25
answerable ones". The README now says 25 of 25, so the earlier CVs understate
the result. They were not changed, since most are already sent.

## Open points

- The letter says Douglas would move to Stockholm to work in person and can
  start in February 2027.
- The letter offers to show the system in an interview.
- "Claude Code, used daily" is on the CV.

## Log

- 2026-11-13: created from the pasted ad text
- 2026-11-13: one-page English CV and cover letter drafted, not yet sent
- 2026-11-14: applied (sent via Grasp career site with CV, cover letter and form answers)
