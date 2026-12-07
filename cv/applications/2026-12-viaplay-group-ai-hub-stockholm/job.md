# Viaplay Group: AI hub in Stockholm ("Build the AI that runs the Nordics' biggest entertainment group")

- Link: https://careers.viaplaygroup.com/jobs/8077714-build-the-ai-that-runs-the-nordics-biggest-entertainment-group
- Apply: through Viaplay Group's careers site with the CV, plus LinkedIn or GitHub. **No applications by e-mail**
  (questions about the role are welcome)
- Deadline: not stated
- Contact: not stated
- Place: Stockholm. Douglas lives in Gothenburg; the profile ends "Relocating to Stockholm"
- Title: none beyond the headline. The ad describes an AI hub being built and "the people who will actually build it",
  so probably several hires. No seniority stated
- Language: the ad is in English and asks for clear English, so the CV is in English
- Ad saved as `pdf_prints/Build the AI that runs the Nordics’ biggest entertainment group - Viaplay Group_1.pdf` (print
  from 2026-12-05, moved from `applications/`)

## Process notes

- First application to Viaplay Group (checked against the tracker and the whole `res/` folder on 2026-12-05).
- **"Don't send us a cover letter about AI. Tell us what you've built – and what you'd build here."** No classic cover
  letter. If the form has a free-text field, the text should be short: two or three things built (with numbers) and one
  concrete idea for Viaplay. The idea must be one Douglas stands behind.
- Form questions answered 2026-12-05 at Douglas's request, short, as plain text: `form-answer-interest.txt` ("What
  made you interested in the position here at Viaplay?") and `form-answer-experience.txt` ("What experience would you
  bring that you think is relevant for the team? (2-5 sentences)", two sentences after Douglas asked twice to shorten it). The interest answer builds on the
  ad's way of working and on search and recommendations; it does not claim an interest in sport or in Viaplay as a
  viewer. My wording, for Douglas to check: "real users are what I want next", "measured it before trusting it".
- Short cover letter at Douglas's request (2026-12-05), plain text only: `cover-letter.txt`. "Dear hiring team,", no
  date or subject. Follows the ad's "tell us what you've built – and what you'd build here": the assistant with the
  measured comparison, Himode (fine-tuning, SGLang), then one idea: an assistant for the rights and content teams that
  answers from contracts and rights data with the clause cited, or refuses (chosen by Douglas on 2026-12-05 over a
  vaguer idea on content search), start in February 2027. The rights example ("which series can we show in Norway in
  March?") assumes rights managed per country and period, normal for streaming but not known for Viaplay.
- The ad speaks to people from startups ("real AI work, limited budget, no safety net"). Himode is the startup; the
  CV says "summer position at a startup" without overstating it.

## Ad (summary of the saved PDF)

Viaplay Group (streaming, sport, film, series, radio and TV) is building an AI hub in Stockholm to make
recommendations, search, onboarding and internal workflows smarter with AI.

What you'll do: ship AI into the product (discovery, personalisation, search, "the experiences that turn a browse into a
play"); use sport and non-sport content at scale; automate the repetitive, wire up agents and tools, and make teams
faster; prototype in days, prove it with real users, scale what works and kill what doesn't.

Who they want ("what you've built, not the boxes you tick"): has shipped real AI (agents, models, tools) that solved an
actual problem, not a demo; moves fast and thinks in outcomes; finds the highest-leverage fix in messy systems;
challenges assumptions, including their own; brings people along when things are undefined; communicates clearly in
English and makes "technically possible" understandable to the business; hands-on experience building AI agents for
real business problems, or a background in software, product or digital transformation.

How they work: substance over process, speed. Benefits: 30 days paid vacation, pension and insurance, parental leave
top-up, wellness allowance, learning culture, unlimited Viaplay.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Shipped real AI (agents, models, tools) that solved a problem, not a demo | The assistant: built and shipped, live demo, measured. MCP server: a tool for LLM agents. Himode: fine-tuned models and GPU tooling the team used. Thesis: runs weekly in paper trading. **Honest limit:** the assistant has a public demo, not paying users |
| Agents for real business problems | The assistant: supervisor, specialist agents with search and SQL tools, judge agent. MCP server |
| Search | The assistant's search: BM25 and multilingual E5 over 3,045 press releases and 682 report PDFs, each mode measured |
| Discovery, personalisation, recommendations | BSc thesis: matrix completion on the Netflix dataset (missing ratings, the problem behind collaborative filtering). **Weak:** no recommender in production |
| Prove it, scale what works, kill what doesn't | Profile ("measuring first and dropping what fails"); the assistant's agent team against one agent and the search modes measured; Himode: negative results documented, presented which ideas held up |
| Challenge assumptions, including your own | Search modes measured instead of assumed; Himode presentation of what did not hold up |
| Messy systems, highest-leverage fix | Himode GPU tooling: SGLang adapter swapping instead of a reload per checkpoint, out-of-memory failures fixed at their cause |
| Automate the repetitive, make teams faster | Himode GPU tooling for the team; Partille OCR evaluation to reduce manual sorting |
| Speed, prototype in days | Not stated as such. The projects show breadth over 2026; nothing about days claimed |
| Bring people with you | **Weak.** Himode presentation to the founder; team course projects not on this CV |
| Clear English, explain to the business | Languages row; Himode presentation |
| Software background | Engineering row: Python, SQL, TypeScript, CI with 58 tests, Docker, Cloud Run, BigQuery, Terraform |
| Add LinkedIn or GitHub | Both in the header; GitHub links on each project |
| NATO rule | NATO in one bullet (standing and the system) |

## How the CV was tailored

One page in English, ordered Profile, Projects, Experience, Education, Skills (projects first, since the ad asks for
"what you've built"):

- Profile: shipped AI that runs (the assistant, Himode models, the thesis in paper trading), measuring first and
  dropping what fails, Claude Code daily, "Relocating to Stockholm".
- The assistant in three bullets: shipped with agents; search over the corpus with each mode measured; the agent team
  against one agent with latency, logging and tests.
- MCP server in one bullet. NATO in one bullet with the fusion system.
- Himode in four bullets: data and models; backtest and documentation; GPU tooling (both inference engines); the
  presentation.
- Partille in one bullet: Power BI and the OCR evaluation (automation), no payments.
- MSc: the thesis as a system taken to weekly paper trading; the ML courses. BSc: the Netflix matrix completion thesis,
  tied to recommendations.
- Skills: AI engineering, search and recommendations, machine learning, engineering, languages.

Left out: pricing case, forecasting, TabPFN, applied ML coursework, live stock prices, password manager, drawing
program, home cluster, tutoring, earlier jobs, thesis results.

## Notes

- Facts checked 2026-12-05: the assistant against its README (commit f020ebb): 3,045 press releases and 682 report
  PDFs, the retrieval table (17 press questions, top 8: embeddings 1.00, keyword and hybrid 0.82), the limit "hybrid
  search is worse than embeddings alone on press releases, because the keyword ranking has no Swedish stemming or stop
  words", 25 of 25 against 18 of 25, 3.4 s against 2.7 s, the JSON log feeding a dashboard of volume, latency and cost,
  `ScriptedModel` in the tests. 58 tests from `entries/projects/disclosure-rag.tex`. Himode SGLang from the master entry
  (added as a second engine next to vLLM). NATO fusion and AUC 0.92 from `entries/projects/nato-cuas.tex`. Netflix
  dataset and tenfold from `entries/education/bsc.tex`. 40 seeds and weekly paper trading from `msc-thesis.tex`.
- **Be ready to say:** the shipped assistant still uses hybrid search by default (`retrieve.py`), although embeddings
  alone measured better on press releases. The CV only claims the measurement and the cause, not a fix.
- "The problem behind collaborative-filtering recommendations" is general knowledge about matrix completion, not a
  claim that the thesis built a recommender.
- Ideas for "what you'd build here", not on the CV and only if Douglas agrees: search over the content library that
  understands Swedish (the stemming lesson carries over), measured offline before users see it; an agent over
  internal data for editors or sport rights teams; recommendations evaluated against a simple popularity baseline
  before anything more complex.
- My wording, for Douglas to check: "Experience shipping AI that runs", "Used to measuring first and dropping what
  fails, own ideas included", "Measured each search mode instead of assuming", "the problem behind
  collaborative-filtering recommendations".

## Log

- 2026-12-05: created, CV built (one page)
- 2026-12-05: form answers written (interest, experience)
- 2026-12-05: experience answer cut to two sentences (Douglas)
- 2026-12-05: short cover letter written (plain text only)
- 2026-12-05: cover letter idea replaced with the rights and content assistant (Douglas)
