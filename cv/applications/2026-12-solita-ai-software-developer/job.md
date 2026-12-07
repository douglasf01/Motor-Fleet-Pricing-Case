# Solita: AI Software Developer (Stockholm)

- Link: https://www.solita.fi/positions/ai-software-developer-6294742003/
- Apply: the form on the page. CV (attach, paste or LinkedIn) plus three mandatory questions and an optional GitHub
  field. **No field for a cover letter in the saved print**
- Form questions (all mandatory):
  1. "Vad gör att den är intressant för dig?"
  2. "Gradera din kunskap i svenska i tal och skrift."
  3. "Berätta kort om en AI-lösning du varit med och satt i produktion. Vilket problem löste det, vilka
     arbetsuppgifter hade just du och kan du nämna några av verktygen du använde?"
- Deadline: not stated. Applications are reviewed continuously
- Contact: Rebecca Hammel (rebecca.hammel@solita.se) for questions; Jacob Beck, rekryteringsansvarig
  (jacob.beck@solita.se)
- Process: first meeting on culture and values, second interview on technical skills and experience, then an offer
- Place: Stockholm (Friday breakfast at the Stockholm office; otherwise the client's office or home). Douglas lives in
  Gothenburg. Header keeps "Göteborg" and the profile ends "Flyttar till Stockholm"
- Employer: Solita, a consultancy with over 2,000 people in 9 countries, about 230 in Sweden; the area has about 20
  consultants in Cloud, AI and systems development
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/AI Software Developer - Solita_!.pdf` (print from 2026-12-06, moved from `applications/`)

## Process notes

- First application to Solita (checked against the tracker and all application folders 2026-12-07).
- Started from the Alfa eCare CV (Swedish AI Developer, sent 2026-12-07). Every entry was checked again against this ad.
- Short personligt brev written 2026-12-07 at Douglas's request: `cover-letter.tex`, built to
  `Personligt_brev_Douglas_Fernstedt.pdf` (one page, about 235 words), plain text in `cover-letter.txt`. "Hej Jacob,"
  (Jacob Beck, the recruiter named in the ad), no date or subject line. The form has no letter field: the text can go
  into question 1 or be skipped. From experiments to scalable and secure solutions (the ad's own words) tied to the
  assistant; Terraform and CI; the measured comparison; no consulting experience said plainly, with Partille as
  starting from colleagues' needs; the move to Stockholm and a start in February 2027.
- Letter, my wording for Douglas to check: "eftersom det är just det steget jag har tagit i mitt senaste projekt", "Att
  snabbt sätta mig in i en verksamhet och utgå från dess behov är det jag vill ta med mig till era kunduppdrag".
  "Innan jag kallade upplägget lyckat" is reused from the Axfood and Alfa eCare letters.

- Form answers written 2026-12-07 (short, at Douglas's request):
  - Question 1, "Vad gör att den är intressant för dig?": `form-answer-varfor-intressant.txt`. From experiments to
    scalable and secure solutions, many clients and colleagues, technology-agnostic work. My wording, for Douglas to
    check: "jag hellre väljer verktyg efter problemet än tvärtom".
  - Question 3, "Berätta kort om en AI-lösning du varit med och satt i produktion": `form-answer-ai-losning.txt`. The
    problem (scattered sources, answers that must be trusted), his role (everything, alone), the tools, and that it is
    an own project in operation with the demo link, not client work.
  - Question 2 (Swedish): modersmål.

## Ad (summary of the saved PDF)

AI Software Developers who help clients in different industries turn AI experiments into scalable, secure and valuable
solutions. Part of the whole development cycle, often from pre-sales or pre-studies: develop, deploy and optimise
agent-based and data-driven systems. Examples: prompt optimisation, RAG architecture, AI agents, MCP servers, APIs and
backend solutions that integrate existing systems with LLM services. Tools such as LangChain, TensorFlow, AI Foundry
and Semantic Kernel; technology-agnostic, with freedom to shape technology choices and architecture.

Looking for: Swedish and English; consulting a plus, the main thing is learning new contexts fast; work experience in
systems development (especially C# .NET or Java Spring Boot); RAG or AI agent architecture; AI applications with
modern frameworks (Semantic Kernel, LangChain or similar); cloud AI services in production with DevSecOps and IaC.
Code as a craft: quality, readability, sustainability. Shares knowledge and lifts others.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| RAG or AI agent architecture | The assistant: coordinating agent, specialist agents with tool calls for search (RAG) or SQL, final agent with sources |
| AI applications with LangChain or similar | LangGraph and LangChain's common chat-model interface (assistant's last bullet; AI-utveckling row) |
| MCP servers, APIs, backends integrating systems with LLMs | MCP server; the assistant's API (FastAPI); Live Stock Prices (Node server integrating a WebSocket stream) |
| Cloud AI services in production with DevSecOps and IaC | Cloud Run, Terraform (infrastructure as code), Gemini via Vertex AI (skills); security rules in code, a service account per part, GitHub Actions with lint and 58 tests |
| Technology-agnostic architecture | Agents use only LangChain's common interface, so the provider changes in one place |
| Code as a craft: quality, readability | Lint and tests in CI; MCP tests offline; evaluation against labelled questions |
| Systems development work experience (C# .NET or Java Spring Boot) | **Not met as stated.** Python throughout; Java and C++ on the Programmering row; no Spring Boot or .NET |
| Consulting experience (plus), learning new contexts fast | **No consulting.** Partille: found out what colleagues needed and built it; Himode: a new field in one summer |
| Swedish and English | Språk row |
| Shares knowledge | Himode: weekly reporting to the team and the presentation to the founder |
| NATO rule | NATO in one bullet |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser (as the Alfa eCare CV).

- Profile: AI agents, RAG architecture, MCP servers and APIs, production with infrastructure as code and tests (the
  ad's terms); Claude Code daily; Partille; the move to Stockholm.
- Himode in three bullets: fine-tuning; SGLang and the out-of-memory fixes; weekly reporting and the presentation.
- Partille in one bullet: needs turned into reports, the OCR evaluation.
- The assistant in five bullets: design and agents; security rules with a service account per part; evaluation;
  Cloud Run with Terraform, logging and CI; LangChain's common interface.
- MCP server, Live Stock Prices and NATO in one bullet each. MSc and BSc as in the Alfa eCare CV.
- Skills: AI-utveckling, Programmering, Moln och drift, Språk.

Left out: TabPFN, forecasting, pricing case, statistics coursework, password manager, drawing program, home cluster,
tutoring, earlier jobs, the Qlib and LEAN rebuild, the payments bullet.

## Log

- 2026-12-07: created, CV built (one page)
- 2026-12-07: short personligt brev written and built (one page), plain text copy alongside
- 2026-12-07: form answers to questions 1 and 3 written
- 2026-12-07: applied (sent via the form on solita.fi with CV and the three form answers)
