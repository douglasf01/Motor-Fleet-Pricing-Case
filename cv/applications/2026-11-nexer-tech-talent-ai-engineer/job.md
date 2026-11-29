# Nexer Tech Talent: AI Engineer

- Link: https://techtalent.nexergroup.com/jobs/8636376-ai-engineer
- Location: Stockholm
- Deadline: none given; rolling recruitment ("skicka in din ansökan snarast möjligt")
- Contact: Tech Recruiter Ellen Sagerström, ellen.sagerstrom@nexergroup.com
  (questions only; applications go through the website, not e-mail)
- Language: the ad is in Swedish, so the CV and the letter are in Swedish.

## Process notes

- Consultant role: employed by Nexer Tech Talent, working at an unnamed
  customer, with the intention of employment at the customer afterwards.
- The position requires security vetting (säkerhetsskydd), and a security
  class placement at the customer can bring a citizenship requirement. The CV
  profile and the letter state Swedish citizenship (confirmed 2026-11-10, see
  the Saab application).
- For a recent graduate with a civilingenjör, master's or doctoral degree.

## Ad

Text from the listing, printed 2026-11-11 (PDF in `pdf_prints/`, together with
Nexer Tech Talent's page for candidates).

> **AI Engineer, Stockholm**
>
> Tog du nyligen examen inom AI, Machine Learning, Datateknik, Teknisk Fysik,
> Matematik eller liknande område och vill arbeta med AI-utveckling, Machine
> Learning och framtidens intelligenta system? Vår kund söker nu en
> nyexaminerad AI Engineer med intresse för AI, data och tekniska lösningar.
>
> **Att jobba som AI Engineer**
>
> I rollen kommer du att samarbeta nära AI-specialister, utvecklare och
> dataingenjörer för att omsätta ny teknik till praktiska och skalbara
> lösningar. Du får möjlighet att arbeta genom hela utvecklingskedjan, från
> datahantering och modellutveckling till integration, implementation och
> produktionssättning. Du kommer att utveckla och implementera moderna
> AI-lösningar som integreras med befintliga dataplattformar, system och
> pipelines.
>
> **Dina arbetsuppgifter**
>
> - Utveckla och implementera AI- och Machine Learning-lösningar.
> - Arbeta med modellutveckling, träning, utvärdering och optimering.
> - Integrera AI-funktionalitet mot dataplattformar, system och pipelines.
> - Bygga och vidareutveckla produktionssatta AI-lösningar.
> - Samarbeta med utvecklare, data engineers och andra tekniska specialister.
> - Arbeta operativt med kod, implementation och teknisk problemlösning.
>
> **Vi söker dig som**
>
> - Är i början av din karriär och har en civilingenjörsexamen, masterexamen
>   eller doktorsexamen inom AI, Machine Learning, Datateknik, Teknisk Fysik,
>   Matematik eller liknande område.
> - Har ett stort intresse för AI, Machine Learning, Data Science och
>   intelligenta system.
> - Är tekniskt nyfiken, analytisk och lösningsorienterad
> - Har goda kunskaper i Python.
> - Har erfarenhet av att utveckla och integrera AI-lösningar i tekniska
>   miljöer.
> - Trivs nära tekniken och vill vara med och omsätta AI från idé och prototyp
>   till färdig lösning i produktion.
>
> **Meriterande**
>
> - Erfarenhet av bildanalys (Computer Vision).
> - Erfarenhet av Deep Learning.
> - Erfarenhet av PyTorch, TensorFlow eller liknande AI-ramverk.
> - Kunskaper i C++ eller Rust.
> - Erfarenhet av dataplattformar, AI-pipelines eller MLOps.
> - Erfarenhet av AWS eller Azure.
>
> **Att vara konsult på Nexer Tech Talent**
>
> [...] För denna roll kommer du att bli anställd av Nexer Tech Talent men
> arbeta hos vår kund. Du kommer att coachas av en konsultchef på Nexer Tech
> Talent. [...] Efter framgångsrikt genomförande av konsultuppdraget är
> intentionen att du erbjuds en anställning hos vår kund.
>
> **Ansökan**
>
> Vi arbetar löpande med rekryteringen, så skicka in din ansökan snarast
> möjligt. [...] Observera att vi endast tar emot ansökningar via vår hemsida
> och inte via e-post. Befattningen kräver att du genomgår och godkänns enligt
> vid var tid gällande bestämmelser för säkerhetsskydd. För befattningar hos
> kunden har krav på säkerhetsklassinplacering kan, i förekommande fall,
> medföra krav på visst medborgarskap.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| Master's degree in AI, ML, mathematics or similar; early career | Masterexamen i matematisk statistik (January 2027), Kandidatexamen i matematik |
| Python | Python throughout; first in the Programmering row |
| Developing and integrating AI solutions | Himode pipeline; MCP server (a tool an LLM assistant calls) |
| Whole chain, from idea and prototype to production | Profile; thesis bullet: idea to a system in operation with automated weekly runs |
| Model development, training, evaluation, optimisation | Himode fine-tuning (SFT, GRPO, LoRA, multi-GPU); thesis validation and sealed holdout |
| Computer vision (merit) | Applied ML coursework: CNN image classifiers from scratch and by transfer learning. Coursework only |
| Deep learning; PyTorch (merit) | NATO transformer models; Himode; Deep Machine Learning course; Djupinlärning skills row |
| C++ or Rust (merit) | CLI password manager in C++17; C++ second in the Programmering row |
| Data platforms, AI pipelines, MLOps (merit) | Himode (Hugging Face Hub, vLLM, MLflow, PostgreSQL); Data och MLOps row |
| Security vetting, possible citizenship requirement | "Svensk medborgare" in the profile and in the letter |

Partly covered: cloud. Lightning AI (rented H100 GPUs at Himode) is on the CV.
Not covered: AWS or Azure directly, TensorFlow, Rust. Nothing in the source
material supports these, so they are left off, and the letter does not bring
them up.

## How the CV was tailored

Started from the Nordea Forward Deployed version and written in Swedish
(`\usepackage[swedish]{babel}` in `cv.tex` for hyphenation); differences:

- Profile follows the ad's chain (data handling, training, evaluation,
  integration, a system that runs) and names PyTorch, image classification
  and sensor data. States Swedish citizenship.
- Partille cut to one bullet; tutoring dropped for space.
- Projects: NATO first (deep learning on sensor data, one bullet), then the
  Applied ML coursework for computer vision and the C++ password manager,
  both new to this version; the MCP server cut to one bullet; TabPFN dropped.
- Skills: a "Djupinlärning" row; C++ moved up to second.
- The job title Quantitative Researcher, course names, the thesis titles and
  project repository names are kept in English.

## Open points

- Cover letter drafted in Swedish (`cover-letter.tex`, built to
  `Personligt_brev_Douglas_Fernstedt.pdf`); to be read and adjusted by
  Douglas. It is addressed to Ellen Sagerström. It says he can work on site
  in Stockholm and can start in February 2027; both are carried over from the
  Nordea letter and should be confirmed.
- The Applied ML coursework entry has no year in the source files, so none is
  shown on the CV.
- The ad does not ask for a transcript; none is copied into this folder.

## Log

- 2026-11-11: created
- 2026-11-11: Swedish CV and cover letter drafted from the Nordea Forward Deployed version, not yet sent
- 2026-11-11: "hela kedjan" reworded in the profile and the letter
- 2026-11-11: thesis sentence clarified; every ", och" removed from the CV and the letter (Douglas's preference)
- 2026-11-11: CV wording reviewed line by line with Douglas (plainer terms, shorter sentences); the same style applied to the letter
- 2026-11-11: grammar pass over the Swedish CV and letter
- 2026-11-11: applied (sent via Nexer Tech Talent website)
- 2026-11-12: tried to replace the CV and letter with versions adding the Swedish Disclosure RAG project; the application could not be updated, so the files here are as sent on 2026-11-11
