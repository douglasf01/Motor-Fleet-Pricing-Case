# Corrections to the Swedish CV text

A log of wording that Douglas has rejected in the Swedish CV and cover
letter, with the replacement that was accepted. Read it before writing or
editing Swedish application text, and add a row when a new correction comes
up. The general rules are in `../README.md` under "Rules for Swedish text".

Most of the errors have the same cause: the English CV was translated word
for word. When a Swedish sentence sounds off, check what the English source
said and then say what was actually done, in plain Swedish.

## Direct translations that do not work

| Wrong | Right | Why |
| --- | --- | --- |
| Flyttade en modell för kursriktning till Qlib och LEAN med exakt samma prediktioner. | Byggde om en modell för kursriktning i backtestverktygen Qlib och LEAN. Den nya versionen ger exakt samma prediktioner som originalet. | "Ported a model" is not "flyttade en modell". Say what was done. Add a word that tells the reader what Qlib and LEAN are. |
| efter alla kostnader under utvecklingen | under utvecklingsperioden (2019 till augusti 2025) | "In development" is not "under utvecklingen". Name the period and give its dates. Do not write "träningsdata" unless the figure really is measured on training data. |
| Ekonomi och kontor | Ekonomi | "Finance and office" as a skills heading. "Kontor" does not mean office software. |
| linjära blandade modeller, blandade modeller | linear mixed models, mixed models | Keep the English term. |
| finjustering av språkmodeller, LoRA-finjustering | fine-tuning av språkmodeller, fine-tuning med LoRA | Keep the English noun. The verb stays Swedish: "finjusterar modellerna så att de ...". |
| atomära filskrivningar | Valvfilen tål en krasch medan den sparas | Say what the thing does (from the Nexer review). |
| händelsedataset | dataset över bolagshändelser | From the Nexer review. |
| dokumenterad hotmodell | dokumentationen anger vilka angrepp valvet skyddar mot | From the Nexer review. |
| övervakad finjustering, slumpfrö, faltningsnät | supervised fine-tuning (SFT), random seed, CNN | Keep the term people in the field use (from the Nexer review). |
| i molnet | molntjänst | From the Nexer review. |
| falska ekon | störningar | Radar clutter (from the Nexer review). |
| för kommandoraden | CLI- | From the Nexer review. |
| hela kedjan | name the steps instead | From the Nexer review. |
| Tränade felkartor per radar | Korrigerade varje radars systematiska positionsfel med en egen tränad modell | "Error maps" is not "felkartor". Say what the model does. |
| Tränade en modell per radar som korrigerar radarns systematiska positionsfel | Korrigerade varje radars systematiska positionsfel med en egen tränad modell | "En modell per radar" reads oddly, and "radar ... radarns" repeats the noun (A Hub, 2026-11-29). |
| Ideell matematikhandledare | Ideellt mattestöd | Douglas's choice of word for the volunteer tutoring (Deloitte, 2026-11-30). Applied to `sv/entries/experience/tutoring.tex` the same day. |
| närmaste granne-klassificerare | KNN-klassificerare | Keep the abbreviation people in the field use. |
| passage, passager (RAG chunks) | textavsnitt | "Passage" reads as English. "Textavsnitt" is the plain Swedish word (FMV, 2026-11-24). |
| datalagret BigQuery | ett datalager i BigQuery | "Datalagret BigQuery" reads badly. Keep "datalager" when the ad uses it: the ad's own term goes first (Soros Consulting, 2026-12-03). |

## Grammar and sentence structure

| Wrong | Right | Why |
| --- | --- | --- |
| ..., och ... | Two sentences, "samt", or parentheses | No comma before "och". |
| Rollen ... i en kommuns vardag. Den vardagen känner jag till. I fyra år arbetade jag på Partille kommuns ekonomiavdelning ... | Rollen ... i en kommuns vardag, en vardag jag känner till efter fyra år på Partille kommuns ekonomiavdelning ... | No short, clipped sentences in Swedish (Douglas, Trollhättan letter 2026-12-03). Join them to the sentence before or after. The same day "Agenten som skriver SQL kan bara läsa." and "Antalet frågor per dag har ett tak." were joined or lengthened on the CV. |
| ... placeringar; byggde Power BI-rapporter ... | ... placeringar. Byggde Power BI-rapporter ... | No semicolons. Write two sentences. |
| akustikrapporter: en spårare ... (AUC 0,92 per rapport); alla modeller validerade ... | akustikrapporter. En spårare ... (AUC 0,92 per rapport). Alla modeller är validerade ... | One long sentence with a colon and a semicolon becomes three plain ones. The last one also needs its verb ("är"). |
| Kurser bland annat: ... | Bland kurserna: ... | The first form lacks a comma or a verb. "Kurser: ..." is also fine. |
| Så arbetade vi i kursen Databases i höstas. Utifrån en beskrivning ... gjorde jag ... | I kursen Databases i höstas gjorde jag en ER-modell utifrån ... | No short bridging sentence that only points back ("Så arbetade vi ...", "Det är just därför ..."). Fold it into the sentence with the content. "Short sentences" means plain ones, not stubs (Friday datamodellering letter, 2026-11-25). |
| Skötte ... Skötte även ... | Skötte ... Hade även hand om ... | Do not start two sentences in a row with the same verb. |
| finjusterar modellerna till att ... | finjusterar modellerna så att de ... | From the Nexer review. |
| i grupp i, med Kalmanfilter med | rewrite so the small word appears once | Do not repeat a small word back to back (from the Nexer review). |
| Fyra år på en kommuns ekonomiavdelning vid sidan av studierna, med egna Power BI-rapporter och en utvärdering av automatisk fakturaskanning. | Fyra års arbete med utbetalningar, redovisning och Power BI-rapporter på en kommuns ekonomiavdelning vid sidan av studierna. | "Med egna Power BI-rapporter och en utvärdering av ..." hangs things on the workplace and reads oddly. Say what the work was (Deloitte, 2026-11-30). |
| 18.1%, Jan 2027 | 18,1 %, jan 2027 | Decimal comma, a space before the per cent sign, months in lower case. |
| Datan sparas i SQLite. Två sökindex byggs och insynshandeln laddas till BigQuery. | Pipelinen sparar allt i SQLite, bygger två sökindex och laddar insynshandeln till BigQuery. | Do not write "datan". Three short passive steps read better as one sentence with the pipeline as subject (Friday datamodellering, 2026-11-25). |
| Ovanpå datan svarar AI-agenter på frågor med källhänvisningar. | AI-agenter svarar på frågor om bolagen med källhänvisningar. | Do not write "datan". Say what the questions are about (Friday datamodellering, 2026-11-25). |

## Unclear or weak content

| Wrong | Right | Why |
| --- | --- | --- |
| En koordinerande agent skickar varje fråga till rätt specialistagenter. | En koordinerande agent skickar varje fråga till den eller de specialistagenter som behövs. | The reader could not tell whether a question goes to one agent or several. It goes to one or more. |
| Modellerna utvärderas efter alla kostnader och på data som de inte har sett. | Bygger statistiska modeller ... i Python, R och SQL, senast i ett examensarbete om riskjusterad avkastning efter verkliga kostnader. | A sentence about method with no result is weak. A result dropped into the profile as its own sentence feels thrown in. Fold the example into the sentence before it. |
| Har simulerat effekten av olika premienivåer i ett prissättningscase. | Bygger statistiska modeller i Python, R och SQL, från rådata till ett beslutsunderlag, senast för prissättningen av en fordonsflotta. | Weak (Douglas, Rexel 2026-12-03): a method with no result, and "prissättningscase" makes it sound small. Same fix as the row above: fold the example into the sentence before it and leave the details to the project. |
| ... som körs som molntjänst med tester, loggning av svarstid och kostnad samt infrastruktur som kod. | ... som körs som molntjänst, där varje fråga loggas med svarstid och kostnad. | A list of nouns hung on "med" reads like a keyword list, not a sentence (Douglas, Axfood 2026-12-05: "konstig formulering"). Say what happens instead, and leave tests and Terraform to the project bullets. |
| ... med vLLM. Lade till SGLang som inferensmotor ... | ... med inferensmotorerna vLLM och SGLang ... / Lade till SGLang som en andra inferensmotor vid sidan av vLLM. | vLLM and SGLang are the same kind of tool, both inference engines. Naming only one of them as an engine made them read as different things (Douglas, Knowit 2026-12-03). Fixed in the shared Himode entries and skills rows, in both languages. |
| Intresserad av hur AI kan automatisera analysarbete. | (removed) | A stated interest carries little weight. Let the experience and the projects show it. |
| A bullet about Qlib and LEAN on a CV for an insurance analyst | (removed for that job) | Drop a bullet that needs several sentences of jargon and does not concern the role. |

## Where the corrections came from

- 2026-11-11: Nexer Tech Talent, AI Engineer. Line-by-line review of the
  first Swedish CV and cover letter.
- 2026-11-13: Accenture via Academic Work, AI Platform Engineer. The
  sentence about the specialist agents.
- 2026-11-13: Academic Work, Analytiker till försäkringsbolag. The rest of
  the rows that are not marked "from the Nexer review".
- 2026-11-17: Saab, Software Engineer AI. The rows about "felkartor" and "närmaste granne-klassificerare".
- 2026-11-24: FMV, AI-utvecklare. The row about "passage".
- 2026-11-30: Deloitte, Juniora Analysts. The rows about "egna Power BI-rapporter" and "mattestöd". The Satellite Group CV
  (sent 2026-11-29) has the old wording and keeps it as sent.
- 2026-12-05: Axfood, Senior AI Engineer. The row about the noun list after "med".
- 2026-12-03: Knowit, Junior AI-utvecklare. The row about vLLM and SGLang.
- 2026-12-03: Trollhättans Stad, AI-specialist. The row about short sentences ("Den vardagen känner jag till").
- 2026-12-03: Rexel via Bravura, Pricing Analyst. The row about "premienivåer i ett prissättningscase".
- 2026-12-03: Soros Consulting, Data Scientist. The row about "datalager".
- 2026-11-29: A Hub, R&D Engineer. The row about "en modell per radar", applied to `sv/entries/projects/nato-cuas.tex` the same day.

All rows dated 2026-11-13 were applied to the shared files in `sv/` the same
day. Application folders sent before that keep their wording as sent.
