# Linköpings universitet (NAISS): AI-applikationsexpert till Sweden AI Factory (Linköping)

- Link: https://web103.reachmee.com/ext/I011/853/main?site=6&validator=c5f766a55eafbb016232008485a24b49&lang=SE&rmpage=job&rmjob=30333&rmlang=SE
  (Reachmee, job 30333)
- Reference: **LiU-2026-05358**
- Deadline: **2027-01-07**. Applications after the deadline are not considered
- Apply: the "Ansök" button on the ad, **with CV and ansökningsbrev**
- Contacts: Rossen Apostolov, Director of the Swedish AI Factory (rossen@naiss.se); Joel Hedlund, NAISS Data Science
  director (+46 13 28 24 23, joel.hedlund@liu.se); Nina Gennebäck, coordinator (nina.genneback@liu.se)
- Employer: Linköpings universitet, as host of NAISS. Sweden AI Factory is run by NAISS with RISE, part of the EU's AI
  Factories (EuroHPC)
- Form: fixed-term, one year, full time, title Applikationsexpert. Up to five positions. Start by agreement. Up to 40 %
  remote. Place: Campus Valla, Linköping
- The position may be placed in a security class, with a security vetting and register check before a decision
- Language: the ad is in Swedish, so the CV is in Swedish (`--lang sv`)
- Ad saved as `pdf_prints/Linköpings universitet _ AI-applikationsexperter till Sweden AI Factory_1.pdf` (print from
  2026-12-05, moved from `applications/`)

## Process notes

- First application to Linköpings universitet or NAISS (checked against the tracker 2026-12-05).
- The ad asks for a master's degree. Douglas graduates in January 2027, after the deadline (2027-01-07) but before a
  start "enligt överenskommelse". The CV gives the date plainly.
- The ad asks for an ansökningsbrev. Written 2026-12-05 at Douglas's request: `cover-letter.tex`, built to
  `Personligt_brev_Douglas_Fernstedt.pdf`, plain text in `cover-letter.txt`. "Hej," (three contacts are named, none
  as the recruiter), no date or subject line. The GPU environments at Himode, the assistant as a container with
  Terraform and tests and its README limits, Partille (users' needs), NATO (autonomous systems, 15 of 79), on 2026-12-05 the
  sentence saying Slurm was new was replaced with the Chalmers GPU clusters (Douglas), citizenship, the move and a start in February 2027. My wording, for Douglas
  to check: "Mycket av arbetet handlade om själva beräkningsmiljön", "eftersom den som ska använda ett verktyg behöver
  veta var gränserna går", "det är det första jag vill sätta mig in i tillsammans med er driftorganisation".
- Header copied from the Knowit AI folder (Göteborg). The profile ends "Svensk medborgare som flyttar till Linköping"
  (a possible security class, and the job is on campus).

## Ad (summary of the saved PDF)

Sweden AI Factory gives researchers, SMEs, startups and public agencies access to AI-optimised compute and services
such as training and support. An AI application expert helps users apply AI methods, tools and workflows to real
problems: understand their challenges and turn them into AI solutions, advise on data preparation, model development,
evaluation and deployment; contribute to pilots, demonstrations and proofs of concept; develop, deploy and maintain
reliable AI and data services in Linux environments together with the HPC operations team (containers and orchestration
such as Kubernetes or OpenShift, infrastructure as code, CI/CD, secure handling of sensitive data, troubleshooting in
network, storage and compute); write documentation, tutorials, training material and examples, and take part in
workshops; work with experts from academia, industry and the public sector. Application areas include technology and
tools, data, life science, materials science, autonomous systems and education; nobody is expected to cover all.

Requirements: a master's degree in AI, data science, engineering, applied mathematics or a related field; practical
experience of AI, machine learning, data analysis or related computational methods; experience from research,
industry, the public sector or innovation projects.

Merits: modern AI methods such as generative AI, foundation models or ML applications; HPC, cloud, data platforms or
scientific computing; one or more domains such as life science, materials science, autonomous systems, AI in the
public sector or industrial AI; developing training material, user support or collaborative projects; European
research infrastructures, EuroHPC or international collaboration; very good Swedish.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's in AI, data science, applied mathematics or related | MSc mathematical statistics, statistical learning and AI (January 2027); BSc mathematics |
| Practical experience of AI, ML, data analysis | Himode (fine-tuning on GPUs), the assistant, TabPFN, NATO |
| Experience from research, industry, public sector or innovation projects | Research: the thesis and the TabPFN study. Industry: Himode. Public sector: Partille kommun, four years |
| Support users, turn their challenges into AI solutions | Partille: found out what colleagues needed and built Power BI reports used in budgeting; evaluated OCR invoice scanning |
| Advise on data preparation, model development, evaluation, deployment | Himode pipeline (data to fine-tuned model); the assistant from data flow to deployment, evaluated on 32 labelled questions |
| Pilots, demonstrations, proof of concept | The assistant (deployed, with a live demo, though the CV does not say "demo"); the thesis now runs weekly |
| AI and data services in Linux with HPC operations; troubleshooting compute | Chalmers GPU clusters with Slurm jobs (Applied ML coursework, from Douglas 2026-12-05). Himode: multi-GPU training on H100 (Lightning AI) and AMD ROCm machines, vLLM and SGLang, memory budgeting, out-of-memory failures traced to their cause (a 64 GiB allocation) |
| Containers and orchestration (Kubernetes, OpenShift) | The assistant as a container on Cloud Run; the home server: a two-node Kubernetes cluster with Nginx over TLS. No OpenShift |
| Infrastructure as code, CI/CD | Terraform and GitHub Actions in the assistant |
| Secure handling of sensitive data | The assistant: answers must cite a retrieved source, read-only SQL, a service account per part. Not sensitive data as such: nothing more claimed |
| Troubleshooting in network and storage | **Weak.** The home cluster (Nginx, TLS) is the nearest. Not claimed |
| Documentation, tutorials, training material, workshops | Himode: every experiment documented; the assistant's README states its limits; tutoring every Friday. No workshops or tutorials for others claimed |
| Merit: generative AI, foundation models | LLM fine-tuning (SFT, GRPO, LoRA), RAG and agents; TabPFN and TabICL study (tabular foundation models) |
| Merit: HPC, cloud, data platforms | Slurm on Chalmers GPU clusters (profile, Applied ML project, skills). Multi-GPU training, Lightning AI, Google Cloud (Cloud Run, BigQuery) |
| Merit: domains | Autonomous systems: the NATO drone tracking challenge. AI in the public sector: the OCR evaluation at Partille |
| Merit: international collaboration | NATO NCIA challenge (international entrants). Nothing more claimed |
| Merit: very good Swedish | Språk row |

## How the CV was tailored

One page in Swedish, ordered Profil, Erfarenhet, Projekt, Utbildning, Kompetenser (Himode first: the GPU work and its
troubleshooting are the closest match to the HPC side of the role):

- Profile: language models trained and run on several GPUs in Linux, an AI service built with containers,
  infrastructure as code and CI/CD from prototype to production, four years in the public sector, citizenship and the
  move.
- Himode in four bullets: the fine-tuning pipeline, the GPU environments with both inference engines, the memory work
  and troubleshooting, documentation and the presentation.
- Partille in one bullet (user needs in the public sector). Tutoring (teaching).
- The assistant in three bullets: container, data flow and Terraform; the safety rules; evaluation, tests and the
  README's limits.
- The Applied ML project in one line: CNN models trained on Chalmers GPU clusters via Slurm (added 2026-12-05).
- TabPFN in one line (foundation models, research). NATO in one bullet (autonomous systems, international). The
  home Kubernetes cluster in one line (orchestration).
- MSc with the thesis title and a reproducible weekly system (the course line was cut for space on 2026-12-05). BSc
  with its thesis.
- Skills: AI, compute environments, programming, languages.

Left out: MCP server, forecasting, pricing case, statistics coursework, live stock prices, password manager, drawing
program, earlier jobs. The Plejd detail at Himode and Partille's payments were cut for space.

## Notes

- Facts checked 2026-12-05: Himode from `sv/entries/experience/himode.tex` and the English entry (AMD ROCm, the
  64 GiB allocation); the assistant against its README and `infra/*.tf` (commit f020ebb); TabPFN from
  `sv/entries/projects/tabpfn-knn.tex`; the home cluster from `sv/entries/projects/media-server.tex`.
- Before an interview: read up on how Chalmers' clusters relate to NAISS (if they were Alvis, that is a NAISS system), Apptainer/Singularity containers (common
  on HPC instead of Docker), OpenShift, and the EuroHPC AI Factories. The CV claims none of them.
- My wording, for Douglas to check:
  - Profile: "byggt en AI-tjänst med containrar, infrastruktur som kod och CI/CD från prototyp till drift", "där
    kollegornas behov blev rapporter och verktyg".
  - MSc: "Tog en forskningsfråga om förstärkningsinlärning till ett reproducerbart system som körs automatiskt varje
    vecka".
  - NATO: "med ett system för spårning av drönare".

## Log

- 2026-12-05: created, CV built (one page)
- 2026-12-05: NATO standing updated to 15 of 79 (Douglas), CV rebuilt
- 2026-12-05: ansökningsbrev written and built (one page), plain text copy alongside
- 2026-12-05: Slurm on Chalmers GPU clusters added (Douglas): new project line, profile, skills and the letter; TabPFN cut to one line, MLflow and the MSc course line cut for space; CV and letter rebuilt
- 2026-12-05: form answer on degree year, university and subject written (`form-answer-examen.txt`): planned degree January 2027
- 2026-12-05: applied (sent via Linköpings universitet (Reachmee, ref LiU-2026-05358) with CV, ansökningsbrev and the form answer on the degree)
