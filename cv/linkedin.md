# LinkedIn profile text

Copy-paste text for each LinkedIn section, matching the CV. The text inside the
code blocks is plain text with "•" bullets, which LinkedIn keeps as typed.

Before editing: Settings → Visibility → turn off "Share profile updates with
your network" if the edits should not be announced.

## 1. Headline

Profile → pencil icon next to the name.

```
MSc Mathematical Statistics (Statistical Learning and AI) | Machine Learning | Quantitative Research | Graduating Jan 2027
```

## 2. About

Profile → Add section → About.

```
Master's student in mathematical statistics at the University of Gothenburg, specialising in statistical learning and AI. Graduating in January 2027.

Thesis on reinforcement learning for equity portfolio allocation, written with Himode and currently in paper trading.

Experience in quantitative research (gradient boosting, LLM fine-tuning, reinforcement learning) and four years in public-sector finance operations.
```

## 3. Experience

### Quantitative Researcher, Himode (Jun 2026 – Aug 2026)

Replace the current description.

Plejd is not named here, since the profile is public (Douglas, 2026-12-01). The CVs name it.

```
Summer position at Himode, an investment startup.
• Researched whether Swedish company news carries tradeable information, from data preparation in PostgreSQL to model training and evaluation.
• Built a reinforcement learning pipeline (GRPO, LoRA) that fine-tunes language models to produce trading signals from news.
• Developed gradient-boosted classifiers and backtests in Qlib and LEAN.
• Presented the findings to the founder, a C-suite executive at another company: which ideas held up and which did not.
```

Skills to attach: Python, PyTorch, Reinforcement Learning, Large Language Models (LLM), PostgreSQL.

### Financial Assistant, Partille kommun (Jan 2022 – Apr 2026)

Replace the current description.

```
Part-time alongside studies, full-time during summers.

• Processed the municipality's outgoing payments and invoices for several administrations.
• Managed accounting for the municipal financial investments (about SEK 1 billion in mutual funds).
• Built Power BI reports on IT purchasing costs and evaluated OCR-based invoice extraction in Python.
```

Skills to attach: Accounting, Accounts Payable, Microsoft Power BI, Microsoft Excel.

### Earlier positions

No change needed.

## 4. Volunteering

Profile → Add section → Additional → Volunteer experience.

- Organisation: Sankt Per preschool
- Role: Volunteer Mathematics Tutor
- Cause: Education
- Start: 2026, currently volunteering

```
Non-profit one-to-one mathematics tutoring for a gifted child in weekly Friday sessions, held remotely.
```

## 5. Education

### University of Gothenburg, Master's degree (Sep 2025 – Jan 2027)

Change "Field of study" from Mathematics to Mathematical Statistics, then
replace the description.

```
Specialisation in statistical learning and AI. Final semester completed at 225% of the full-time study pace.

Thesis: Risk-Adjusted Reinforcement Learning for Dynamic Equity Portfolios Under Realistic Trading Costs, written with Himode.

Selected courses: Deep Machine Learning, Applied Machine Learning, Statistical Learning for Big Data, Computational Methods for Bayesian Statistics, Nonlinear Optimization, Large-Scale Optimization, Financial Time Series, Statistical Learning with Regression Models, Data Science for Biomedicine, Databases.
```

### University of Gothenburg, Bachelor's degree (Sep 2022 – Jun 2025)

```
Thesis: Low-rank Matrix Completion Using Two Different Algorithms. Recovered missing ratings by exploiting patterns between observations, and developed an adaptive stabilising parameter that reduced initial errors tenfold on the Netflix dataset.

Selected courses: Probability Theory, Foundations of Probability Theory, Statistical Inference, Multivariable Analysis, Linear Algebra, Numerical Analysis, Discrete Mathematics, Introduction to Data Science and AI.
```

## 6. Projects

Profile → Add section → Recommended → Add projects. One entry per project.

### Master's thesis: Risk-Adjusted Reinforcement Learning for Dynamic Equity Portfolios Under Realistic Trading Costs

- Associated with: University of Gothenburg
- Dates: 2026 – Jan 2027

```
• Developed a reinforcement learning (PPO) portfolio allocator for Swedish equities with a permutation-equivariant actor-critic, point-in-time data and a dynamic investment universe, in which every decision incurs commissions, spreads and market impact. An hourly execution engine reconciles exactly against QuantConnect's LEAN.
• Over 348 weekly decisions (2019 to August 2025), the selected model returns 18.1% per year against 12.9% for the index, at an information ratio of 1.13 after all costs; on a 57-week holdout it returns 24.9% against 22.0%.
• Stock selection is statistically significant in development (five-factor alpha of 5.8% per year) and survives a deflated Sharpe ratio correction for model search.
• The strategy is now in live paper trading at IG, with automated weekly scoring, order planning and reporting.
```

### NATO NCIA Counter-Drone Data Challenge

- Dates: 2026 (results pending)

```
• Currently ranked 15th of 79 entrants, ahead of several defence contractors.
• Built a multi-sensor fusion system that combines radar, RF, EO/IR, acoustic and cyber sensor reports into a single air picture of small drones: tracks with position, uncertainty, classification and identity.
• Combined classical tracking and state estimation with gradient-boosted and transformer models, validated with leave-one-scenario-out.
```

### Multi-Agent RAG over Swedish Company Disclosures

- Dates: 2026
- Link: https://github.com/douglasf01/Swedish-Disclosure-RAG (live demo: https://disclosures-api-bgfm7xmzdq-lz.a.run.app)

```
• Built and deployed an assistant that answers questions about Nasdaq Stockholm companies from press releases, financial reports and insider trades. A supervisor sends each question to the specialist agents it needs (two use hybrid search, one writes SQL) and a final agent merges their findings into one answer with sources.
• Visualised every answer as a clickable diagram of the agents that were queried, showing the question each one got, its searches or SQL with what they returned, and the time and tokens of each step.
• Enforced in code that every claim cites a retrieved source and that no agent sees anything published after the question's date. On 32 labelled test questions the system answered all 25 answerable ones with no date leaks.
• Runs on Google Cloud Run with new data ingested twice every weekday, BigQuery and infrastructure defined in Terraform, with 69 unit tests run in CI.
```

Skills to attach: Python, Large Language Models (LLM), Retrieval-Augmented Generation (RAG), LangGraph, Google Cloud Platform (GCP), Terraform.

### Do TabPFN and TabICL Attend Like k-Nearest Neighbors?

- Associated with: University of Gothenburg
- Dates: 2026
- Link: https://github.com/douglasf01/TabPFN-TabICL-vs-KNN

```
• Team course project in Deep Machine Learning (Chalmers / University of Gothenburg) testing whether tabular foundation models behave like a learned nearest-neighbour classifier, on five imbalanced OpenML datasets with eight seeds each.
• Extracted test-to-train attention from the model internals: the most attended rows overlap with the nearest neighbours far above chance (35% vs 1.5% for TabPFN), yet those neighbours receive under 11% of total attention.
• Showed that restricting the context to the nearest neighbours lowered accuracy in all 40 tested settings: the models exploit locality but are not merely KNN.
```

### Live Stock Prices

- Dates: 2026
- Link: https://github.com/douglasf01/Live-Stock-Prices

```
• Built an end-to-end real-time pipeline: a Node server decodes Yahoo Finance's protobuf WebSocket stream, stores prices in SQLite and pushes them to browsers over its own WebSocket with a typed message protocol shared by both sides.
• Implemented a React dashboard with watchlist, sparklines and live charts, and automatic reconnection with backoff.
```

### Optional extras

Shorter one-paragraph versions, if more projects are wanted.

```
CLI Password Manager (C++17, Crypto++): command-line password vault encrypted with AES-256-GCM, with keys derived by PBKDF2-HMAC-SHA256 (600,000 iterations), atomic file writes and a documented threat model.
https://github.com/douglasf01/CLI-Password-Manager
```

```
DB Schenker Shipment MCP Server (Python, Playwright): built for the Sendify Code Challenge 2026, a Model Context Protocol server that lets an LLM assistant look up shipments by driving a headless browser against the public tracking site and returning structured tables.
https://github.com/douglasf01/DB-Schenker-Shipment-MCP-Server
```

```
Multi-Asset Time Series Forecasting (Python, statsmodels, arch, scikit-learn): team course project that found a one-day lead-lag effect between seven related price series, built 200-day forecasts by GARCH filtered historical simulation with intervals checked in a rolling backtest, and filled gaps using the other series.
https://github.com/douglasf01/Financial-Time-Series-Forecasting
```

## 7. Skills

Profile → Skills → "+". LinkedIn suggests its own names as you type; pick the
closest match. Pin the first three.

1. Python
2. Machine Learning
3. Statistics
4. PyTorch
5. Reinforcement Learning
6. Large Language Models (LLM)
7. SQL
8. PostgreSQL (already listed)
9. R
10. scikit-learn
11. Time Series Analysis
12. Bayesian Statistics
13. Quantitative Research
14. Backtesting
15. MLflow
16. Docker
17. Kubernetes
18. Git
19. Linux
20. C++
21. Java
22. TypeScript
23. React.js
24. SAS
25. Microsoft Power BI
26. Accounting
27. Retrieval-Augmented Generation (RAG)
28. LangGraph
29. Google Cloud Platform (GCP)
30. Terraform

## 8. Other

- Languages (Add section → Additional → Languages): Swedish, native or
  bilingual; English, full professional proficiency.
- Custom URL (Public profile & URL, top right of the profile): for example
  `linkedin.com/in/douglasfernstedt`. If changed, update the link in
  `sections/header.tex`.
- Featured (Add section → Recommended → Featured): link to
  https://github.com/douglasf01, and the thesis PDF once it is public.
