# CERN: Machine Learning Engineer

- Link: https://careers.cern/jobs/te-dps-aim-2026-223-ld/ (reference TE-DPS-AIM-2026-223-LD)
- Location: Geneva, hybrid. TE department, CAFEIN federated AI platform (UMBRELLA, AIM-SAFE)
- Deadline: 2026-12-12, 23:59 Geneva time
- Ideal start: 2027-05-01. Contract 41 months, grade range 6 (benchmark job: Computing Engineer)
- Contact: none given
- Documents: CV (English or French), plus any document considered relevant
- Language: the ad is in English and asks for the CV in English or French

## Process notes

- Checked against the tracker on 2026-11-24: not applied to before.
- The only required document is the CV. Anything else relevant may be attached. A cover letter has not been written.
- Requires citizenship of a CERN Member State or Associate Member State. Sweden is a Member State.
  People who have held a CERN staff contract before are not eligible.
- Online application takes about 15 minutes.

## Ad

The full ad is in `pdf_prints/` (printed 2026-11-24). Summary:

- Develop and test federated learning software and algorithms. Privacy-preserving techniques
  (differential privacy, homomorphic encryption).
- Tools for data ingestion and for assessing the quality of data and images.
- ML experiments in Python (TensorFlow, PyTorch, scikit-learn), statistical EDA and visualisation.
- Benchmark state-of-the-art methods. Optimise federated learning for utility, communication, energy and scale.
- IoT-based federated learning architectures.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Experience developing and deploying federated learning in real environments | Not met. Nothing federated on the CV |
| Federated learning techniques: aggregation, communication, security, privacy | Not met directly. Optimisation courses (Large-Scale, Nonlinear) are the nearest |
| Network security: certificates, encryption, access control, authentication | Partly. Password manager (AES-256-GCM, PBKDF2, threat model). TLS only in the skills row |
| Coordinating or technically leading ML deployments | Partly. Disclosure RAG deployed on Cloud Run, thesis strategy in live paper trading. No leading |
| Git and GitLab, software life-cycle | Git, GitHub Actions CI, pytest. No GitLab |
| Python and a deep learning framework | PyTorch and scikit-learn throughout (Himode, NATO, TabPFN) |
| Health-care data analysis (asset) | Data Science for Biomedicine, with its labs named in the MSc courses |
| Master's degree in ML, CS, data science or related | MSc Mathematical Statistics, statistical learning and AI, Jan 2027 |
| Data ingestion and data/image quality | NATO: declutter stage, sensor error maps. Partille: OCR invoice extraction |
| ML experiments, benchmarking | Himode (LLM vs CatBoost, MLflow), TabPFN (40 settings, eight seeds) |
| EDA and visualisation | Statistics row, Power BI at Partille |
| Testing, diagnosing and optimising software | Himode out-of-memory fixes, tests in RAG, TabPFN and password manager |
| Administration of computing systems | Linux, Docker and Kubernetes in the skills row (home cluster cut for space) |
| Documentation, knowledge transfer, coaching | Himode: documented experiments, weekly progress to the team |
| English, commitment to learn French | Languages row. French goes in a letter, if one is sent |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills:

- Profile: ML experiments in PyTorch, encrypted storage and a deployed cloud service. Ends with
  Swedish citizenship (CERN Member State) for the eligibility check.
- Himode: three bullets (RL pipeline benchmarked against CatBoost, GPU training with tracking and
  documentation, the memory debugging). Qlib/LEAN and SGLang left out.
- Partille: one bullet, payments, OCR extraction and Power BI.
- Projects: NATO (two bullets), password manager, the RAG system and TabPFN (one bullet each).
- Education: the thesis is one bullet under the MSc. The biomedical labs (ANCOVA, mixed models,
  survival analysis, clinical trial power, MSA680) appear in brackets after Data Science for Biomedicine.
- Skills: a new Security row. Quant tooling and finance rows removed.
- Left out to fit one page: tutoring, the statistics coursework entry, the home cluster, the separate
  thesis entry, BSc courses. Also forecasting, live stock prices, MCP server, applied ML coursework,
  drawing program, earlier jobs, freestanding courses, upper secondary school.

## Notes

- The main gap is federated learning itself, which is the core of the role. A cover letter could
  say so and point to the optimisation courses and the encryption work.
- My wording, for Douglas to check:
  - Profile: "Built encrypted storage and a deployed cloud service".
  - MSc: "Data Science for Biomedicine (survival analysis, mixed models, clinical trials)".

## Log

- 2026-11-24: created, CV built
- 2026-11-24: cut to one page
- 2026-11-24: message to the hiring team written (form-answer-message-to-hiring-team.txt)
- 2026-11-24: motivation answer written (form-answer-motivation-1440.txt)
- 2026-11-24: ML project answer written (form-answer-ml-project.txt)
- 2026-11-24: network security answer written (form-answer-network-security.txt), IAM details checked in the RAG repo infra/*.tf
- 2026-11-24: privacy-preserving ML question answered No (form-answer-privacy-ml.txt)
- 2026-11-24: sensitive data answer drafted (form-answer-sensitive-data.txt), Partille wording to be confirmed
- 2026-11-24: applied (sent via careers.cern with CV and the form answers in the folder (message, motivation, ML project, network security, privacy ML: No, sensitive data))
