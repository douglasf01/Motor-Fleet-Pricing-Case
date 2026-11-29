# Jane Street: Machine Learning Researcher

- Link: https://www.janestreet.com/join-jane-street/position/8576931002/
- Location: London
- Team: Machine Learning (Trading, Research, and Machine Learning)
- Deadline: none stated
- Contact:
- Interview process: Zoom rounds, then onsite in London; see the interview guide section below

## Ad

Full text from the listing, printed 2026-11-10 (PDF in `pdf_prints/`). The
listing sits under "Students and new grads".

> **About the Position**
>
> We're looking for smart and curious individuals to join our growing team and
> drive our ML work.
>
> On our Machine Learning team, you'll build the deep learning models that
> power our trading strategies, supported by our rapidly growing computing
> cluster with tens of thousands of high-end GPUs. Trading poses unusual
> challenges (large models and nonstationary datasets in a competitive
> multi-agent environment) that force us to search for novel techniques.
>
> At Jane Street, our researchers, engineers and traders sit a few feet away
> from each other and work together to train models, architect systems and run
> trading strategies. Depending on the day, we might be diving deep into market
> data, tuning hyperparameters, debugging distributed training performance or
> studying how our model likes to trade in production.
>
> We'll rely on your in-depth knowledge of the machine learning landscape and
> understanding of a variety of approaches (drawn from LLMs, image models, RL
> agents, recommendation systems or classical ML methods) to shape the future
> of ML at Jane Street. You'll train models for the next generation of our deep
> learning-based trading strategies, and build the fundamental understanding we
> need to tackle new markets and situations. You'll also be hiring new
> colleagues, attending conferences and teaching techniques to teammates, all
> of which we consider to be real and impactful parts of the job.
>
> **About You**
>
> If you've never thought about a career in finance, you're in good company.
> Many of us were in the same position before working here. If you have a
> curious mind and a passion for solving interesting problems, we have a
> feeling you'll fit right in. There's no fixed set of skills we are looking
> for, but you should bring:
>
> - Practical experience working on empirical ML problems
> - The ability to apply logical and mathematical thinking to all kinds of
>   problems
> - Intellectual curiosity and excitement about state-of-the-art research
>   across many ML problem domains
> - Fluency with a versatile set of models and tricks
> - The hands-on coding skills needed to rapidly implement and iterate on your
>   ideas, in Python and your favourite ML framework
> - An eagerness to ask questions, admit mistakes and learn new things
> - Fluency in English
>
> If you'd like to learn more, you can read about our interview process and
> meet some of the team.

## Background: the ML team page

From "Machine Learning :: Jane Street" (PDF in `pdf_prints/`).

- They describe the firm as "a research lab with a trading desk attached to
  it" and say they believe deep learning is the future of quantitative trading.
- The challenges they name:
  - market data is mostly noise, and arrives fast enough to need ultra-low
    latency systems;
  - the data is "regime-y": frequent structural changes from events such as
    pandemics, elections and new regulations;
  - their own actions influence the data they are modelling.
- Scale: tens of thousands of high-end GPUs, over an exabyte of storage, about
  $400 billion traded daily.
- Day to day: market data, hyperparameter tuning, debugging distributed
  training, studying the model's trades in production. They build on current
  papers in LLMs, computer vision and RL, and design their own architectures.
- Three ML roles: Researchers (methods and models), Research Engineers (tools)
  and Performance Engineers (speed and training loops). This application is
  for Researcher.
- Also offered: ML internships and a Graduate Research Fellowship.
- Their public material worth a look before interviews: blog posts on
  positional encodings, a neural network puzzle, and visualising
  piecewise-linear networks.

## Background: the two podcast episodes

From the "Signals and Threads" transcripts in `pdf_prints/`. Neither episode
describes the interview format or lists hiring criteria; the points below are
what the speakers say about the work and the habits they value.

**Finding Signal in the Noise: Machine Learning and the Markets** (Ron Minsky
with In Young Cho, who leads much of the ML research work)

- Noise is the defining problem. Her picture: like language modelling, but with
  "one unit of useful data and 99 units of garbage". Methods from school and
  papers often "just don't work".
- Markets adapt: regularities get traded away ("the anti inductive property of
  markets"), and regimes shift after crises.
- Evaluation discipline: be "very careful about the number of hypotheses that
  you test", keep strict held-out data, and "being sloppy with data science is
  fatal". Many people testing similar ideas can leak information.
- Predictions are half the job: "the battle is only halfway done" until the
  belief is expressed in the market and executed reliably.
- Data hygiene: survivorship bias ("a classic trap"), corporate actions, ticker
  changes. Mantra: "trust but verify".
- Match model complexity to the data; priors still matter where data is scarce.
- People are expected to understand every stage well enough to implement the
  model from scratch, and to want models that "make sense".
- She joined knowing no quantitative finance and found the interviews
  "extremely challenging".

**The Uncertain Art of Accelerating ML Models** (Ron Minsky with Sylvain
Gugger, ML infrastructure; formerly fast.ai and Hugging Face)

- Most researchers use PyTorch. His job is making their training faster:
  profiling, removing hidden CPU-GPU syncs, compiling, mixed precision, custom
  kernels.
- The two things he finds hardest to teach: empirical humility ("no one knows
  anything about machine learning", try it and measure) and reproducibility
  ("save absolutely everything down to the revision of the code").
- Market models decay because "the market has reacted", unlike a language
  model, so new modelling strategies are always needed.
- For text and image data they fine-tune published models; the edge is in
  choosing the data and integrating it into trading decisions.

## Background: the interview guide

From "Machine Learning Research: Interview Guide" (PDF in `pdf_prints/`).

**Format**

- A few Zoom interviews first, then in-person interviews in the office applied
  to (London).
- The core is ML problem-solving on "tricky deep learning problems": applying
  techniques in slightly unusual settings, handling unexpected constraints and
  catching subtle bugs. They want first-principles thinking, not textbook
  answers.
- It is hands-on: you make ideas precise, write code to implement them, get a
  working model, then iterate based on the experiment results.
- Any deep learning library is fine. They mostly use PyTorch, and say not to
  pick it just to please them. Looking up syntax during the interview is
  allowed.

**Other interview types** (mostly onsite; a coding round may be on Zoom)

- Coding: like a software engineering interview, but with less weight on
  clever algorithms and more on clear, well-organised code.
- Data analysis and exploration: data quality, feature building and
  statistical reasoning.
- A deep dive into your previous research.

**What they look for**

- What it would be like to work together day to day. How you reason matters
  more than any single final answer.
- Justifying choices: why this model, loss function or hyperparameter value;
  which hypothesis to investigate next; how a result changes the next step.
- Where several answers are good, why you picked one. They want to hear the
  alternatives even if there is no time to try them.
- If you have experience in an area they care about, they will probe it
  harder. Ideas from recent research (architectures, optimisations) are
  welcome.
- Questions outside your expertise are expected and "totally fine".

**Their advice on preparing**

- Brush up on standard deep learning models and techniques.
- Practise writing code to train and improve models; they suggest Kaggle
  challenges.
- For the coding round, read their "Preparing for a Software Engineering
  Interview" guide (not saved here).

## Interview preparation

Themes from the ad and background material, with the part of your work that
answers each. Be ready to explain every one in detail.

| Theme | Your evidence | Likely follow-up |
| --- | --- | --- |
| Out-of-sample discipline, multiple testing | Sealed holdout, deflated Sharpe ratio correction | How many configurations were tried before the holdout was opened? Why was the stop rule added afterwards, and how is that reported? |
| Low signal-to-noise | A small but significant stock-selection signal; 40 seeds per configuration | How do you tell a real effect from seed noise? |
| Non-stationarity, regimes | Seven walk-forward folds, three-year training window, the 2016 to 2018 sample | How did performance vary by year? Why three years of history? |
| Data hygiene | Point-in-time data, historical universe membership, corporate actions | How was the universe built? What happens to a delisted stock? |
| Prediction to tradeable strategy | Costs and market impact in the reward, hourly execution, LEAN reconciliation, capacity up to SEK 100 million, paper trading | Where does the return go as the book grows? |
| Structural priors versus scale | Permutation-equivariant actor-critic | Why equivariance? What did it buy over a plain network? |
| Reproducibility | Recorded seeds, configuration and code version; frozen holdout code | How would someone else rerun a result? |
| PyTorch and GPU fluency | Multi-GPU training at Himode (H100, ROCm), vLLM | What kind of parallelism? Mixed precision? How did you profile it? |
| Text as a trading input | GRPO and LoRA fine-tuning of LLMs on news | How did the model output feed a decision? What went wrong? |
| Empirical humility | Negative results documented at Himode; holdout reported as it came out | What did not work, and what did you learn from it? |

### Preparation plan

In order of how much each is likely to matter, given the interview guide:

1. **Timed model-building in PyTorch.** The main interview is building a model
   live and iterating on results. Practise from an empty file: data loader,
   model, training loop, evaluation, then two or three improvement rounds,
   saying aloud why each change is next. Most of your recent training code sat
   inside larger pipelines, so do this without your own scaffolding.
2. **Debugging practice.** They mention catching subtle bugs. Rehearse the
   usual suspects: wrong tensor shapes that broadcast silently, missing
   `model.eval()`, leakage between train and validation, a loss that does not
   match the output layer, learning rate off by orders of magnitude.
3. **Deep learning fundamentals from first principles.** Be able to derive and
   explain, not recite: attention and positional encodings, normalisation
   layers, residual connections, optimisers and schedules, regularisation,
   common loss functions and when each is wrong.
4. **The research deep dive.** The thesis is the obvious subject. Prepare a
   five-minute version and expect "why" at every choice: PPO over
   alternatives, the equivariant architecture, the reward design, the
   three-year window, the stop rule added after the holdout. The table above
   lists likely follow-ups.
5. **Data analysis round.** Your statistics background is the strength here.
   Practise exploring an unfamiliar dataset aloud: checking quality first,
   then features, then what a result does and does not show.
6. **Coding round.** Clear, well-organised Python over clever algorithms.
   Read their software engineering interview guide.

Also worth reading: their public blog posts (positional encodings, the neural
network puzzle).

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Practical experience with empirical ML problems | Thesis (40 seeds, walk-forward folds, sealed holdout), Himode, NATO challenge |
| Logical and mathematical reasoning | MSc Mathematical Statistics, BSc Mathematics, both theses |
| Curiosity about state-of-the-art research across ML domains | TabPFN/TabICL attention study, GRPO on LLMs |
| Fluency with a range of models and techniques | RL (PPO, GRPO), LLM fine-tuning, transformers, gradient boosting, Kalman filtering, HMC |
| Python and an ML framework, rapid iteration | Python and PyTorch throughout; multi-GPU training |
| Willingness to ask questions, admit mistakes, keep learning | Documented negative results at Himode; the holdout reported honestly |
| Fluency in English | Skills section |

No finance background is required, so the CV leads with ML and research, not
with finance.

## How the CV was tailored

- One page, education first, serif burgundy style.
- Thesis merged into the MSc entry and written for an ML reader (architecture,
  rewards, evaluation protocol).
- Partille and the tutoring reduced to one line each; earlier jobs and the web,
  C++ and Java projects removed. Tutoring is kept because the ad counts
  "teaching techniques to teammates" as part of the job.
- Phone number in international format.
- After reading the background material: the thesis entry now states how
  look-ahead and survivorship bias were limited and that runs are reproducible,
  since both episodes stress evaluation discipline and reproducibility.
- Job-specific files in this folder: header, summary, msc, bsc, himode,
  partille, tutoring, nato, tabpfn, skills.

## Log

- 2026-11-10: created
- 2026-11-10: CV drafted, not yet sent
- 2026-11-10: full ad text and background notes added; CV adjusted
- 2026-11-10: interview guide added, with a preparation plan
- 2026-11-10: final check before sending: facts verified against the thesis and repos; alpha claim limited to development; section titles and icons now extract as clean text
- 2026-11-10: applied (sent via Jane Street portal with CV and additional-info text)
