# Ericsson: AI in RAN System Developer (Stockholm)

- Link: https://jobs.ericsson.com/careers/job/563121776992704?domain=ericsson.com
- Req ID: 788687
- Location: Stockholm, Sweden
- Deadline: not stated in the saved ad
- Contact: none given
- Ad saved as `pdf_prints/ad.pdf` (print from 2026-11-28, originally `applications/TEST.pdf`)

## Process notes

- Sixth Ericsson application. The earlier five were sent 2026-11-12; the CV must
  not contradict them.
- Not an early-career role: the ad asks for an "experienced" developer and for
  telecom/RAN knowledge. Both are gaps.

## Ad (summary of the saved PDF)

AI/ML-enabled RAN functions, from early systemisation to productised features
under real-time, CPU, memory, power and latency limits (NR Advanced, towards 6G).

What you will do: system design of AI/ML RAN functions; analyse data and turn it
into deployable capabilities; design experiments, data collection and
validation; decide when ML beats classical algorithms; integrate with
engineering teams from prototype to production; optimise models for finite
CPU/memory/power/latency; contribute to AI lifecycle practice.

Skills: MSc in CS, EE, applied maths, telecom or related; strong ML
fundamentals (supervised, unsupervised, RL, feature engineering and selection,
training, validation, statistics); resource-constrained systems; inference
optimisation, compression, quantisation, pruning, embedded/telecom deployment;
modern C++, Python, software architecture, CI/CD, prototype to production;
telecom and RAN (scheduling, mobility, link adaptation, RRM, O&M, PM).

Success: measurable improvements from ML/optimisation in RAN or similarly
constrained environments.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| MSc in applied maths or related | MSc Mathematical Statistics (Jan 2027), BSc Mathematics |
| ML fundamentals: supervised, RL, validation, statistics | Thesis (PPO, 40 seeds, walk-forward, model-search correction); Himode (GRPO, CatBoost); NATO (leave-one-scenario-out); Statistics row |
| Unsupervised learning, feature selection | Not shown specifically |
| Resource-constrained systems, CPU/memory budgets | Himode: training and vLLM inference on one GPU within a memory budget, OOM fixes, adapter swapping instead of reloads. GPU, not embedded |
| Inference optimisation, quantisation, pruning, compression | Partly: vLLM/SGLang serving and LoRA. No quantisation or pruning in the source material, so not claimed |
| Modern C++ | Password manager (C++17, CMake); Programming row |
| Python, CI/CD, prototype to production | Disclosure RAG (Cloud Run, Terraform, CI); thesis from concept to live paper trading |
| When ML adds value vs classical algorithms | NATO: Kalman/Hungarian tracker kept, ML only for association and clutter; Himode CatBoost baseline; profile |
| Design experiments and validation | Thesis evaluation; NATO validation; Statistics row |
| Measurable improvements in constrained technical environments | NATO: 30--49 m to 10--20 m median error, 89--97 % clutter removed |
| Telecom and RAN knowledge | Not met. Radar and RF sensor fusion (NATO) is the nearest |
| Collaborative across teams | Himode weekly team meetings (cut for space); Partille |

Not covered: RAN/telecom domain knowledge, quantisation and pruning, embedded
deployment, years of industry experience.

## How the CV was tailored

Started from the Ericsson Telecom Data Scientist version; differences:

- Profile: ML under real constraints, classical vs learned, validation against
  a baseline (the ad's "avoiding indiscriminate use of AI").
- Himode: the GPU memory and SGLang bullets instead of the RAG-style framing,
  for the resource-budget and inference-optimisation asks. CatBoost called the
  classical baseline.
- NATO moved first among projects with three bullets: classical tracker plus
  ML where it pays, and the measured gains.
- C++ password manager added for the modern C++ ask.
- Disclosure RAG cut to one bullet on prototype to production and CI.
- TabPFN dropped (no link to the ad). Forecasting tried and cut for space.
- Skills: "Inference and GPUs" row, CMake, C++17 second in Programming.

## Open points

- No cover letter yet. If one is written, it should state the RAN gap plainly,
  as the Telecom Data Scientist letter did.
- Check that "GPU memory budgeting" in skills reads as fair.

## Log

- 2026-11-28: created; CV drafted, not yet sent
