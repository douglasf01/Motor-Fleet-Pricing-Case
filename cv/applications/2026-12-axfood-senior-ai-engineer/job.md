# Axfood IT (via Ants): Senior AI Engineer, Data & AI-center (Stockholm)

- Link: https://jobb.ants.se/jobs/7172431-senior-ai-engineer-till-axfood-it
- Apply: through Ants' page (Teamtailor). A CV or a well-filled LinkedIn profile, plus the questions in the form.
  Personligt brev not required
- Deadline: not stated in the saved print. **Applications are handled as they come in and the role can be filled
  before the deadline**
- Contact: benjamin.karlsson@ants.se (Ants, the recruiter). No applications by e-mail
- Employer: Axfood IT (about 350 people), the new Data & AI-center. Several positions, open to different seniority
  levels
- Place: Stockholm. Douglas lives in Gothenburg; the profile ends "Flyttar till Stockholm" (as in the FMV and Friday
  AI Engineer CVs)
- Process: tests, interviews, background check and ID check
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/Senior AI Engineer till Axfood IT - Ants_1.pdf` (print from 2026-12-05, moved from
  `applications/`)

## Process notes

- First application to Axfood or Ants (checked against the tracker 2026-12-05).
- **The title says Senior and the ad asks for "minst ett par års erfarenhet" in data science or ML.** Douglas has one
  summer position plus projects and the thesis. The ad says they hire several people at different seniority levels
  and adapt the role to them, so it is worth applying, but the CV does not claim years of experience.
- A personligt brev is not required, but a short one was written at Douglas's request (2026-12-05):
  `cover-letter.tex`, built to `Personligt_brev_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt`. "Hej Benjamin,"
  (the Ants contact named in the ad), no date or subject line. Calls the role "AI Engineer", as in the ad's "Om rollen".
  The assistant and the measured comparison, Himode, Partille, the lack of years said plainly with the ad's own point
  about several seniority levels, the move and a start in February 2027. My wording, for Douglas to check: "Innan jag
  kallade upplägget lyckat", "Att utgå från verksamhetens behov är det jag vill ta med mig till ett team som ska få AI
  att fungera i Axfoods processer", "hoppas jag att det finns en plats för mig i teamet".
- The form questions can be answered when Douglas pastes them.

## Ad (summary of the saved PDF)

The Data & AI-center is new and is to drive the use of data and AI across all Axfood companies and processes. It
develops and maintains AI models and applications, from generative AI (agents, chatbots) to classic ML models, and
makes them work in the main processes. The AI Engineer develops and maintains in-house AI solutions that become part of
Axfood's IT systems, works close to the business to understand needs and turn them into technical solutions, works on
the whole chain from design and development to production and MLOps, helps set best practices for AI development and
delivery, and works with Data Engineers, Tech Product Owners and Delivery Leads on scalable solutions.

Requirements: at least a couple of years of experience in a similar field such as data science or ML; earlier
experience developing own AI solutions; experience developing and implementing AI solutions as part of IT systems;
knowledge of ML/AI and generative AI, preferably MLOps and DevOps; able to work on the whole chain from design to
operation. Plus: leading backlog refinement or design work for AI solutions. Person: curious, solution-oriented, likes
working together where not everything is in place yet.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| A couple of years in data science or ML | **Not met as stated.** Himode (one summer), the thesis (2026 to January 2027), projects. Not claimed as years |
| Own AI solutions | The assistant, NATO, the forecasting project, the thesis |
| AI solutions as part of IT systems | The assistant: a FastAPI service on Cloud Run with a scheduled data flow, BigQuery and Terraform. Thesis: weekly automated runs and reporting |
| ML/AI and generative AI | Generativ AI and Maskininlärning rows; agents and RAG; Gemma and Qwen fine-tuned; CatBoost; time series |
| MLOps and DevOps | MLflow at Himode; Docker, GitHub Actions with 58 tests, Terraform, logging of response time and cost to a dashboard |
| Whole chain from design to operation | Profile; the assistant's first bullet ("Designade, byggde och driftsatte") |
| Agents and chatbots | The assistant: a coordinating agent, specialist agents and a final agent that writes the answer with sources |
| Classic ML models in the main processes | CatBoost at Himode; the forecasting project (retail runs on forecasts) |
| Close to the business, turn needs into solutions | Partille: found out what colleagues needed, Power BI reports used in budgeting, OCR evaluation. Himode: presented to the founder which ideas held up |
| Best practices for AI delivery | The assistant: measured against one agent on quality, cost and response time; answers need a source; tests in CI |
| Plus: lead backlog refinement or design work for AI solutions | **Design work: covered.** Douglas designed the assistant's architecture (coordinating, specialist and final agents; answers need a source; read-only SQL on one view; a service account per part) and tested the design against one agent on quality, cost and response time; first bullet "Designade, byggde och driftsatte". The thesis was taken from idea to a running system. **Weaker:** done on own projects, not leading a team's design work. Backlog refinement not covered (corrected 2026-12-05 after Douglas's question; first marked as not covered at all) |
| NATO rule | NATO in one bullet |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser:

- Profile: generative AI and classic ML from design to production, the assistant as a cloud service where every
  question is logged with response time and cost, the four years at Partille, the move to Stockholm.
- Himode in three bullets: the research question with CatBoost and the fine-tuned language models, GPUs with MLflow
  and both inference engines, the backtest, documentation and the presentation.
- Partille in two bullets: the reports and the OCR evaluation first (needs turned into tools), then the payments.
- The assistant in four bullets: designed, built and deployed with agents; production setup with logging and CI; the
  measured comparison with one agent; the safety rules.
- Forecasting in one bullet (classic ML, retail-like forecasting). NATO in one bullet.
- MSc: the thesis as a system in production with weekly runs, courses. BSc with its thesis.
- Skills: Generativ AI, Maskininlärning, MLOps och drift, Programmering, Språk.

Left out: MCP server, TabPFN, pricing case, statistics coursework, live stock prices, password manager, drawing
program, home cluster, tutoring, earlier jobs. Thesis title and results.

## Notes

- Facts checked 2026-12-05: the assistant against its README (commit f020ebb), Himode from `sv/entries` and the English
  entry, forecasting from `sv/entries/projects/forecasting.tex`.
- Retail ideas for an interview, not claimed on the CV: demand forecasting per store, price and promotion effects,
  assortment, and chat assistants for customers or staff.
- My wording, for Douglas to check:
  - Profile: "Bygger både generativ AI och klassisk maskininlärning från design till drift", "som körs som molntjänst, där
    varje fråga loggas med svarstid och kostnad" (changed 2026-12-05, Douglas: the noun list "med tester, loggning av
    svarstid och kostnad samt infrastruktur som kod" read oddly), "med Power BI-rapporter som
    förvaltningarna använde i budgetarbetet" (replaced "där kollegornas behov blev rapporter och verktyg ..." the same
    day, so the profile does not have "där" twice).
  - Assistant: "Designade, byggde och driftsatte", "till något högre kostnad och svarstid".

## Log

- 2026-12-05: created, CV built (one page)
- 2026-12-05: profile sentence on the assistant rewritten (Douglas: odd wording), CV rebuilt
- 2026-12-05: short personligt brev written and built (one page), plain text copy alongside
- 2026-12-05: applied (sent via Ants (Teamtailor) with CV and personligt brev)
