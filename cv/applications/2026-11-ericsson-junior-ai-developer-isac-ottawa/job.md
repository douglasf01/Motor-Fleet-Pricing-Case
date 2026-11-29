# Ericsson: Junior AI Developer, ISAC System Verification (Ottawa)

- Link: not recorded. The ad text was saved by Douglas as a text file.
- Job ID: 788716
- Location: Ottawa, Canada
- Deadline: not stated in the saved text
- Contact: none given
- Salary range stated in the ad: CAD 69,000 to 90,300, plus an annual bonus

## Process notes

- **Work authorisation is a condition.** The ad says: "Applicants must be
  legally authorized to work in Canada by their employment start date. The
  Company does not provide immigration assistance or sponsorship for this
  position, either now or in the future." Douglas is a Swedish citizen living
  in Sweden, so this has to be solved by him before a start date, and the form
  is likely to ask about it.
- The ad is in English, so the CV and the letter are in English.
- A second Ericsson application was sent the same day:
  `2026-11-ericsson-data-and-ai-engineer-early-career`.

## Ad

Text as saved by Douglas on 2026-11-12 (`pdf_prints/ericsson_canada.txt`),
without the benefits section.

> Job ID
> 788716
> Join our Team
> ISAC System Verification Team
>
> About this opportunity
>
> Integrated Sensing and Communications (ISAC) is one of Ericsson's most exciting technology investments, combining wireless communications and sensing technologies that will help shape the future of 6G.
>
> The ISAC System Verification (SV) team is building new ways to leverage Artificial Intelligence to improve product quality, test automation, engineering productivity, and verification efficiency. We are looking for a passionate Junior AI Developer who wants to apply AI and software development skills to real-world engineering challenges while learning from experienced engineers and technology leaders.
>
> What you will do:
>
> As a Junior AI Developer within the ISAC SV team, you will:
>
> Build and experiment with AI-powered solutions that improve verification and engineering workflows.
> Develop applications using Generative AI, Large Language Models (LLMs), Retrieval Augmented Generation (RAG), and agentic AI concepts.
> Integrate AI tools with engineering systems and data sources.
> Analyze testing, quality, and engineering data to identify trends and opportunities for automation.
> Support proof-of-concepts and innovation projects focused on AI-enabled verification.
> Develop dashboards, reports, and visualizations that help teams make data-driven decisions.
> Work closely with System Verification Engineers, Test Managers, and software developers to solve challenging technical problems.
> The skills you bring:
>
> Bachelor's or Master's degree in:
> Computer Science
> Software Engineering
> Computer Engineering
> Artificial Intelligence
> Data Science
> Mathematics
> Or a related field
> Programming experience in Python or another modern programming language, with willingness to learn Python
> Understanding of AI and machine learning fundamentals obtained through coursework, projects, internships, hackathons, or personal projects.
> Familiarity with:
> Large Language Models (LLMs)
> Prompt engineering
> APIs
> Git
> Software testing and debugging
> Strong analytical and problem-solving skills.
> Excellent communication and collaboration abilities.
> Curiosity and passion for learning and applying emerging AI technologies.
> Nice to Have
>
> Experience with RAG, vector databases, or agentic AI frameworks.
> Experience building AI-powered side projects, university projects, or participating in hackathons.
> Familiarity with AWS, Azure, or cloud-based AI platforms.
> Familiarity with telecommunications, wireless systems, software testing, or quality engineering.
> Why Join the ISAC SV Team?
>
> Help shape verification for one of Ericsson's most innovative technology programs.
> Gain hands-on experience with Generative AI and agentic AI technologies.
> Work directly with experienced verification engineers and AI practitioners.
> Build solutions that improve engineering efficiency and product quality at scale.
> Contribute to technologies that will influence the future evolution toward 6G.
> Sponsorship Information:  Applicants must be legally authorized to work in Canada by their employment start date. The Company does not provide immigration assistance or sponsorship for this position, either now or in the future.
>
> Why join Ericsson?
>
> At Ericsson, you´ll have an outstanding opportunity. The chance to use your skills and imagination to push the boundaries of what´s possible. To build solutions never seen before to some of the world’s toughest problems. You´ll be challenged, but you won’t be alone. You´ll be joining a team of diverse innovators, all driven to go beyond the status quo to craft what comes next.
>
> What happens once you apply?
> Click Here to find all you need to know about what our typical hiring process looks like.
>
> Ericsson uses a merit-based hiring approach that values people with different experiences, perspectives and skillsets. We truly believe this approach drives innovation, which is essential for our future growth. We encourage people from all backgrounds to apply and realize their full potential as part of our Ericsson team.  Ericsson is proud to be an Equal Opportunity employer, learn more.
>
> If you need assistance or to request an accommodation due to a disability, please contact Ericsson at hr.direct.americas@ericsson.com.
>
> DISCLAIMER: The above statements are intended to describe the general nature and level of work being performed by employees in this position. They are not an exhaustive list of all responsibilities, duties and skills required for this position, and you may be required to perform additional job tasks as assigned.
>
> Primary country and city: Canada (CA) || Ottawa (Country/ City)
>
> Job details: Developer

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Bachelor's or master's in mathematics, data science or similar | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| Python | Python throughout; first in the Programming row |
| AI and ML fundamentals from coursework and projects | Thesis; Himode; courses; Machine learning row |
| LLMs, prompt engineering, APIs | Disclosure project (Gemini API, agent prompts, FastAPI); Generative AI row |
| Git, software testing and debugging | Disclosure project: 58 unit tests in CI; MCP server offline tests; Engineering row |
| RAG, agentic AI frameworks (nice to have) | Disclosure project: LangGraph, supervisor and three agents, hybrid retrieval |
| Vector databases (nice to have) | Partly. Embedding search held in memory, no vector database |
| AI-powered side projects (nice to have) | Disclosure project; MCP server |
| AWS, Azure or cloud AI platforms (nice to have) | Google Cloud (Cloud Run, BigQuery, Vertex AI). Not AWS or Azure |
| Telecom, wireless, software testing or quality engineering (nice to have) | Testing: see above. Wireless: not met. NATO challenge with radar and RF sensing is the nearest |
| Dashboards, reports and visualisations | Disclosure project dashboard; Power BI at Partille |
| Legally authorised to work in Canada, no sponsorship | Not met today. See process notes |

Not covered: telecommunications and wireless systems, vector databases as
such, AWS and Azure, and work authorisation in Canada. Nothing in the source
material supports these, so they are left off.

## How the CV was tailored

Started from the Ericsson Early Career version; differences:

- Profile ends on evaluation sets, unit tests in CI and dashboards, since the
  team works with verification.
- Disclosure project: second bullet names the 58 unit tests that run without
  network or model access. Stack line shows FastAPI for the API requirement.
- NATO challenge moved up to second, because ISAC combines sensing with
  communications. The MCP server is third.
- Skills: the Generative AI row leads with LLM APIs and prompt engineering;
  the Engineering row leads with Git, pytest, CI and REST APIs.

## Open points

- Work authorisation in Canada: see process notes. The letter says "I am a
  Swedish citizen living in Gothenburg and would relocate to Ottawa". It does
  not claim authorisation. If Douglas has or can get a permit (for example an
  open work permit), the letter should say so in that sentence.
- Cover letter drafted (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt`); to
  be read and adjusted by Douglas. Start in February 2027 is carried over from
  the other letters.
- The letter mentions finding and closing a hole where one agent could read
  data it was not meant to see. This is the SQLite fix made on 2026-11-12.
- No link recorded. Add it here and to the tracker.

## Log

- 2026-11-12: created
- 2026-11-12: CV and cover letter drafted from the Ericsson Early Career version, not yet sent
- 2026-11-12: applied (sent with CV and cover letter)
