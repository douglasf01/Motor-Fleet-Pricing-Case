# Redpine: Applied AI Engineer

- Link: https://www.redpine.ai/careers?ashby_jid=e169da47-af5e-4151-b479-d44b0165d614
- Location: Redpine HQ, central Stockholm. On-site, full time. Relocation support available
- Department: Tech
- Deadline: none given. They interview on an ongoing basis and ask for applications sooner rather than later
- Contact: hello@redpine.ai is the general address on the site
- Language: the ad is in English

## Process notes

- The ad also came as pasted LinkedIn text on 2026-11-14. That version adds the company section: founders Anders
  (ex-partner at a VC, McKinsey) and David (ex-Spotify, Zettle, Lunar), backed by Nordic Ninja, Node VC and Luminar.
- The application goes through an Ashby form on the careers page. Its fields are not in the print.

## Ad

The full ad is in `pdf_prints/Careers _ Redpine_1.pdf`, and the product page for Redpine Science is in
`pdf_prints/Redpine Science _ Redpine_2.pdf` (both printed 2026-11-15). Summary:

- Redpine licenses high-quality data from rights holders and gives AI builders and agents access to it through a
  platform and API. Redpine Science is full-text search over 200B+ tokens of licensed peer-reviewed research,
  returned as quoted passages with the DOI of every source, connected through MCP or API.
- The role is among the first key employees and owns ML at Redpine: models for data quality assessment and
  validation, automated labelling and annotation verification, data pipelines, matching between data providers
  and buyers, and work with customers on data requirements.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Strong experience developing, training and deploying ML models | Partly. Himode pipeline, the thesis, the deployed assistant. One summer position and projects |
| Python and ML frameworks (PyTorch, R, Scala, Hugging Face) | PyTorch, Hugging Face and R. No Scala |
| Model deployment and serving frameworks or custom APIs | vLLM and the SGLang backend at Himode. The assistant as a containerised API |
| Large-scale data processing and distributed computing | Thin. Multi-GPU training and the Statistical Learning for Big Data course |
| Docker, Kubernetes, Git | Skills row. Docker in the assistant, Kubernetes from the home server |
| Communication, fast-paced environment | Himode reporting. Final semester at 225 % pace |
| Writing queries, exploring data, working on hypotheses | SQL at Himode and in the assistant. Himode: tested whether news predicts price moves |
| Cloud services that scale globally | Not met. One small service on Google Cloud with Terraform |
| Master's in a related field (plus) | MSc Mathematical Statistics, statistical learning and AI |
| Data quality assessment and validation (task) | Forecasting: the false returns and the wrong ranges. Profile |
| Annotation verification (task) | The crowd labels against expert labels entry |
| Retrieval with cited sources, MCP (their product) | The assistant and the MCP server |

## How the CV was tailored

One page in English, built around trust in data and model output:

- Order is Experience, Projects, Education.
- Profile says he works on whether data and model output can be trusted, then names the retrieval system with
  cited sources, the MCP server and the fine-tuned and served models.
- The assistant is renamed "Retrieval Assistant with Cited Sources" and told the way Redpine describes its own
  product: search over passages, answers cited by page, a refusal when there is no source.
- New entry "Crowd Labels against Expert Labels", made from the sentiment classifier in the Applied-ML-Coursework
  repository. Its README says the script cleans messy crowd labels and prints agreement with the gold labels
  (Cohen's kappa).
- Forecasting leads with the data errors, then the wrong ranges, with "corrected the method" as Douglas wants it.
- Himode: the training pipeline, the serving backend, then the datasets and the reporting.
- Skills start with an Evaluation row and have an "LLMs and retrieval" row.
- Left out: the NATO challenge (file kept, commented out for space), TabPFN, Whisper, the full-stack dashboard.

## Open points

- The seniority gap is the main risk. They want one of the first key employees to own ML.
- "Swedish citizen, will relocate to Stockholm" is in the profile because the ad asks about work eligibility.
- The label entry is team coursework. Douglas should be ready to say what his own part was.
- No cover letter written. Douglas asked for the CV.

## Log

- 2026-11-15: created
- 2026-11-15: one-page English CV tailored, not yet sent
- 2026-11-15: applied (sent via Redpine careers form (Ashby) with CV and two form answers)
