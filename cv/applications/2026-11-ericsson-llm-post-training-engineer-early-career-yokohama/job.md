# Ericsson: LLM Post-Training Engineer (Early Career Program, Yokohama)

- Link: not recorded. The ad text was saved by Douglas as a text file.
- Req ID: 793035
- Location: Yokohama, Japan
- Deadline: not stated in the saved text
- Contact: none given
- Team: AI Accelerator, BNEW SAN (customer support and network deployment)

## Process notes

- The 18-month Early Career Program, with three rotations, one of them
  international. The ad says the track is Innovate and that professional
  experience with LLMs is not required.
- Work in Japan needs a visa for a Swedish citizen. The saved text says
  nothing about sponsorship or about Japanese language skills. The letter
  states that a work visa would be needed.
- Fifth Ericsson application on the same day. The others: early career Data
  & AI Engineer, junior AI developer in Ottawa, graduate role in Germany and
  early career Telecom Data Scientist in Stockholm. The CVs and letters
  describe the same work and should not contradict each other.
- The ad is in English, so the CV and the letter are in English.

## Ad

Text as saved by Douglas on 2026-11-12 (`pdf_prints/japan_rl.txt`), without
the closing company text.

> Job ID
> 793035
> Join our Team
> About this opportunity
>
> Ericsson’s Early Career Program is an 18-month journey for you who are recently graduated or have up to five years of relevant experience. Through three rotations, including one international and market exposure, you will tackle challenges that matter, work alongside people who expect you to contribute, question, and move things forward.
>
> The Innovate track is designed for you who are driven by building what’s next. You’ll rotate across Research, Product Development, Data, and AI  contributing to solutions that don’t just support the business but move it forward.
>
> This isn’t a programme where you sit on the sidelines. From day one, you’re hired into a role, trusted to contribute, supported to grow, and expected to make an impact. Find out more about the Early Career program here.
>
> Your journey within the Early Career Program will start as a LLM Post-Training Engineer at BNEW SAN AI Accelerator!
>
> The AI Accelerator within BNEW SAN is transforming Customer Support and Network Deployment with agent-centric AI. As an LLM Post-Training Engineer, you’ll help adapt foundation models for telecom use cases through fine-tuning, alignment, and data work—making AI agents more reliable and useful while supporting the journey toward autonomous network operations.
>
> What you will do
> Working with experienced engineers and domain specialists, you’ll contribute to the areas below and grow your ownership over time.
>
> Domain Knowledge Injection via Fine-Tuning
>
> Contribute to developing and running supervised fine-tuning (SFT) pipelines that adapt base LLMs with domain knowledge for Customer Support and Network Deployment use cases.
> Experiment with parameter-efficient fine-tuning techniques—including LoRA, QLoRA, and adapter-based methods—and help evaluate trade-offs in model quality, compute, and latency.
> Work with the AI & Domain Specialist and AI Data & Integration Engineer to review fine-tuning datasets for quality, domain coverage, and training-ready formats.
> Help document and organize fine-tuned model variants, adapter checkpoints, and training configurations to support reproducibility and model lifecycle management.
> Policy-Reward Training & Alignment
>
> Support experiments with policy-reward training approaches, including methods such as GRPO and SAPO, with guidance from experienced teammates.
> Help prepare and evaluate reward signals and preference datasets that capture domain-specific quality—including correct, safe, and operationally appropriate behavior in telco contexts.
> Contribute to improving alignment strategies by reviewing evaluation results and production feedback with the team.
> Keep up with post-training research and share promising techniques for the team to assess.
> Automatic Dataset Curation & Synthetic Data Generation
>
> Contribute to building and maintaining data-curation pipelines by helping source, filter, deduplicate, and format datasets for SFT and reward training.
> Help develop and evaluate synthetic-data approaches to create diverse training examples where real-world data is limited, sensitive, or imbalanced.
> Work with domain experts to review synthetic examples for quality and relevance to real telco operational scenarios.
> Help develop and run data-quality checks that maintain dataset integrity through curation and generation.
> Training Run Management & Experiment Tracking
>
> Support training runs by helping configure jobs, schedule and monitor workloads, and manage GPU resources.
> Maintain clear experiment records with training configurations, dataset versions, evaluation results, and model artifacts to make results reproducible.
> Track and summarize key training metrics—such as loss curves, reward trends, benchmark scores, and alignment quality—for the AI System Architect and engineering team.
> Work with experienced teammates to investigate training instability, overfitting, and performance bottlenecks, and help test potential improvements.
> The skills you bring
> We welcome early-career candidates and do not require professional experience in LLMs or model training. We are especially interested in candidates who have explored how to train large language models through academic work, research, projects, internships, or self-directed learning.
>
> Must-have
>
> Foundational knowledge of machine learning, data science, or natural language processing, and a strong interest in training large language models.
> Programming skills in Python, with a careful and curious approach to experimentation, data, and model evaluation.
> A collaborative mindset and the ability to communicate ideas and learn alongside technical and domain-specialist teammates.
> Nice to have
>
> Academic or research experience focused on large language models or model training, including fine-tuning or post-training. Experience with SFT or parameter-efficient methods such as LoRA is a plus.
> Hands-on experience with LLMs through coursework, research, projects, or internships—even if not gained in a professional role.
> Familiarity with preference optimization or reinforcement learning approaches such as DPO, PPO, or GRPO or an interest in learning related approaches such as SAPO.
> Exposure to training-data curation, synthetic data, experiment tracking, model evaluation, or GPU-based training.
> Interest in telecommunications, RAN, or network operations.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Foundations in ML, data science or NLP; interest in training LLMs | Profile; Himode; MSc in mathematical statistics |
| Python, careful experimentation and evaluation | Himode journals; thesis evaluation with seeds and folds; skills rows |
| SFT pipelines | Himode first bullet |
| Parameter-efficient fine-tuning: LoRA, QLoRA, adapters | LoRA at Himode. QLoRA: 4-bit base model with LoRA in the SFT pipeline, confirmed by Douglas |
| Policy-reward training: GRPO, SAPO; reward signals | GRPO at Himode, with reward functions written by Douglas. Not SAPO |
| Preference optimisation or RL: DPO, PPO, GRPO | PPO in the thesis; GRPO at Himode. Not DPO |
| Dataset curation and data-quality checks | Himode event datasets from PostgreSQL. Curation as such is only partly shown |
| Synthetic data generation | For sensor data, not for LLMs: synthetic encounters built from real drone tracks in the NATO challenge (`diagnostic/variants/arch_synth.py` in the private repository). In the letter |
| Training runs, GPU resources, experiment tracking | Himode second bullet: H100 and ROCm GPUs, MLflow, Hugging Face Hub |
| Organising adapter checkpoints and configurations, reproducibility | Hugging Face Hub for adapters; journals; reproducible thesis runs |
| Model evaluation | Disclosure project evaluation set; thesis; vLLM inference for evaluation |
| Interest in telecom, RAN or network operations | NATO challenge with radar and RF data as the nearest. Stated in the letter |

Not covered: DPO, SAPO, synthetic data for language models, and telecom. Nothing
in the source material supports these, so they are left off the CV, and the
letter names them. Facts about the Himode work were checked on 2026-11-12
against the READMEs of the two company repositories (the SFT pipeline with
LoRA through PEFT and MLflow, and the branch with GRPO on top of a trained
adapter, the reward functions and the experiment journals).

## How the CV was tailored

Written for this role, with parts from the Stockholm Ericsson version;
differences:

- Experience comes before Education, because the Himode summer is the
  closest match in any application so far.
- Himode has four bullets: the SFT plus GRPO pipeline and the reward
  functions; the training runs and tooling; the journals and datasets; the
  gradient-boosted comparison.
- Profile leads with post-training of language models.
- Thesis cut to the PPO agent, its reward and its evaluation. The return
  figures are left out.
- Projects, one bullet each: the disclosure agents and their evaluation set;
  TabPFN as work on model internals; NATO for transformer training.
- Skills: an "LLM training" row first and an "Experiments" row.

## Open points

- Visa and language: see process notes. To be checked by Douglas in the full
  ad before sending.
- Cover letter drafted (`cover-letter.tex`, built to
  `Cover_Letter_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt`); to
  be read and adjusted by Douglas. Start in February 2027 is carried over from
  the other letters.
- "Wrote the reward functions" is confirmed: `reward_functions_grpo.py` and
  `rl_grpo.py` are on the branch `douglasf_rl`, where every commit is by
  Douglas (checked 2026-11-12).
- QLoRA: confirmed by Douglas on 2026-11-12 that he did this work. The
  team's SFT script loads the base model in 4-bit with bitsandbytes
  (`load_in_4bit`, used in the Gemma 27B config). Now named in the skills
  row, the Himode entry and the letter.
- The CV says "multi-GPU training" on H100 and ROCm machines, as the master
  CV does. The Optiver notes say the ROCm machine was a single GPU. Check.
- The letter calls Himode an investment firm, as the sent Nordea letter does.
- No link recorded. Add it here and to the tracker.

## Log

- 2026-11-12: created
- 2026-11-12: CV and cover letter drafted, not yet sent
- 2026-11-12: QLoRA removed from the letter's list of things not done; reward functions confirmed against the repository
- 2026-11-12: QLoRA added to the CV and the letter after Douglas confirmed it
- 2026-11-12: letter now describes the synthetic encounters from the NATO challenge instead of saying no synthetic data was generated
- 2026-11-12: applied (sent with CV and cover letter)
