# Telavox: AI Engineer

- Link: not saved. Douglas pasted the ad text from Telavox's career site
  (Teamtailor) on 2026-11-14
- Location: Malmö or Stockholm. The form has a required "Locations" field
- Department: UCaaS Platform
- Deadline: none given. Applications are reviewed continuously, and they
  usually respond within two weeks
- Contact: Ami Faraguna, Talent Acquisition Partner
- Language: the ad is in English and asks for CV and cover letter in English.

## Process notes

- One of the closest matches so far. The role is about measuring the quality
  of model output and deciding from the evidence, which is what the CV shows
  best. No years of experience are stated.
- The form asks: EU citizen or valid work permit in Sweden (yes, Swedish
  citizen), location, CV, additional files, cover letter.
- The ad was pasted as text, so there is no print in `pdf_prints/`.

## Ad

Summary of the pasted text:

- Telavox builds AI into its communication platform: transcripts and
  summaries of phone calls, AI agents that answer calls and messages, and
  the quality controls around them. The models are not trained in-house.
- The role owns how good the AI products are: evaluation pipelines for
  transcription, summarisation and conversational agents (reference sets
  from real calls, automated metrics, LLM-as-judge, validation of the
  metrics), benchmarking of hosted and open models with quality as the gate
  and cost as the constraint, prompts and structured outputs, models that can
  be deployed regionally, and presenting results to engineers, product and
  leadership.
- Stack: Python for evaluation, Java and Spring Boot in production, Google
  Vertex AI with Gemini and other providers.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Evaluating LLM or ML output: datasets, metrics, benchmarks, decisions | The assistant project: own test set, measures, baseline comparison, search comparison. Thesis evaluation |
| "In a real product" | Not met. Projects and a summer position. The letter says so |
| Python and data-science tooling, analysis for recommendations | Throughout. Himode: reported which ideas held up |
| Prompt design and structured outputs | The supervisor plans each question as a structured output. LLMs skills row |
| Communicate findings in writing and presentations | Himode: weekly meetings and the experiment journal |
| Spot when a metric measures the wrong thing | Forecasting project: ranges held 100 % where 95 % was intended |
| Quality as the gate | The retrieval evaluation runs before every deploy and stops the release |
| Vertex AI with Gemini | The deployed service calls Gemini through Vertex AI (`disclosures/cloud/llm.py`) |
| Speech and audio: WER, CER, diarization (good to have) | Whisper only, see below. No transcription metrics |
| Java or another backend language (good to have) | Java in the Programming row, from coursework |
| Running open models on GPUs (good to have) | Himode: Gemma and Qwen with vLLM and SGLang on H100 and ROCm |
| Conversational AI or voice agents (good to have) | Not covered |
| Swedish (good to have) | Native. Profile, Languages row and the letter |

## Whisper

Douglas said on 2026-11-14 that he has run OpenAI Whisper locally to
transcribe interviews in Swedish that were recorded for another student's
bachelor's thesis. It is not in any repository. The CV has it as a one-bullet
project entry (it replaced the TabPFN study at Douglas's request) and the
letter has one sentence. He corrected the wrong words and sentences by hand
afterwards (told 2026-11-14), which the CV and the letter now say. No
quality measurement is claimed.

## How the CV was tailored

One page in English, built around evaluation:

- Profile says what he does in the ad's own terms: test sets, metrics,
  comparison of alternatives, checking that the metrics can be trusted.
- The assistant project is renamed "LLM Agent System with an Evaluation
  Pipeline" and has four bullets: the system, the test set with trap
  questions, the comparison with a single-agent baseline (where the larger
  system refuses one question fewer), and the evaluation as a gate before
  deploy. Figures are from the repository README, measured 2026-11-12.
- Forecasting project in one bullet about the wrong forecast ranges.
- A one-bullet Whisper entry as the third project.
- Himode starts with running open models on GPUs.
- Thesis told through how it was evaluated.
- Skills start with an "LLM evaluation" row, then LLMs and open models.
- Left out: the NATO challenge, the GPU memory detail, Partille beyond one
  line.

## Cover letter

Drafted 2026-11-14 (`cover-letter.tex`, built to
`Cover_Letter_Douglas_Fernstedt.pdf`, plain-text copy in `cover-letter.txt`).
It opens with "evidence to opinion", then the test set and the baseline
comparison, then the forecast ranges and Himode, then the two gaps (no
product with customers, speech is new) with Whisper and native Swedish.

## Open points

- The letter says Douglas would move to Stockholm or Malmö and can start in
  February 2027. He chooses the location in the form.
- The README notes that the question set is small and was drafted with AI
  assistance. Be ready to say so in an interview.
- "Another student's bachelor's thesis" in the letter is from what Douglas
  told me.

## Log

- 2026-11-14: created
- 2026-11-14: one-page English CV and cover letter drafted, not yet sent
- 2026-11-14: Himode run-time bullet replaced by the SGLang backend bullet. TabPFN project replaced by a Whisper project entry, Speech skills row removed
- 2026-11-14: cover letter rewritten in a more natural voice. The baseline comparison now follows the CV (one agent on press releases against the full team) and mentions the one refusal the full system missed
- 2026-11-14: applied
