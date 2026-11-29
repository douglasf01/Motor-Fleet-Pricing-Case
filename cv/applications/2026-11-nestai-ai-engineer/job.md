# NestAI: AI Engineer (Forward Deployment Engineering)

- Link: https://careers.nestai.com/jobs/8608079-ai-engineer
- Location: Stockholm, with travel to customer environments in the Stockholm
  area and within Sweden
- Department: Engineering
- Deadline: none given
- Contact: none given
- Language: the ad is in English, so the CV and the letter are in English.
  Fluent Swedish is a requirement, for the local customers.

## Process notes

- NestAI builds software and AI for unmanned and command systems in defence.
  Founded in 2025 by Peter Sarlin (formerly Silo AI), over 200 engineers and
  scientists.
- Employment is subject to security screening. The CV profile and the letter
  state Swedish citizenship.
- No years of experience are stated. The ad says: "If your background doesn't
  match every requirement but the work resonates with you, we'd encourage you
  to apply." It also describes a "small, senior team" and a "high-agency role
  with no clean spec", so the role is demanding for a new graduate.
- They do not expect mastery of both AI and signal processing: "One strong
  discipline plus a willingness to grow into the other is enough."

## Ad

Full text in `pdf_prints/` (printed 2026-11-13). Summary:

- Embedded directly in customer environments, between machine learning and
  real-world execution. Shorten the distance from prototype to fielded
  capability and feed what is learned back into the product (NestOS).
- Tasks: work with customer teams on requirements, constraints and failure
  modes. Design algorithms for sequential decision-making and autonomous
  behaviour. Adapt and fine-tune models on real operational data. Build
  prototypes in the field and harden the ones that prove out. Build
  simulations, test harnesses and data pipelines on site. Turn research in
  deep learning, signal processing, reinforcement learning or LLMs into
  production-ready code.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Signal processing, classical (filtering, spectral analysis, estimation) or learned approaches to signal data | NATO challenge: IMM Kalman filter, data association, transformer models on sensor reports. "Signals and estimation" skills row |
| Machine learning theory and deep learning architectures, able to pick up new subfields | MSc Mathematical Statistics, thesis (PPO, permutation-equivariant actor-critic), transformers and CNNs |
| Python, PyTorch, modern LLM tooling | Throughout. LangGraph, vLLM, Hugging Face |
| Communication with customers and non-ML stakeholders | Partille: found out what finance colleagues needed and built it |
| Fluent Swedish | Profile and Languages row |
| Data pipelines and model deployment basics, predominantly edge-based | Pipelines and cloud deployment only. Edge deployment is not covered |
| Git and Linux | Tools row |
| Some familiarity with cloud or edge compute | Google Cloud. Training on cloud H100 GPUs |
| Willingness to travel within Sweden | Stated in the letter |
| Forward-deployed or field role (preferred) | Not covered |
| Defence and security experience (preferred) | The NATO NCIA challenge only |
| LLM applications and agentic workflows (preferred) | The multi-agent assistant |

Not covered: edge deployment and hardware accelerators, spectral analysis,
control, a forward-deployed role. The letter says so for edge deployment and
the forward-deployed role.

## How the CV was tailored

One page in English. Differences from the Saab version, which is the closest
earlier one:

- Profile names the four things the ad lists: multi-sensor tracking,
  reinforcement learning for sequential decisions, fine-tuned language
  models and LLM agents. It ends with Swedish citizenship and native Swedish.
- Projects: the NATO challenge first with three bullets, including the
  online tracker on 0.2-second frames and the sensor errors that were
  diagnosed (clock lags, azimuth offsets, duplicated radar streams). Then
  the multi-agent assistant in two bullets. TabPFN is in the folder but
  commented out in `cv.tex` for space.
- Thesis written around sequential decisions under costs and the
  permutation-equivariant actor-critic.
- Himode: the fine-tuning bullet is worded as adapting models to a new task.
- Skills: a "Signals and estimation" row and an "LLMs and agents" row. C++
  second in the Programming row.

## Cover letter

Drafted 2026-11-13 (`cover-letter.tex`, plain-text copy in
`cover-letter.txt`). It opens with the ad's point about noisy operational
data and the NATO challenge, states plainly where the signal processing
stands, then the thesis and the LLM work. One paragraph names the two gaps
(no forward-deployed role, cloud and not edge deployment) together with the
finance office work, citizenship and Swedish.

## Open points

- The letter says Douglas would move to Stockholm, is glad to travel within
  Sweden and can start in February 2027. For him to confirm.
- The letter says "I am prepared for the security screening".
- This is defence technology for combat systems, more directly than Saab's
  airborne early warning role. Douglas should be comfortable with that.

## Log

- 2026-11-13: created
- 2026-11-13: one-page English CV and cover letter drafted, not yet sent
- 2026-11-13: letter updated after reading NestAI's careers and NestOS pages (now in `pdf_prints/`): links the NATO air picture to NestOS Core's operational picture, links the source tracing to "observable and governable autonomy", and mentions the Tampere application. CV unchanged
- 2026-11-13: letter now mentions the Forward Deployed AI Engineer application in Finland (in place of the computer vision role) and says Stockholm is the first choice
- 2026-11-13: applied (sent via NestAI careers site with CV and cover letter)
- 2026-11-14: letter file updated to the shortened NATO and thesis paragraphs, to match the text Douglas sent
