# Vad jag kan bygga

En kort sammanfattning per erfarenhet och projekt av vad jag kan bygga, med det som visar det. Underlag för
formulärfrågor, personliga brev och intervjuer. Fakta kommer från posterna i `sv/entries/` och `entries/`, så uppdatera
den här filen när en post ändras.

## Erfarenhet

### Himode, Quantitative Researcher (jun 2026 – aug 2026)

**Kan bygga:** pipelines som finjusterar och kör språkmodeller på GPU, från dataset till utvärdering.

- Finjusterade Gemma och Qwen med SFT följt av GRPO och LoRA så att de ger köp-, behåll- eller säljsignaler utifrån
  svenska bolagsnyheter.
- Körde träningen på flera H100-GPU:er via Lightning AI med vLLM och SGLang som inferensmotorer, experimentspårning i
  MLflow och dataset på Hugging Face Hub.
- Byggde dataset från PostgreSQL och klassificerare med CatBoost samt flyttade en modell till Qlib och LEAN med exakt
  samma prediktioner.

### Examensarbete med Himode (2026 – jan 2027)

**Kan bygga:** ett system för förstärkningsinlärning som går från idé till automatiserad drift.

- En agent (PPO) som viktar en portfölj av svenska aktier, där courtage, spread och marknadspåverkan räknas in i varje
  beslut.
- Datapipeline, träning, validering och paper trading hos IG med automatiserad veckovis körning, orderplanering och
  rapportering.
- Varje körning kan återskapas från sparad random seed, konfiguration och kodversion.

### Partille kommun, Ekonomiassistent (jan 2022 – apr 2026)

**Kan bygga:** rapporter och verktyg som utgår från vad kollegorna i en verksamhet behöver.

- Power BI-rapporter över inköpskostnader för IT som förvaltningarna använde i budgetarbetet.
- Utvärderade OCR-baserad fakturaskanning i Python för att minska den manuella sorteringen.
- Kan ekonomiprocesserna i en kommun inifrån: utbetalningar på upp till 100 miljoner kronor per dag och redovisningen
  av placeringar på cirka 1 miljard kronor.

### Ideellt mattestöd, Sankt Persskolan (2026 – nu)

**Kan:** förklara matematik för någon annan och anpassa förklaringen efter personen, varje fredag med ett särbegåvat barn.

### Tidigare anställningar (2017 – 2021)

Praktiska jobb i livsmedelsproduktion, montering, fastighetsskötsel och bilglas. Ingen mjukvara, men vana vid
produktion och fysiskt arbete.

## Projekt

### AI-assistent med flera agenter (Swedish-Disclosure-RAG)

**Kan bygga:** en AI-assistent med agenter, verktygsanrop och RAG som körs som molntjänst.

- En koordinerande agent, specialistagenter för hybridsökning eller SQL samt en sista agent som skriver svaret med
  källor (LangGraph, Gemini via Vertex AI).
- Ett klickbart diagram under varje svar som visar vilka agenter som anropades, vilken fråga var och en fick, deras
  sökningar eller SQL-frågor med resultat samt tid och antal tokens per steg. Diagrammet ritas utifrån API-svaret,
  så det kostar inga extra modellanrop.
- Säkerhetsregler i koden: ett svar utan källa blir ett besked om att frågan inte går att besvara och agenten som
  skriver SQL får bara läsa från en enda vy.
- En FastAPI-tjänst som container på Google Cloud Run med Terraform, datainsamling två gånger varje vardag, BigQuery,
  loggning av svarstid och kostnad samt 69 tester i GitHub Actions.
- När datainsamlingen har publicerat nya sökindex startar jobbet en ny version av tjänsten och väntar tills den har
  laddat dem, medan den gamla versionen fortsätter att svara på frågor.
- Utvärderad på 32 testfrågor med facit, där agentteamet besvarade 25 av 25 mot 18 för en ensam agent.

### MCP-server för försändelser (DB-Schenker-Shipment-MCP-Server)

**Kan bygga:** verktyg som en AI-assistent kan anropa via MCP.

- Servern styr en webbläsare utan fönster (Playwright) mot en spårningssajt och returnerar försändelsens detaljer som
  tabeller.
- Felmeddelanden som vägleder modellen och tester som körs offline mot sparade webbsidor.

### NATO NCIA Counter-Drone Data Challenge

**Kan bygga:** system som kombinerar data från flera sensorer och följer objekt med maskininlärning.

- En spårare med Kalmanfilter och transformermodeller som skiljer drönare från störningar (AUC 0,92 per rapport).
- En egen modell som korrigerar varje radars positionsfel, där medianfelet minskar från 30–49 m till 10–20 m.
- Plats 26 av 101 deltagare, resultaten är inte klara.

### TabPFN och TabICL mot KNN (TabPFN-TabICL-vs-KNN)

**Kan bygga:** experiment som tar reda på hur en modell fungerar inuti.

- Tog fram attention från testrader till träningsrader och jämförde med de närmaste grannarna på fem dataset med åtta
  random seeds vardera.
- Paketerat med tester, låsta beroenden och reproducerbara skript.

### Prognoser för flera tidsserier (Financial-Time-Series-Forecasting)

**Kan bygga:** prognosmodeller som prövas mot enkla jämförelsemodeller.

- Walk-forward-tester, en lead-lag-analys och GARCH-filtrerad historisk simulering med intervall på 95 % som täckte
  93–96 % av utfallen.

### Prissättning av en fordonsflotta (Motor-Fleet-Pricing-Case)

**Kan bygga:** prissättningsmodeller för försäkring som redovisar osäkerheten.

- En Poissonmodell för antalet skador med exponeringen i fordonsår och bootstrap i två steg över 100 000 simulerade år,
  som gav en premie med förväntad skadekvot på 65 %.

### Aktiekurser i realtid (Live-Stock-Prices)

**Kan bygga:** webbappar som skickar realtidsdata från server till webbläsare.

- En Node-server som avkodar protobuf-strömmen från Yahoo Finance över WebSocket, sparar kurserna i SQLite och skickar
  dem vidare med ett typat protokoll.
- En React-dashboard med bevakningslista, diagram i realtid och automatisk återanslutning.

### CLI-lösenordshanterare (CLI-Password-Manager)

**Kan bygga:** säker programvara i C++ med kryptering.

- Ett valv krypterat med AES-256-GCM och nycklar härledda med PBKDF2 (600 000 iterationer).
- Valvfilen tål en krasch medan den sparas och lösenord rensas ur minnet efter användning.

### Ritprogram (Drawing-Program)

**Kan bygga:** skrivbordsprogram med en tydlig arkitektur.

- Java och Swing enligt model-view-controller med ångra och gör om, PNG-export och tester utan grafiskt gränssnitt.

### Bildklassificering med djupinlärning (Applied-ML-Coursework)

**Kan bygga:** bildklassificerare med CNN och transfer learning.

- CNN-modeller från grunden och transfer learning från VGG16 och ResNet50, tränade på Chalmers GPU-kluster via Slurm.
- Pegasos-algoritmen för SVM och en sentimentklassificerare för tweets.

### Kursarbeten i statistik (Statistics-Coursework)

**Kan bygga:** statistiska modeller från grunden i R och SAS.

- Hamiltonian Monte Carlo för en hierarkisk modell som förutsäger ett valresultat medan rösterna räknas.
- Regression med modellval, mixed models och överlevnadsanalys.

### Hemmaserver för media

**Kan bygga:** containerbaserad drift på egen hårdvara.

- Ett Kubernetes-kluster med två noder på Ubuntu och tjänster som nås via Nginx över TLS.
