# Ericsson: Researcher, Network Digital Twins (Stockholm)

- Link: not saved. Req ID / Job ID 790128 on jobs.ericsson.com
- Location: Stockholm, Sweden
- Deadline: not stated in the pasted ad
- Contact: none given
- Language: the ad is in English, so the CV is in English
- Ad: pasted into the chat on 2026-11-29, full text below. No PDF print

## Process notes

- Seventh Ericsson application. Five were sent on 2026-11-12 (Data and AI Engineer early career, Junior AI
  Developer ISAC Ottawa, Graduate AI Developer Germany, Telecom Data Scientist early career Stockholm, LLM
  Post-Training Engineer Yokohama) and AI in RAN System Developer is a draft from 2026-11-28. The CV must not
  contradict them.
- **"In your application, please describe how your experience and skills can advance the evolution of Network
  Digital Twins."** Answered in the cover letter (`cover-letter.tex`, built to `Cover_Letter_Douglas_Fernstedt.pdf`,
  plain text in `cover-letter.txt`), as for the five earlier Ericsson letters. No date, subject or Req ID lines
  (Douglas's preference). The letter uses `letter-header.tex` ("Gothenburg, Sweden"), because "moving to
  Stockholm" wraps the contact line at the letter's margins.
- Open to outstanding graduates as well as experienced researchers.

## Ad

> **Researcher** (Stockholm, Sweden). Job ID 790128.
>
> **About this opportunity:** Ericsson is the world's leading network technology company and a global pioneer
> shaping the 6G era. Our 6G vision will transform business and society in the 2030s through secure, efficient,
> and sustainable communications.
>
> A Network Digital Twin is an emulation of a wireless network that can analyse and manipulate complex
> telecommunications systems. Network Digital Twins are a key technology for the evolution of 6G networks and for
> enabling further network enhancement and growth.
>
> Join our international team of world-class researchers at the forefront of 6G evolution, where you will create
> and evaluate next-generation Network Digital Twins. You will have the opportunity to work with a top-tier
> international research team, make a substantial impact on the research community and the future of the
> telecommunications industry, and grow in a dynamic environment with strong mentorship and learning
> opportunities.
>
> This position is based in Stockholm, Sweden. In your application, please describe how your experience and
> skills can advance the evolution of Network Digital Twins.
>
> **What you will do:**
>
> - Create advanced components for Network Digital Twins.
> - Invent, implement, and run large-scale evaluations.
> - Collaborate with teams across Ericsson and with leading academic groups.
> - Work in a dynamic team with opportunities for learning and taking on new responsibilities.
>
> **The skills you bring:** We welcome outstanding graduates and experienced researchers who are passionate
> about Network Digital Twin technology. You:
>
> - Hold an M.Sc. or Ph.D. in a relevant technical field.
> - Are an exceptional problem solver with a passion for innovation.
> - Are a proficient algorithm developer who writes high-quality and efficient code.
> - Are curious, collaborative, and able to communicate complex ideas clearly.
> - Are familiar with ray-tracing concepts and radio-propagation models.
> - Have knowledge of neural-rendering techniques for recovering 3D scene geometry.
> - Have hands-on experience with 3D reconstruction, 3D scene representations, and 2D–3D or 3D–3D matching
>   techniques.
> - Have hands-on experience with semantic segmentation and object-detection techniques.
>
> Relevant programming and technology experience includes Python, C/C++, Java, C#, JavaScript, Rust, MATLAB,
> Simulink, PyTorch, TensorFlow, JIT, Git, Docker, and Kubernetes.
>
> **The following are considered a plus:**
>
> - Knowledge of satellite-based earth sensing and positioning.
> - Experience with optical, LiDAR, or radar systems and their calibration.
> - Familiarity with 3D CAD, BIM, or similar tools.
> - Hands-on experience with radio measurements.
>
> (Standard "Why join Ericsson" and hiring process text omitted.) Primary country and city: Sweden (SE) ||
> Stockholm. Req ID: 790128

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| M.Sc. or Ph.D. in a relevant technical field | MSc Mathematical Statistics (January 2027), BSc Mathematics |
| Invent, implement and run large-scale evaluations | Thesis (40 seeds over seven walk-forward folds, sealed holdout, correction for models tried); TabPFN (five datasets, eight seeds, 40 settings); NATO (leave-one-scenario-out) |
| Algorithm developer, high-quality efficient code | NATO tracker (IMM Kalman, Hungarian assignment); BSc thesis (adaptive stabilising parameter, tenfold lower initial error); C++ password manager; GPU memory debugging at Himode |
| Curious, collaborative, communicates clearly | Team research projects; Himode weekly presentations and journals |
| Ray tracing, radio-propagation models | **Not met** |
| Neural rendering for 3D scene geometry | **Not met** |
| 3D reconstruction, scene representations, 2D–3D or 3D–3D matching | **Not met.** Nearest: matching sensor reports to tracks (Hungarian assignment, learned association) and BSc matrix completion (recovering missing data from low-rank structure). Neither is 3D geometry |
| Semantic segmentation, object detection | **Not met.** Nearest: CNN image classification (coursework) and transformer classification of radar reports |
| Python, C/C++, Java, JavaScript, PyTorch, Git, Docker, Kubernetes | All on the CV (projects and skills). **No** C#, Rust, MATLAB, Simulink, TensorFlow, JIT |
| Plus: radar or optical systems and their calibration | NATO: learned correction of each radar's systematic position error (30–49 m to 10–20 m median). Glass technician: sensor calibration after windshield replacement |
| Plus: satellite-based earth sensing and positioning | **Not met.** The NATO data is in geographic coordinates; no GNSS work |
| Plus: 3D CAD, BIM | **Not met** |
| Plus: radio measurements | **Not met.** RF direction-finding reports were used as data, not measured |

The core computer-vision and radio skills of the ad (ray tracing, propagation, neural rendering, 3D
reconstruction, segmentation and detection) are all gaps. The application rests on sensor data, calibration,
algorithms, large evaluations and the languages. The letter should say this plainly.

## How the CV was tailored

One page, ordered Profile, Education, Projects, Experience, Skills (research role, so projects before experience).
Started from the AI in RAN System Developer CV (2026-11-28):

- Profile: sensor data and research run as large evaluations, then the languages the ad names that Douglas has
  (Python, C++, Java, JavaScript) with Git, Docker and Kubernetes.
- Thesis: concept to a weekly system with the LEAN-reconciled simulation engine, then the evaluation design.
- BSc: the matrix completion thesis with the adaptive stabilising parameter, Linear Algebra and Numerical Analysis.
- NATO first among projects with three bullets: the sensors in geographic coordinates, the per-radar correction
  of systematic position error (the calibration plus) and the tracker's matching, clutter models and validation.
- TabPFN as a research project with a large evaluation. CNN image classification as the nearest computer-vision
  work. The C++ password manager for C/C++.
- Himode: PyTorch training on multi-GPU machines and the out-of-memory fixes, then the journals and weekly meetings.
- Glass technician as a single line for sensor calibration. No other earlier jobs.
- Skills: an "Estimation and sensors" row (fusion, IMM Kalman filtering, data association, sensor bias correction).
- Left out: the RAG assistant, MCP server, live stock prices, forecasting, pricing case, statistics coursework,
  drawing program, home cluster, tutoring.

## Notes

- NATO facts come from the CV pool (`entries/projects/nato-cuas.tex`). The challenge's own sensor README
  (`~/Downloads/nato_db/README/README_Sensor.pdf`) confirms the sensor types and that positions are given in
  geographic coordinates with error estimates. The code itself was not checked here.
- My wording, for Douglas to check:
  - "Learned a correction of each radar's systematic position error" and "sensor bias correction" in skills,
    presented as the calibration plus.
  - Glass technician "sensor calibration": the pool's own wording, kept for the calibration plus.
- Letter, my wording for Douglas to check:
  - "A digital twin is only useful if it agrees with the real network" and "Calibrating a model against
    measurements and knowing how far to trust it is the same problem a network digital twin has." This is the
    letter's answer to the ad's question.
  - "Much of the work was learning from the data how each sensor was wrong" (as in the Telecom Data Scientist
    letter, sent 2026-11-12).
  - The gaps paragraph and "can start in February 2027" (as in the other Ericsson letters).
- Location: header "Gothenburg, moving to Stockholm". The five earlier Ericsson CVs said "Gothenburg, Sweden".

## Log

- 2026-11-29: created, CV built (one page), no cover letter yet
- 2026-11-29: cover letter written and built (one page)
- 2026-11-29: applied (sent via jobs.ericsson.com with CV and cover letter)
