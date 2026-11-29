# A Hub: R&D Engineer – Robotik, AI & mjukvaruutveckling (Västerås)

- Link: https://arbetsformedlingen.se/platsbanken/annonser/31771835 (Platsbanken, ad id 31771835, published 2026-11-24)
- Apply through: https://jobb.a-hub.se/jobs/8788092-r-d-engineer-robotik-ai-mjukvaruutveckling/applications/new?promotion=2310794-arbetsformedlingen
- Reference to state in the application: teamtailor-8788092-2310794
- Location: Västerås. Full time
- Deadline: 2026-12-07, 23:59. Ongoing selection
- Start: January 2027. Consulting assignment through A-hub, initially one year, with possible extension and
  later employment at the client. "Tillsvidare- eller tidsbegränsad anställning"
- Contact: none given
- Language: the ad is in Swedish, so the CV is in Swedish
- Ad saved as `pdf_prints/R&D Engineer – Robotik, AI & mjukvaruutveckling - A Hub AB - Platsbanken_1.pdf`
  (print from 2026-11-29, moved from `applications/`)

## Process notes

- Checked against the tracker on 2026-11-29: no earlier A Hub application.
- A-hub is a recruitment and consulting company. The client is not named: "an international technology company
  in advanced industrial automation and robotics" in Västerås. Douglas applied to the ABB Discovery Graduate
  Program in Västerås on 2026-11-18, so the client may be ABB. Nothing on the CV depends on that.
- **No cover letter asked for.** The ad only says to apply through the link. `cover-letter.tex` from the
  Swedish template was removed for that reason. A short letter was written on request on 2026-11-29 as plain
  text (`cover-letter.txt`), for the form or as an attachment.
- Start is January 2027, the month Douglas graduates. Other letters say February 2027. Worth raising if
  A-hub calls.

## Ad (summary of the saved PDF)

R&D Engineer, Applications, in the client's R&D department: software for robotics applications, from
software design and implementation to testing, simulation and verification.

Tasks: software for robotics in C++ and Python; robotics platforms and frameworks such as ROS 2; image
processing, sensor data and analysis; integration of cameras, LiDAR and other sensors; algorithms, data flows
and intelligent functions; debugging, testing, simulation and verification; work with other developers.

Who you are: technical education in, for example, computer engineering, software development, robotics or
automation, or equivalent experience. Wanted: C++ and/or Python; Linux development environments; experience
of or interest in robotics and ROS 2; software design, debugging and testing; works alone and with others.
Merits: image processing, OpenCV, machine learning, sensor integration, simulation, Docker, Git, Azure
DevOps. "Du behöver inte ha arbetat med samtliga tekniker."

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Technical education (computer engineering, software, robotics, automation) or equivalent | **Partly.** MSc mathematical statistics (January 2027), BSc mathematics. Not an engineering degree |
| C++ and/or Python | Python throughout. C++ in the password manager (C++17, CMake), profile says "programmerar även i C++" |
| Linux development environments | Himode: training on several GPUs in Linux (H100, AMD with ROCm). Skills row |
| Robotics and ROS 2 (experience or interest) | **Not met** as such. The thesis uses residual reinforcement learning from robot control research (Johannink et al. 2019, ICRA; Silver et al. 2018), named in the MSc entry and the skills row. Sensor fusion project. No ROS 2 |
| Software design, debugging, testing | Drawing program (model-view-controller, undo and redo, tests without a GUI); Himode out-of-memory debugging; parity check in Qlib and LEAN; pytest in skills |
| Works alone and with others | Own projects (password manager, thesis); group projects (image classification); Himode weekly meetings |
| Image processing, OpenCV (merit) | **Partly.** CNN image classifiers (coursework). No OpenCV |
| Machine learning (merit) | NATO transformer models, CNN, Himode PyTorch pipeline, thesis (PPO) |
| Sensor integration, cameras, LiDAR (merit) | NATO: radar, radio, camera and acoustic reports fused into tracks, per-radar correction of systematic errors. No LiDAR |
| Simulation, verification (merit) | Thesis: hourly execution engine that reconciles exactly with LEAN. Himode: model rebuilt in Qlib and LEAN with identical predictions. NATO validated leave-one-scenario-out |
| Algorithms, data flows | Kalman-filter tracker on 0.2 s steps, filter stage for clutter |
| Docker, Git, Azure DevOps (merit) | Docker and Git in skills, GitHub Actions for CI. **No Azure DevOps** |

Not covered: robotics, ROS 2, OpenCV, LiDAR, Azure DevOps, an engineering degree, professional C++.

## How the CV was tailored

One page in Swedish, ordered Profil, Projekt, Erfarenhet, Utbildning, Kompetenser. Started from the Saab
Software Engineer AI CV (Swedish, C++ and sensor data) and the Swedish pool:

- Profile: Python on Linux, C++ as well, the sensor fusion system, ML, image classification, testing and
  debugging. Swedish citizen, can move to Västerås.
- Projects lead with NATO (three bullets: the tracker, per-radar error correction, clutter models and
  validation), since sensor data and algorithms are the closest to the ad. Then the C++ password manager,
  the drawing program for software design and testing, and image classification for the image processing merit.
- Himode: PyTorch pipeline on Linux GPUs, the out-of-memory debugging, and the Qlib and LEAN rebuild as
  verification.
- MSc thesis: the base policy plus a second policy that learns a correction on top of it (residual reinforcement
  learning, a method from robot control), with the return it adds (15.9 % to 18.1 % a year, 2019 to August
  2025, from `5_conclusion.tex` in the thesis manuscript), then the simulation engine. Courses include Imperative
  Programming with Basic Object-orientation. BSc names Linear Algebra and Numerical Analysis.
- Skills: a "Sensordata" row, C++ with CMake, Linux and Git first in tools.
- Left out: the earlier industry jobs (tried, cut: the ad does not ask for them), the RAG assistant (tried, cut for space as the weakest link), TabPFN, forecasting, live stock
  prices, MCP server, home cluster, statistics coursework, tutoring.

## Notes

- My wording, for Douglas to check:
  - Profile: "kan flytta till Västerås" (the ABB CV said "open to relocating to Västerås").
  - Profile: "Har byggt ett system med Kalmanfilter och transformermodeller som följer små drönare utifrån data
    från radar, radio, kamera och akustiska sensorer".
  - NATO: "ger varje spår position, osäkerhet och klassificering" (from "tracks with position, uncertainty,
    classification and identity" in the pool).
  - Thesis: "Handeln simuleras av en exekveringsmotor på timnivå".
  - Thesis: "En andra policy lär sig en korrigering ovanpå den frysta basportföljen (residual reinforcement
    learning, en metod från robotstyrning)". Douglas asked for it under the Himode job; it went in the thesis
    bullet on his choice, since the manuscript places it there.
- Letter, my wording for Douglas to check:
  - "Att få använda sådana metoder på riktiga robotar är en stor anledning till att jag söker rollen." This is
    the letter's only stated motive, and it is my guess at it.
  - "C++ i egna projekt. Med ROS 2 och OpenCV har jag inte arbetat".
  - "Jag kan flytta till Västerås". The letter names no start date (the client wants January 2027).
- No stated interest in robotics or ROS 2 on the CV, although the ad asks for "erfarenhet av eller intresse för
  robotik och ROS 2": the language log says a stated interest carries little weight, and nothing in the source
  material shows robotics. If a cover letter or form field comes up, that is the place for it.

## Log

- 2026-11-29: created, CV built (one page), no cover letter (not asked for)
- 2026-11-29: NATO bullet reworded ("Korrigerade varje radars systematiska positionsfel med en egen tränad modell"), CV rebuilt
- 2026-11-29: residual reinforcement learning added to the thesis bullet and the skills row. Drawing program, image classification and course lines shortened to fit. CV rebuilt (one page)
- 2026-11-29: "Tidigare anställningar i industrin" cut (process operator, glass technician), CV rebuilt (one page)
- 2026-11-29: short personligt brev written (cover-letter.txt)
- 2026-11-29: letter shortened, date, subject and reference lines removed
- 2026-11-29: applied (sent via jobb.a-hub.se (Teamtailor) with CV and cover-letter.txt, reference teamtailor-8788092-2310794)
