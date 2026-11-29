# Voi: AI Engineer

- Link: https://careers.voi.com/jobs/8556874-ai-engineer
- Location: Stockholm, hybrid, full-time
- Department: Research & Development
- Deadline: none given
- Contact:
- Language: the ad is in English

## Ad

The full ad is in `pdf_prints/AI Engineer - Voi Technology_2.pdf` (printed 2026-11-14). Summary:

- Voi's AI platform is used by close to 400 colleagues every day, and teams have built over 300 apps on the
  in-house app-building platform. The role builds and owns that platform in a small, senior team.
- Tasks: the app-building platform and the Claude stack, backend services and full-stack features, the next layer
  of AI infrastructure (agentic platforms, enterprise search, knowledge bases, knowledge graphs, open-weight model
  access), security, identity and access control, and build, buy or integrate decisions.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Strong experience building and running internal platforms, ideally AI platforms | Not met. They ask for an experienced engineer, and the CV shows projects and a summer position |
| Backend engineering, services at scale | Partly. The assistant's FastAPI service on Cloud Run with BigQuery, a daily job and Terraform. Not at scale |
| LLMs in production: agents, tool use, MCP, RAG, search, evaluation | The assistant (agents, tool use, RAG, hybrid search, evaluation) and the MCP server. Deployed, but a demo service |
| Full-stack ability and UX for non-engineers | Live stock price dashboard (React, Node.js). The assistant's web client |
| Identity, authentication and access control, or strong interest | Thin. The SQL agent's read-only limit, the rate limit and daily cap, and the password manager. No identity or permissions work |
| Builder mindset, turn ideas into working software | Profile and the four projects |
| Open-weight model access | Himode: Gemma and Qwen on vLLM, the SGLang backend |
| Claude stack | Skills row: Claude Code, used daily |
| Explain trade-offs to different audiences | Not on this CV. Himode reporting bullet was cut for space |

## How the CV was tailored

One page in English, built on the Predictable Hiring CV and turned toward platform and backend work:

- Order is Experience, Projects, Education.
- Profile says he builds LLM systems and the backend around them.
- Himode is told through open-weight models: running them with vLLM and the SGLang backend that swaps adapters.
- The assistant has four bullets: the agents, the backend, the guardrails enforced in code and the evaluation.
  The guardrail bullet is new and comes from the repository README (bounded SQL, grounded or refuse, six
  questions per minute per address and 50 per day).
- MCP server, the full-stack dashboard and the password manager follow in one bullet each.
- Skills have an "Open-weight models" row. Kubernetes comes from the home media server.
- Education is short: the thesis in one bullet without the return figures.
- Left out: the NATO challenge, forecasting, TabPFN, Whisper, the Himode datasets and reporting bullet.

## Cover letter

Drafted 2026-11-14 (`cover-letter.tex`, built to `Cover_Letter_Douglas_Fernstedt.pdf`, plain-text copy in
`cover-letter.txt`). It names the gaps against the ad in its own paragraph and says that Douglas has also applied
for the other Voi role.

## Open points

- This is a stretch. The ad asks for an experienced platform engineer. A cover letter would need to say so.
- "Will relocate to Stockholm" in the profile is my wording.
- The repository README says deploys through GitHub Actions have not run yet, so this CV does not mention CI/CD
  for the assistant.

## Log

- 2026-11-14: created
- 2026-11-14: one-page English CV tailored, not yet sent
- 2026-11-14: cover letter drafted, not yet sent
- 2026-11-14: applied (sent via Voi careers site with CV and cover letter)
