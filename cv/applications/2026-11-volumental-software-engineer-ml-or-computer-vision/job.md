# Volumental: Software Engineer - Machine Learning or Computer Vision

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31751201 (Platsbanken, ad id 31751201)
- Apply through: https://jobs.volumental.com/jobs/8724853-software-engineer-machine-learning-or-computer-vision/applications/new?promotion=2303279-arbetsformedlingen
- Reference: teamtailor-8724853-2303279
- Location: Stockholm (Söder Mälarstrand), at least 3 days a week in the office. Starts in the Online product team
- Deadline: 2027-05-18. Hiring for several positions, junior and senior
- Salary range: SEK 50,000-77,000 per month
- Contact: none given
- Language: the ad is in English and the office is English-speaking, so the CV is in English

## Process notes

- Checked against the tracker on 2026-11-24: no earlier Volumental application.
- Platsbanken lists "Mjukvaruutvecklare, 1-2 års erfarenhet" as a requirement. The ad itself only lists
  professional software engineering as a plus and welcomes juniors.

## Ad

The full ad is in `pdf_prints/` (printed 2026-11-24). Summary:

- Two algorithm systems: 3D foot scanning from images (camera calibration, image processing,
  segmentation, detection, parametric 3D models, numerical optimisation, ML) and footwear recommendation
  from 30M+ scans matched with purchases (ML, probabilistic methods, model fitting, ranking, statistics,
  data cleaning, outlier detection).
- Strong emphasis on empirical evaluation on data gathered from users.
- Stack: Python, C++, Go, SQL, NumPy, SciPy, Pandas, Polars, TensorFlow, Keras, JAX, Eigen, Ceres, OpenCV,
  Google Cloud, BigQuery, AI agents (Devin, Greptile, Claude).

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Mathematical modelling and programming | Profile. NATO: Kalman filter, assignment, learned error models. Mathematics skills row |
| Solve difficult problems in practice | NATO results, Himode out-of-memory failures traced and fixed |
| Datasets and evaluating different methods | Himode (language models vs CatBoost on the same events), TabPFN (40 settings), NATO leave-one-scenario-out |
| Master's in CS, engineering physics, EE or similar | MSc mathematical statistics, January 2027 |
| Collaborative team member | Himode team, team projects (TabPFN, coursework) |
| Plus: professional software engineering | **Weak.** Himode summer 2026 only |
| Plus: ML / computer vision / image processing | CNN image classifiers (Applied ML coursework), transformers in NATO. No 3D or camera work |
| Plus: numerical optimisation | Nonlinear and Large-Scale Optimization courses, Pegasos, BSc thesis (matrix completion) |
| Recommendation (domain) | BSc thesis: recovering missing ratings in the Netflix dataset |
| Outlier detection, data cleaning | NATO declutter stage (89-97 % of clutter removed) |
| Probabilistic methods, statistics | MSc, Bayesian computation (HMC), Kalman filtering |
| Stack: Python, C++, SQL, NumPy, SciPy, Pandas, GCP, BigQuery, Claude | Programming and Tools rows. No Go, TensorFlow, JAX or OpenCV |
| AI agents in daily work | Claude Code (daily) in Tools, profile |

## How the CV was tailored

One page, ordered Experience, Projects, Education, Skills:

- Profile: mathematical modelling with programming, evaluation on held-out data, AI coding agents.
- Himode: framed as a dataset and method-comparison study (language models vs CatBoost).
- NATO gets three bullets: it is the closest to the scanning work (sensor data, physical model with
  learned corrections, clutter as outlier detection, held-out validation).
- TabPFN (evaluation across datasets and seeds) and the Applied ML coursework (CNNs on images, Pegasos).
- Education lists the optimisation courses first. The BSc thesis names the Netflix ratings, the nearest
  thing to a recommendation system.
- Cut for one page: the RAG assistant (Google Cloud and BigQuery kept in the skills row).
- Left out: MCP server, live stock prices, password manager, forecasting, statistics coursework, tutoring.

## Notes

- NumPy and SciPy checked 2026-11-24 in the local repos (TabPFN, forecasting, Applied ML import them).
  No OpenCV, TensorFlow or JAX found, so they are not on the CV.
- Volumental cares about 3D and camera work, which nothing on the CV covers. The cover letter connects the
  NATO sensor fusion, the matrix completion thesis and the optimisation courses to it, and names the gaps
  (3D reconstruction, camera calibration, OpenCV, TensorFlow, JAX).
- My wording in the letter, for Douglas to check:
  - "Applying mathematics to real problems is the work I enjoy most" (from what Douglas said on 2026-11-24).
  - "A declutter stage removes most false reports, which is outlier detection under another name."
  - "can start in February 2027", as in the other letters.

## Log

- 2026-11-24: created, CV built (one page)
- 2026-11-24: cover letter written and built (one page), text copy in cover-letter.txt
- 2026-11-24: applied (sent via jobs.volumental.com with CV and cover letter)
