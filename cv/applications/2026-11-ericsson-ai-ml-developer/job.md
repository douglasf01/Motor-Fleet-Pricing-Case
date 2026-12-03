# Ericsson: AI/ML Developer, test management and system verification (Stockholm)

- Link: not recorded. Requisition ID **790679** on Ericsson's careers site, posted 2026-11-29
- Location: Stockholm, Sweden
- Deadline: not stated
- Contact: not stated
- Language: the ad is in English, so the CV is in English
- Ad: pasted by Douglas into the chat on 2026-11-30, saved below (there is no PDF print)

## Process notes

- Eighth Ericsson application. Closest earlier ones: `2026-11-ericsson-junior-ai-developer-isac-ottawa` (AI for system
  verification, works with test managers; applied 2026-11-12) and the draft `2026-11-ericsson-ai-in-ran-system-developer`
  (Stockholm, Network RAN). Their CVs were written before the 2026-11-15 voice rule ("Builds ..."), so the wording was
  not copied.
- Header keeps "Gothenburg, Sweden" and the profile ends "Relocating to Stockholm" (Douglas's wording, 2026-11-30).
- Cover letter written 2026-11-30 at Douglas's request (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt`). Same format as the Network Digital Twins
  letter: no date, subject or Req ID lines. Start in February 2027 as in the earlier Ericsson letters.

## Ad (as pasted)

> **About this opportunity:** The world is changing, and so are we. As AI and data-driven development transform
> software development and testing, Ericsson is exploring new ways to make test management and system verification
> more efficient, effective, and scalable.
>
> You will join a team of senior test managers shaping Network RAN test strategies, improving product quality, and
> collaborating across organizational boundaries. As an AI/ML Developer, you will help bridge test-management expertise
> and AI adoption. Working closely with experienced test managers and other stakeholders, you will identify
> opportunities, develop proof-of-concepts, and turn promising ideas into practical solutions.
>
> This role offers the opportunity to apply your AI/ML and programming skills to real engineering challenges while
> developing your knowledge of Ericsson's test-management domain, Network RAN products, and AI/ML environments.
>
> **What you will do:**
> - Develop and evaluate AI/ML solutions that address challenges in test management and system verification.
> - Convert test-management knowledge and processes into structured, AI-ready data and knowledge assets.
> - Build proof-of-concepts and help scale successful solutions for broader organizational use.
> - Collaborate across organizational boundaries with test, automation, development, and systems teams.
> - Communicate technical concepts and results clearly to both technical and non-technical stakeholders.
>
> **The skills you bring:**
> - University degree in computer science, software engineering, data science, artificial intelligence, electrical
>   engineering, or a related field—or equivalent knowledge.
> - Solid understanding of machine-learning fundamentals, including supervised and unsupervised learning and model
>   evaluation.
> - Proven experience developing and implementing AI/ML solutions.
> - Programming experience in Python, C++, Java, or a similar language.
> - Understanding of software-development practices and data handling.
> - Good collaboration and communication skills.
> - An initiative-driven and structured approach to problem-solving.
> - Ability to work independently while engaging effectively with subject-matter experts and stakeholders.
>
> **Additional experience that is an advantage:**
> - Experience applying AI/ML to software testing, test management, automation, or engineering processes.
> - Experience developing solutions that have been adopted or scaled within an organization.
> - Knowledge of Ericsson products, Network RAN, or system verification.
> - Completed AI/ML projects within Ericsson or another large technology organization.
>
> Primary country and city: Sweden (SE) || Stockholm. Req ID: 790679

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Degree in CS, data science, AI or related | MSc Mathematical Statistics, specialisation in Statistical Learning and AI (January 2027), BSc Mathematics |
| ML fundamentals: supervised learning, model evaluation | CatBoost classifiers and language models at Himode; NATO transformer models (AUC 0.92) validated leave-one-scenario-out; TabPFN study over 40 settings; thesis with 40 seeds, walk-forward folds and a sealed holdout; MSc courses |
| ML fundamentals: unsupervised learning | Weak. Only the BSc thesis (low-rank matrix completion) comes close; not labelled as unsupervised on the CV |
| Proven experience developing and implementing AI/ML solutions | Himode, the deployed assistant, NATO, the thesis now running weekly in paper trading |
| Python, C++, Java | Programming row. Python throughout; C++ (password manager) and Java (drawing program) are not shown as projects |
| Software-development practices and data handling | The assistant: 58 tests in CI against a fake model; Himode datasets with SQL; Engineering row |
| Convert knowledge and processes into structured, AI-ready data | The assistant's ingestion: press releases, report PDFs and insider trades into page-cited passages with metadata, search indexes and a SQL table (profile and first bullet) |
| Proof-of-concepts, then scale | Himode (several model types on the same events, reported which held up); the assistant from prototype to a deployed service |
| Collaboration and communication, technical and non-technical | Himode: findings presented to the founder (a C-suite executive at Plejd) and weekly team meetings; Partille reports used by the departments; profile line on non-specialists |
| Initiative, structured problem solving | Documented experiments, out-of-memory failures traced, NATO challenge |
| Work independently with subject-matter experts | Partille: "Turned needs in the finance office into tools" |
| Plus: AI/ML applied to testing, automation or engineering processes | Partly: testing practices for an AI system (labelled evaluation set, fake-model tests in CI); OCR test to automate invoice sorting. No AI for software testing |
| Plus: solutions adopted within an organisation | Power BI reports used by the departments in budget planning; the thesis strategy running weekly with Himode |
| Plus: Ericsson products, Network RAN, system verification | Not covered |
| Plus: AI/ML projects in a large technology organisation | Not covered (NATO NCIA is a challenge, not work inside the organisation) |

## How the CV was tailored

One page, ordered Profile, Experience, Projects, Education, Skills:

- Profile: proof of concept to a tested system in use, the assistant framed as turning documents into structured,
  cited knowledge (the ad's "AI-ready data and knowledge assets"), models evaluated on held-out data, fine-tuning,
  the line on non-specialists, "Relocating to Stockholm".
- Himode: the datasets and the two kinds of model, then evaluation, documentation and the out-of-memory tracing,
  then the presentation to the founder and the weekly meetings.
- Partille in one bullet: needs turned into tools that the departments adopted.
- The assistant in three bullets: ingestion into structured knowledge, agents and the refusal rule, evaluation and
  the tests in CI.
- NATO in the technical version (two bullets) for model evaluation on held-out scenarios and radio sensor data.
  TabPFN in one bullet for ML fundamentals and evaluation over seeds and datasets.
- MSc: thesis framed by its validation; courses in statistical learning and ML. BSc with the thesis grade.
- Skills: Python, C++ and Java first, as the ad lists them.

Left out: MCP server, live stock prices, forecasting, pricing case, statistics coursework, password manager, drawing
program, home cluster, tutoring, earlier jobs. Payments and accounting at Partille.

## Notes

- Facts checked 2026-11-30: the assistant's README (25 of 25, 6 of 7, 18 of 25; pytest needs no network or model) and
  `pytest --collect-only` (58 tests); TabPFN README (five OpenML datasets, eight seeds, all 40 combinations lower with
  the restricted context).
- My wording, for Douglas to check: the profile ("turns company documents into searchable, cited knowledge", "Used to
  turning what non-specialists need into working tools") and Partille ("Turned needs in the finance office into
  tools", from the Ottawa CV).
- Letter, my wording for Douglas to check: "That is the part of my latest project I spent the most care on", "Most
  of my work has started as a proof of concept", and "I would learn the domain from your test managers before
  suggesting what to automate". Facts: passages keep company, publication date and page (`disclosures/index.py`,
  class `Chunk`); trap questions and the 25/18 figures from the README; 58 tests collected.
- Interview prep: the ad's own words are "AI-ready data" from test-management processes. The ingestion and evaluation
  design of the assistant (metadata, page citations, labelled questions, refusal when unsupported) is the story to tell.

## Log

- 2026-11-30: created, CV built (one page), no cover letter yet
- 2026-11-30: cover letter written and built (one page)
- 2026-11-30: applied (sent via Ericsson careers site (Req ID 790679) with CV and cover letter)
