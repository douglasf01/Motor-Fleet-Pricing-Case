# Trollhättans Stad: AI-specialist (Kontoret för Digitalisering och IT, Utvecklingsenheten)

- Link: https://trollhattan.varbi.com/se/what:job/jobID:996658/ (Varbi, job ID 996658, published 2026-12-03)
- Reference number: **2026/475**
- Deadline: **2026-12-22**. Interviews may be held as applications come in
- Contact: Anders Ohlsson, Chef digital utveckling, 0520-497272
- Form: tillsvidareanställning, full time, start by agreement. A new role
- Place: Trollhättan. Douglas lives in Gothenburg: about 75 km, a commute by train
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/AI-specialist_1.pdf` (print from 2026-12-03, moved from `applications/`)

## Process notes

- First application to Trollhättans Stad, and the first to a municipality's IT unit. Partille kommun (four years) is
  the ad's merit "erfarenhet från arbete inom offentlig förvaltning".
- Header keeps "Göteborg". The profile ends "Flyttar till Trollhättan" (Douglas, 2026-12-03).
- Started from the Friday automation CV (Swedish, AI agents and the business's needs, sent 2026-11-30). Every entry
  was checked again against this ad.
- Personligt brev written 2026-12-03 at Douglas's request: `cover-letter.tex`, built to
  `Personligt_brev_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt` for a Varbi text field. "Hej Anders,"
  (the contact named in the ad). No date or subject line, as in the latest letters. Start in February 2027, as in the
  other letters (the ad says by agreement). It says plainly that the AI Act and the national guidelines have not been
  worked with in practice.
- 2026-12-03: "Den vardagen känner jag till." rejected (Douglas: no short sentences in Swedish). Joined to the
  sentence before. The other clipped sentences in the letter and on the CV were joined the same way.
- Letter, my wording for Douglas to check: "få AI att göra nytta i en kommuns vardag och inte bara i en demo", "Jag använder Claude Code dagligen i min egen utveckling", "Ansvarsfull användning är
  inbyggd i koden", "Det är samma avvägning mellan nytta, kostnad och säkerhet som ni beskriver i annonsen", "Det är
  det första jag vill sätta mig in i, eftersom de avgör vilka verktyg staden kan rekommendera".

## Ad (summary of the saved PDF)

A new role in the development unit of the city's digitalisation and IT office, working closely with the city's
administrations. Explore and apply AI in the city: test and evaluate tools such as ChatGPT, Copilot and Claude;
develop and demonstrate AI agents, automated workflows and applications with AI-supported development; turn ideas and
prototypes into solutions that make staff's work easier; act as a bridge between technology and the business; support
administrations and managers with introduction, new ways of working, benefits realisation and follow-up; raise the
organisation's own ability to use and build AI applications (training, information, guidance, workshops); lead and
carry out what is needed, with a large mandate; follow the field, test new features and recommend tools with regard to
benefit, cost, information security and responsible use.

Requirements: relevant higher education; very good understanding of generative AI and practical experience using
and applying AI tools; experience developing, testing and improving own digital solutions with AI support on one's
own; knowledge of relevant law such as the EU AI Act, and national guidelines for safe and responsible AI use. Merit:
work in public administration. Person: driven and solution-oriented, shares knowledge in a pedagogical way, finds new
places where AI creates value, several years leading change and business development, very good Swedish.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Relevant higher education | Masterexamen i matematisk statistik, statistisk inlärning och AI (January 2027); kandidatexamen i matematik |
| Very good understanding of generative AI, practical use of AI tools | The multi-agent assistant (RAG, agents with tools, Gemini via Vertex AI); fine-tuning Gemma and Qwen at Himode; MCP server; Claude Code daily. Generativ AI row |
| Test and evaluate tools such as ChatGPT, Copilot and Claude | Claude Code daily (profile, skills). The assistant evaluated on 32 labelled questions, the agent team against one agent. **ChatGPT and Copilot not claimed** |
| Own digital solutions built and improved with AI support | Profile: "Bygger AI-agenter och automatiserade flöden med AI-stödd utveckling". The assistant (deployed, web page), the MCP server |
| AI agents, automated workflows, applications | Multi-agent assistant; scheduled job twice per weekday; thesis run automatically every week; MCP tool for an AI assistant |
| Recommend tools by benefit, cost, information security, responsible use | Benefit against cost: the agent team against one agent (25 against 18 answered, at slightly higher cost and response time). Cost: each question logged with response time and cost, a daily cap. Security and responsible use: claims must cite a retrieved source or the system declines; the SQL agent can only read |
| Bridge between technology and the business, support implementation and follow-up | Partille: found out what colleagues needed, Power BI reports presented to the administrations and used in budgeting |
| Find where AI creates value | Partille: OCR invoice scanning evaluated to reduce manual sorting |
| Share knowledge pedagogically | Ideellt mattestöd (weekly one-to-one teaching); Himode presentation to the founder and weekly team meetings |
| Merit: public administration | Partille kommun, four years (profile and entry) |
| Knowledge of the EU AI Act and national guidelines | **Not covered.** Nothing on the CV, and nothing in the source material, shows it. See Notes |
| Several years leading change and business development | **Weak.** Partille reports adopted in budgeting is the nearest. Not claimed |
| Very good Swedish | Språk row |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser:

- Profile: AI agents and automated flows built with AI-supported development (the ad's "AI-stödd utveckling") up to a
  service others use, Claude Code daily, the four years in a municipality's finance office (accepted Deloitte wording), "Flyttar till Trollhättan".
- Himode in two bullets: the fine-tuning and the backtest, the presentation (including which ideas did not hold) and
  the weekly meetings.
- Partille in three bullets, with the Power BI reports first (bridge to the administrations), then the OCR evaluation
  (AI opportunity in a municipality), then payments and accounting.
- Ideellt mattestöd for teaching. "Ger ideell ..." changed to "Ger enskild ..." in this copy, since the title already
  says "Ideellt".
- The assistant in four bullets: agents and the web page; source rule and read-only SQL (responsible use and
  security); evaluation with the one-agent comparison (benefit against cost); Cloud Run, logging and the daily cap.
- MCP server: a tool for an AI assistant. NATO in one plain bullet with the standing (the NATO rule).
- MSc: the thesis as a system that runs every week. BSc with the thesis grade.
- Skills: Generativ AI first with Claude Code, then development, cloud, Microsoft (Power BI, Excel), languages.

Left out: TabPFN, forecasting, pricing case, statistics coursework, live stock prices, password manager (information
security, but the assistant shows the security points that matter for AI), drawing program, home cluster, earlier
jobs. GPU and model-training detail at Himode.

## Notes

- Facts checked 2026-12-03 in the assistant's README (commit f020ebb): "Grounded or refuse" and "Bounded SQL" (a single
  read-only SELECT on one view), the answers table (25 and 6 of 7 for the team, 18 for one agent, $0.064 against
  $0.058 and 3.4 s against 2.7 s for 32 questions), the daily cap of 50 questions, one log line per question.
- **AI Act and national guidelines** are a stated requirement. Before an interview Douglas should read up on the AI Act
  (risk-based rules, banned uses, transparency duties, the duty to build AI literacy among staff) and on the Swedish
  guidance for generative AI in public administration (DIGG and IMY). Nothing is claimed on the CV.
- **ChatGPT and Copilot.** The ad names them. If Douglas uses them, add them to the Generativ AI row.
- My wording, for Douglas to check:
  - Profile: "Bygger AI-agenter och automatiserade flöden med AI-stödd utveckling, från första idé och test till en
    tjänst i drift som andra kan använda".
  - Assistant: "Varje påstående måste hänvisa till en hämtad källa, annars avstår systemet från att svara", "Agenten
    som skriver SQL kan bara läsa", "En ensam agent besvarade 18 av 25, till något lägre kostnad och svarstid",
    "Antalet frågor per dag har ett tak".

## Log

- 2026-12-03: created, CV built (one page), no cover letter yet
- 2026-12-03: "Flyttar till Trollhättan" added to the profile (Douglas), CV rebuilt
- 2026-12-03: personligt brev written and built (one page), plain text copy alongside
- 2026-12-03: short sentences joined in the letter and the CV (Douglas), both rebuilt
- 2026-12-03: applied (sent via Varbi (ref 2026/475) with CV and personligt brev)
