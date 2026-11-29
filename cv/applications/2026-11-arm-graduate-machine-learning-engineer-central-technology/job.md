# Arm: Graduate Machine Learning Engineer - Central Technology

- Link: https://careers.arm.com/job/lund/graduate-machine-learning-engineer-central-technology/33099/102539121824
- Job ID: 2026-18529
- Location: Lund, hybrid. Relocation support for domestic moves
- Deadline: none given. Applications reviewed first come, first served, so apply early
- Salary: SEK 555,000 starting (master's level), range SEK 478,700 to 647,700 per year
- Contact: none given (accommodations@arm.com for adjustments)
- Language: the ad is in English, so the CV is in English

## Process notes

- Checked against the tracker on 2026-11-24: no earlier Arm application.
- **Lund, not Stockholm.** Douglas said on 2026-11-24 that he is most interested in Stockholm roles, but asked for this CV.
- The ad asks for an academic transcript. `Transcript_Douglas_Fernstedt.pdf` is copied from `res/` (printed 2026-11-24).
- No cover letter asked for, but one was written on request (cover-letter.tex, Cover_Letter_Douglas_Fernstedt.pdf, cover-letter.txt).
- Arm allows AI help with preparing the application, but answers must reflect the applicant's own thinking.

## Ad

The full page is in `pdf_prints/` (printed 2026-11-24). Summary: the CTML Content and Algorithm team analyses
ML/AI workloads on Arm CPUs, GPUs and NPUs for performance, power and area (PPA), and develops
hardware-aware optimisation algorithms and internal tooling.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's or PhD in computer engineering, EE, CS or related (by programme start) | **Partly.** MSc mathematical statistics (statistical learning and AI), January 2027 |
| Software systems in Python, good knowledge of hardware and software design | Python throughout, C++ (password manager). **Weak** on hardware design |
| Training and deploying models with PyTorch or TensorFlow | Himode (fine-tuning and serving with vLLM and SGLang), NATO, TabPFN, CNN coursework |
| Strong technical communication | Himode documentation and weekly meetings |
| Plus: ML projects in industry or academia | Himode, NATO, TabPFN, thesis |
| Plus: optimising compute kernels (CUDA, Triton) | **Not met.** Has used CUDA and ROCm GPUs but not written kernels |
| Plus: hardware-aware performance optimisation of models | **Partly.** GPU memory budgeting (vLLM memory share, cache release in the backward pass), out-of-memory debugging, adapter swapping in SGLang |
| Plus: the ML stack from model to hardware | **Partly.** Models and serving engines on NVIDIA and AMD GPUs. No NPU or CPU-level work |
| Analysing ML workloads and model internals | TabPFN: attention extracted from two transformer models |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills:

- Profile: PyTorch on CUDA and ROCm, GPU memory budgeting and out-of-memory debugging, analysis of model
  internals, numerical optimisation, Python and C++.
- Himode leads with the systems side: training on NVIDIA and AMD, the memory-share work, the 64 GiB failure,
  the SGLang backend.
- Projects: NATO (transformers, held-out validation), TabPFN with the attention numbers (model internals),
  CNN coursework, the C++ password manager.
- Education names both optimisation courses, the programming course, Numerical Analysis and Linear Algebra.
- Skills add a "GPU and systems" row.
- Left out: the RAG assistant, MCP server, live stock prices, forecasting, tutoring.

## Notes

- Biggest gaps: no kernel work (CUDA, Triton), no hardware design, a degree outside CS or EE.
- My wording, for Douglas to check:
  - Profile: "including GPU memory budgeting and out-of-memory debugging for large language models".
  - Letter: "understanding what a model actually computes is part of that".
  - Letter: "I would be glad to relocate to Lund" (Douglas prefers Stockholm roles).

## Log

- 2026-11-24: created, CV built (one page), transcript copied
- 2026-11-24: cover letter written and built (one page)
