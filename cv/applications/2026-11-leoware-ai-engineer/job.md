# Leoware: AI Engineer

- Link: https://leowareit.com/jobs/artificial-intelligence-ai-engineer/
- Location: Gothenburg or Stockholm
- Deadline: open
- Contact: applications by email to support@leowareit.com
- Language: the ad is in English, so the CV and letter are in English

## Process notes

- Leoware Sverige AB is an IT consultancy that places specialists with client teams. Its site (read
  2026-11-17) lists one office, Odinsgatan 13 in Gothenburg, and client sectors that include banking,
  insurance, telecom, industry and the public sector.
- The application goes by email. `email.txt` is a short message to send with the CV and letter attached.

## Ad

The full ad is in `pdf_prints/Leoware IT Solution_1.pdf` (printed 2026-11-17). Summary:

- AI engineers who build AI solutions for Leoware's clients.
- Tasks: design, build and deploy AI and machine learning solutions, applications on LLMs, generative AI and
  RAG, AI agents and automation workflows, integration into existing enterprise applications, optimising
  models for performance, scalability and reliability, work with data engineers, developers and business
  stakeholders.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Python and PyTorch, TensorFlow or scikit-learn | Himode, Applied ML coursework, skills row. No TensorFlow |
| Generative AI, LLMs, prompt engineering, RAG architectures | The assistant, bullets one and two. Generative AI skills row |
| Azure AI, AWS Bedrock, Google Vertex AI or similar | Vertex AI: the assistant calls Gemini through it. No Azure or AWS, said in the letter |
| REST APIs, Docker, Git, CI/CD | The assistant's deployment bullet: FastAPI REST service, Docker, GitHub Actions |
| MLOps, model deployment and monitoring | Deployment and monitoring bullets, MLflow at Himode, SGLang serving backend |
| Analytical and problem-solving skills | The degree, the thesis bullet, the evaluation |
| Task: AI agents and automation workflows | The assistant's supervisor and specialist agents |
| Task: integrate AI into existing enterprise applications | Partly. The MCP server, and the OCR invoice evaluation at Partille |
| Task: optimise models for performance, scalability, reliability | Partly. SGLang backend at Himode, latency and cost per question |
| Task: work with business stakeholders | Partille: reports for colleagues in the finance office |
| Nice: LangChain, LlamaIndex or agentic frameworks | LangGraph |
| Nice: vector databases and semantic search | Semantic search yes (embeddings, hybrid). No vector database, the index is held in memory. Said in the letter |
| Nice: cloud-native AI applications | Cloud Run, BigQuery, Terraform |
| Nice: responsible AI, AI security, data privacy | Partly. Forced citations with refusal, read-only SQL. Nothing on data privacy |

## How the CV was tailored

One page, started from the Jeppesen ForeFlight version:

- Profile rewritten around generative AI applications taken to a deployed, monitored service, and names
  Vertex AI because the ad does.
- The assistant has five bullets, one per group in the ad: agents, retrieval, responsible use, evaluation and
  monitoring, deployment. The title names Google Cloud and the stack names Docker.
- Himode: fine-tuning and the SGLang backend, with MLflow added for the MLOps requirement. The run-time
  bullet is left out (removed from the pool 2026-11-17).
- Partille keeps the Power BI reports and gets the OCR invoice evaluation back, as the nearest thing to AI
  inside an existing organisation.
- Cut: volunteer tutoring (nothing in the ad asks for teaching), the "AI coding tools" skills row, the
  optimisation courses in the MSc entry (replaced by the machine learning courses).
- Skills: a "Cloud and MLOps" row that leads with Vertex AI.

## Notes

- My wording, for Douglas to check:
  - Letter: "I want to do this work for clients" and "am open to assignments in Stockholm as well".
  - Letter: "fine-tuned open-weight language models in PyTorch" (the Himode work used Hugging Face on PyTorch).
  - Letter: "I compared keyword, embedding and hybrid search on labelled questions before choosing".
  - CV heading "Responsible use enforced in code, not in prompts".
  - Start date February 2027, taken from the earlier letters.

## Log

- 2026-11-17: created, CV and cover letter built
