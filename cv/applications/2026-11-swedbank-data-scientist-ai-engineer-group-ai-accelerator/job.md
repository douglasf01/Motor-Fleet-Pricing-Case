# Swedbank: Data Scientist/AI Engineer, Group AI Accelerator

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31750817 (Platsbanken, ad id 31750817)
- Apply through: https://jobs.swedbank.com/jobs/28606-data-scientist-ai-engineer-to-swedbank-s-group-ai-accelerator/applications/new?promotion=19888-arbetsformedlingen
- Reference: tt-swedbank-28606-19888
- Location: Stockholm Region (Sundbyberg) or Umeå, hybrid. Two temporary positions until year-end 2027/2028
- Deadline: 2026-12-01. Selection may start before the deadline
- Contact: recruiting manager Nanna Nenzén Filipovic
- Language: the ad is in English, so the CV is in English

## Process notes

- Checked against the tracker on 2026-11-24: no earlier Swedbank application.
- The form asks for a CV (required), additional files and a cover letter (both optional), and three
  free-text questions. The answers are in the `form-answer-*.txt` files.
- Form fields: work permit Yes (Swedish citizen). Location: Stockholm Region, since the other CVs say
  "Will relocate to Stockholm". Never worked at Swedbank.
- A background check and a drug test may be part of the process.

## Ad

Both prints are in `pdf_prints/` (2026-11-24): the Platsbanken ad and the application form. Summary:

- Research, develop and implement AI applications across the bank with LLMs, vector databases and document
  intelligence. Evaluation methods for transparent, high-quality solutions.
- Spread AI knowledge in the bank (knowledge sessions, guides). Work with stakeholders so solutions are adopted.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| A practising data scientist today | **Not met.** Student until January 2027. Himode summer 2026 is the nearest |
| Python for generative AI development | The RAG assistant, the MCP server, Himode |
| Azure AI Foundry/OpenAI (advantage) | **Not met.** Gemini through Vertex AI on Google Cloud. Said in the Azure answer |
| RAG (expected) | The RAG assistant, bullets 1 and 2 |
| Agentic AI frameworks (strong plus) | LangGraph supervisor, specialists and judge. MCP server |
| Prompt design for accurate, relevant outputs | Skills row. Prompts per agent, structured output for routing |
| Generative AI evaluation methods (merit) | Evaluation bullet: 32 labelled questions, deploy gate on retrieval quality. Evaluation skills row |
| Vector databases | **Partly.** Embeddings and hybrid search, but the indexes are files in memory, not a vector database |
| Document intelligence, OCR, RegEx | Report PDFs split into passages. OCR at Partille. Regular expressions in the skills row (citation check) |
| AI-powered coding assistants (plus) | Profile, skills row (Claude Code daily) |
| Docker, CI/CD (plus) | Skills row, GitHub Actions deploy with tests and an evaluation gate |
| Cloud security, identity management (beneficial) | Least-privilege service accounts and keyless deploys (bullet 5, IAM in skills) |
| Communication, knowledge sharing, stakeholders | Himode weekly presentations, Partille Power BI reports for the departments |
| Bachelor's or higher in CS, data science, AI or similar | MSc mathematical statistics (statistical learning and AI), BSc mathematics |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills. Started from the SEB AI engineer version:

- Profile: generative AI end to end (RAG with citations, prompts and evaluation, fine-tuned models on GPUs),
  daily use of AI coding assistants.
- The RAG assistant has five bullets: agents, document intelligence and retrieval, rules in code, evaluation
  with the deploy gate, delivery with identity management.
- Himode has three bullets: fine-tuning, the SGLang backend, documenting and presenting.
- One bullet each for the MCP server (tools for agents) and NATO (PyTorch and validation beyond LLMs).
- Skills put Generative AI and Evaluation first, with prompt design, regular expressions, IAM and AI coding assistants.
- Left out: live stock prices, password manager, home cluster, TabPFN, forecasting, tutoring, earlier jobs.

## Notes

- RAG facts checked 2026-11-24 in the repository (commit f020ebb): README, `disclosures/agents/`
  (structured output in the supervisor, citation regex in `base.py`), `.github/workflows/deploy.yml`
  (retrieval evaluation gate) and `infra/*.tf` (service accounts, workload identity, budget alert).
- My wording, for Douglas to check:
  - Azure answer: "moving to Azure OpenAI is mainly a change of model provider" (the repo's `llm.py` says
    adding a provider is one more branch).
  - Agentic answer: "The parts I learned most from were the ones outside the prompt".
- Cover letter written 2026-11-24 (cover-letter.tex, Cover_Letter_Douglas_Fernstedt.pdf, cover-letter.txt).
  Addressed to the recruitment team (not the recruiting manager by name). My wording, for Douglas to check:
  - "That taught me that a tool only creates value once the people it is built for start using it."
  - "can start in February 2027", as in the other letters.

## Log

- 2026-11-24: created, CV built, form answers written
- 2026-11-24: cover letter written and built (one page)
- 2026-11-24: applied (sent via jobs.swedbank.com with CV, cover letter and the three form answers in the folder (end-to-end, agentic frameworks, cloud/Azure))
