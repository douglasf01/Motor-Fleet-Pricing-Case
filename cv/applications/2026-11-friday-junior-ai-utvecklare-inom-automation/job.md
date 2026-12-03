# Friday: Junior AI-utvecklare inom automation (client unnamed, Stockholm)

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31796092 (Platsbanken, Annons-Id 31796092)
- Apply: https://pnty-apply.ponty-system.se/friday?id=5491&pnty_src=platsbanken (no applications by email)
- Deadline: **2026-12-30**, but "löpande urval" and the ad can close before then
- Contact: Moa Thegström (recruiter), moa.thegstrom@friday.se
- Employer: Friday Väst AB. Workplace given as Friday Öst AB, Skeppsbron 38, Stockholm; the work is at the client
- Form: consulting assignment of about 6 months, employed by Friday. Full time, fixed monthly salary, start by agreement
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/Junior AI-utvecklare inom automation - Friday Väst AB - Platsbanken_1.pdf` (print from
  2026-11-30, moved from `applications/`)

## Process notes

- Fourth Friday application. `2026-11-friday-data-engineer-utvecklare-datamodellering` was sent on 2026-11-25 (with
  a cover letter); `2026-11-friday-ai-engineer` and `2026-11-friday-data-engineer-ai-ml` are drafts. Different
  recruiters each time. `2026-11-friday-ai-engineer` is the closest: also Stockholm, also AI agents on Microsoft
  technology for a client's staff. It may even be the same client.
- No cover letter asked for. `cover-letter.tex` from the Swedish template was removed. Douglas wrote one for the
  datamodellering ad, so ask if he wants one here.
- No security vetting or citizenship requirement in this ad, so "Svensk medborgare" is not in the profile.
- Start is by agreement. The degree is finished in January 2027.
- Header keeps "Göteborg". The profile ends "Flyttar till Stockholm" (Douglas's wording, 2026-11-30).

## Ad (summary of the saved PDF)

A junior AI developer for a client that already uses AI actively. Part of a team for digital development and
automation of internal processes. Main focus: AI agents and automated workflows, mainly in Microsoft Copilot Studio
and Power Automate. Understand the business's needs and find what to improve; simple automations and more complex
solutions, from finding a problem and testing an idea to a finished, implemented solution. Room to be creative and
try new technology. Solutions used by many employees.

Tasks: AI agents in Copilot Studio; workflows in Power Automate; find processes that AI and automation can simplify;
work with the business to turn needs into user-friendly solutions; test, evaluate and improve solutions; drive ideas
from concept to finished solution.

Requirements: post-secondary education in IT, systems science or similar, or the same knowledge from own projects;
basic experience of Copilot Studio, Power Automate "eller liknande verktyg"; strong interest in AI and automation;
understands different needs and turns them into practical solutions; likes technical problem solving and own ideas.
"Har du exempelvis byggt egna AI-agenter, automatiserat arbetsflöden eller experimenterat med liknande lösningar är
det särskilt intressant." Curious, creative, takes initiative, own drive.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Post-secondary education in IT, systems science or similar, or own projects | MSc mathematical statistics, statistical learning and AI (January 2027), BSc mathematics. Own projects |
| Copilot Studio, Power Automate or similar tools | **Not the Microsoft tools.** Similar: AI agents in LangGraph with tool calls, an MCP tool for an AI assistant, scheduled jobs, Claude Code daily. Power BI and Excel are on the Microsoft row |
| Own AI agents, automated workflows (especially interesting) | The multi-agent assistant; its scheduled data job twice per weekday; the thesis system that runs automatically every week; the MCP server |
| Find processes to simplify with AI and automation | Partille: invoice scanning (OCR) tested to reduce manual sorting |
| Understand needs, turn them into practical, user-friendly solutions | Partille: "Tog reda på vad kollegorna behövde" and the Power BI reports used in budget planning. The assistant's web page |
| Test, evaluate, improve | The assistant evaluated on 32 questions with answers; MCP tests offline. Himode: out-of-memory runs fixed |
| Idea to finished solution | Profile. Thesis "från idé till ett system som körs automatiskt varje vecka". The assistant built and deployed |
| Technical problem solving, own ideas, curious, initiative | Own projects, NATO challenge (the README rule), the GPU memory debugging |
| Solutions used by many employees, communication | Power BI reports for the departments; presentation to the Himode founder |
| Swedish and English | Språk row (not asked for, but the client is Swedish) |

Not covered: Copilot Studio, Power Automate, Power Apps, the Microsoft cloud. None are claimed. The Volvo notes
(2026-11-17) say Douglas has not used Power Automate, Power Apps or RPA tools.

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser, from the `2026-11-friday-ai-engineer`
draft with the weight moved from generative AI engineering to agents, automation and the business's needs:

- Profile: AI agents and automated flows in Python from idea and test to a service others use; the finance office
  in the wording accepted for Deloitte; "Flyttar till Stockholm".
- Himode: the fine-tuning pipeline and the GPU memory fix in one bullet, then the presentation to the founder and
  the documentation. H100, vLLM and MLflow are left out (not asked for).
- Partille in two bullets: the needs and the Power BI reports first, then the invoice scanning and payments.
- The assistant in four plain bullets: agents and tools, the scheduled job and the web page, sources and
  evaluation, the service and its logs. Search internals (hybrid search, embeddings) are left out.
- MCP server as a tool for an AI assistant. NATO in the plain one-bullet version from the Deloitte CV.
- MSc: the thesis as an idea taken to a weekly automated system. BSc with the thesis grade.
- Skills: "AI och automation" first, a "Microsoft" row with only what has been used (Power BI, Excel).

Left out: TabPFN, forecasting, pricing case, statistics coursework, live stock prices, password manager, drawing
program, home cluster, tutoring, earlier jobs. Nothing in the ad asks for them.

## Notes

- Facts checked 2026-11-30 in the assistant's README (commit f020ebb): data collected twice per weekday, a web page
  served by the API, 25 of 25 answerable questions answered and 6 of 7 refused, a log of volume, latency and cost.
- My wording, for Douglas to check:
  - Profile: "Bygger AI-agenter och automatiserade flöden i Python, från första idé och test till en tjänst i drift
    som andra kan använda".
  - Profile: "Fyra års arbete med utbetalningar, Power BI-rapporter och automatisk fakturaskanning" (the scanning
    was evaluated, not run in production).
  - Assistant: "Användarna ställer frågor via en enkel webbsida".
- An interviewer will ask about Copilot Studio and Power Automate. The honest answer: not used yet, but the same
  ideas (an agent that calls tools, a scheduled flow that fetches, cleans and loads data) built in Python.

## Log

- 2026-11-30: created, CV built (one page), no cover letter (not asked for)
- 2026-11-30: applied (sent via Friday's Ponty link with the CV)
