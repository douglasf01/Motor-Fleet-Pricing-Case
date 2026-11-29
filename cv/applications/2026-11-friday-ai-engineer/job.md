# Friday: AI-Engineer till ledande tjänsteföretag (client: unnamed)

- Link: Friday's ad page (URL not saved). Apply through the link in the ad
- Location: Stockholm. Consulting assignment, employed by Friday
- Published: 2026-11-09. Deadline: not given. Ongoing selection, the ad may close early
- Start: "Omgående". Salary: market rate
- Contact: recruiter Axel Stubbing
- Language: the ad is in Swedish, so the CV is in Swedish

## Process notes

- **No cover letter asked for.** The ad only says to apply through the link. `cover-letter.tex` from the
  Swedish template was removed. Douglas wrote one for the last Friday ad, so ask if he wants one here too.
- **Security vetting with a register check** before employment. Swedish citizenship may be required. It is in
  the profile.
- Third Friday application: `2026-11-friday-data-engineer-ai-ml` (draft) and
  `2026-11-friday-data-engineer-utvecklare-datamodellering` (applied 2026-11-25). Different recruiters.
- The client is "a leading service company". The role sits in an internal AI DevOps team that builds AI agents
  for the staff on Microsoft technology.

## Ad

Develop, test and maintain AI agents and other AI solutions that make internal processes more efficient.
Microsoft technology, mainly Azure. Work with internal stakeholders to understand needs, take part in
workshops and knowledge sharing about AI. Team with experienced colleagues and external partners.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Post-secondary education in IT, computer engineering, AI or equivalent | MSc mathematical statistics, direction statistical learning and AI (January 2027), BSc mathematics |
| Software development and programming, preferably Python | RAG assistant (FastAPI, REST API, 53 tests), MCP server, Himode pipeline. Programmering row |
| Cloud, preferably Azure | Google Cloud (Cloud Run, BigQuery, Vertex AI, Terraform). **No Azure** |
| Practical experience developing AI agents or AI solutions | The multi-agent assistant (coordinating agent, specialist agents with search and SQL tools), MCP server |
| Develop, test, debug, maintain | Profile "Bygger, testar och felsöker". 53 unit tests and test questions with answers. Himode: debugging out-of-memory runs |
| Communication, working with others and internal stakeholders | Partille: Power BI reports for the departments. Himode: weekly meetings, documented experiments |
| Make internal processes more efficient | Partille: OCR invoice scanning to reduce manual sorting |
| Merit: Azure AI Foundry, Azure OpenAI, Copilot Studio or other generative AI tools | **Not the Microsoft tools.** Other generative AI tools: Gemini, LangGraph, MCP, Hugging Face |

## How the CV was tailored

One page in Swedish, started from the CGI AI Engineer version (Swedish, sent 2026-11-15). Differences:

- Header from the last Friday application: "Göteborg, flyttar till Stockholm".
- Profile: "Bygger, testar och felsöker AI-agenter …" (the ad's own verbs), then the finance office with the
  Power BI reports and the invoice scanning, citizenship and the move.
- Himode: the out-of-memory debugging joins the SGLang bullet. The datasets sentence is dropped, the
  documentation and weekly meetings stay as their own bullet.
- Partille leads with the OCR evaluation (internal efficiency), then Power BI for the departments.
- RAG assistant: CGI's five bullets, plus "Vid varje kodändring körs 53 enhetstester automatiskt." Figures
  checked 2026-11-25 in the repository README (25 of 25, 6 of 7, 3.4 s, about 0.2 cents) and tests at f020ebb.
- Skills as in CGI, with "promptdesign" removed to keep the row on one line.
- Left out: NATO, Databases project, live stock prices, home server, thesis figures.

## Open points for Douglas

- No Azure. An interviewer will ask. The honest answer is the same building blocks on Google Cloud
  (Gemini on Vertex AI, Cloud Run, BigQuery, Terraform, least-privilege service accounts).
- Start is "omgående", but the degree is finished in January 2027.
- My wording, to check:
  - Profile: "Bygger, testar och felsöker AI-agenter och andra lösningar med generativ AI i Python …"
  - Profile: "Fyra år på en kommuns ekonomiavdelning med Power BI-rapporter åt förvaltningarna och en
    utvärdering av automatisk fakturaskanning."
  - Himode: "Felsökte träningskörningar som fick slut på GPU-minne och åtgärdade orsaken."

## Log

- 2026-11-25: created, CV built (one page), no cover letter (not asked for)
