# CV

LaTeX CV built from small files, so a job-specific version is made by picking entries.

## Build

```sh
make          # main.tex -> main.pdf (the full CV)
make clean
```

Needs `latexmk` and `pdflatex` (TeX Live with `XCharter` and `fontawesome5`), and Python 3 for `apply.py`.

## Layout

| Path | Content |
| --- | --- |
| `main.tex` | The full CV. Only a list of `\input` lines, one per entry. |
| `main-sv.tex` | The Swedish CV. Same idea, but every `\input` points into `sv/`. |
| `sv/` | Swedish text: `sections/`, `entries/` and the cover letter template. |
| `cv.cls` | Layout, colours, spacing and the macros. |
| `sections/` | Header (contact details), profile text, skills table. |
| `entries/experience/` | One file per job. |
| `entries/education/` | One file per degree, plus the master's thesis. |
| `entries/projects/` | One file per project. |
| `applications/` | One folder per job applied to, plus `tracker.csv`. |
| `apply.py` | Creates, builds and tracks applications. |
| `linkedin.md` | Copy-paste text for the LinkedIn profile. |
| `vad-jag-kan-bygga.md` | In Swedish: what each job and project shows Douglas can build, for form answers and interviews. |

## Applications

`apply.py` keeps one folder per job under `applications/` and a tracker of all
of them.

```sh
./apply.py new "Acme" "Quant Researcher" --url https://...   # create the folder
./apply.py new "Acme" "AI Engineer" --lang sv                # the same, in Swedish
./apply.py build acme                                        # build its CV
./apply.py status acme applied --note "sent via portal"      # update the tracker
./apply.py list                                              # open applications
./apply.py list --all                                        # include closed ones
```

The id is the folder name, `YYYY-MM-company-role`; any unique part of it works
in the commands. Statuses: `draft`, `applied`, `interview`, `offer`,
`rejected`, `withdrawn`.

Each application folder holds:

| File | Content |
| --- | --- |
| `cv.tex` | A copy of `main.tex` to tailor: comment out or reorder the `\input` lines. |
| `job.md` | Link, deadline, the pasted ad text, requirements and a dated log. |
| `CV_Douglas_Fernstedt.pdf` | The built CV, exactly as sent. |

`applications/tracker.csv` has one row per application and opens in any
spreadsheet program.

Tailoring tips:

- The entry files are shared. Editing a file in `entries/` changes every CV
  that includes it the next time it is built. The PDF in each application
  folder is the record of what was actually sent.
- For wording that should differ for one job only, copy the entry or section
  into the application folder and point the `\input` at the copy, for example
  `\input{applications/2026-11-acme-quant-researcher/summary}`.
- To shorten a single entry everywhere, comment out `\item` lines in its file.

What earns a place on a tailored CV:

- Every section, entry and bullet needs a reason to be there. Either it answers something the ad asks for, or it
  adds something the rest of the CV lacks and the role plausibly needs.
- "It was in the CV this one was copied from" is not a reason. When starting from another application's folder,
  go through each entry again against the new ad.
- Spare room on the page is not a reason either. A shorter CV where everything is relevant beats a full page.
- Write the reason down in the `job.md` table ("Requirement" and "Where the CV answers it"). An entry that fits
  no row and complements nothing is the first to cut.
- One exception: the NATO NCIA Counter-Drone Data Challenge (`entries/projects/nato-cuas.tex`, and the same file
  in `sv/`) goes on every tailored CV, in both languages, unless there is a specific reason to skip it. Write that
  reason in `job.md`. When space is short, shorten it to one plain bullet (as in the Accenture graduate and Visa
  CVs) before cutting it.

## Swedish version

For ads written in Swedish. It is kept apart from the English CV, so nothing
here changes `main.tex`, `sections/` or `entries/`:

```sh
make main-sv                                   # main-sv.tex -> main-sv.pdf
./apply.py new "Företag" "Roll" --lang sv      # new application from the Swedish template
```

- `main-sv.tex` loads `babel` with Swedish hyphenation and reads only from
  `sv/`. The files there have the same names as their English counterparts.
- `--lang sv` copies `main-sv.tex` to `cv.tex` and `sv/cover-letter.tex` to
  `cover-letter.tex`. The letter is built to
  `Personligt_brev_Douglas_Fernstedt.pdf` instead of `Cover_Letter_...`.
- In the letter template, everything inside `\fyll{...}` prints in red and
  must be replaced before sending. The other paragraphs are finished building
  blocks: keep the ones the ad calls for and delete the rest.
- `sv/` mirrors the English pool file for file: every file in `sections/`
  and `entries/` has a Swedish one with the same name. `main-sv.tex` is the
  full Swedish CV (two pages), to be trimmed per job like `main.tex`.
- The entries first written for Nexer Tech Talent (November 2026) keep their
  reviewed wording as the first bullets; bullets translated later come after.
- One difference from English: `sv/entries/education/msc.tex` carries a short
  version of the thesis in its first two bullets. `msc-thesis.tex` is the long
  version as its own entry and is commented out in `main-sv.tex`. Use one or
  the other.

### Rules for Swedish text

Settled while reviewing the Nexer application line by line:

- No comma before "och". Split into two sentences, use "samt", or put the
  aside in parentheses.
- Plain sentences of normal length. One long sentence with a colon or
  semicolon is better as two or three plain ones, but do not chop the text
  into clipped sentences for effect either ("Den vardagen känner jag till.",
  "Antalet frågor per dag har ett tak."). Join a short sentence to the one
  before or after it, with a relative clause or "där" (Douglas, 2026-12-03).
- Do not repeat a small word back to back ("i grupp i", "med Kalmanfilter
  med"). Repeat the noun ("systemet") when "det" or "den" could point at
  something else.
- When the ad uses a Swedish term for something (for example "datalager"), use the ad's term on the CV, even
  where the English term would otherwise be kept.
- Keep the English term when it is the one people in the field use:
  supervised fine-tuning (SFT), random seed, CNN, transfer learning, paper
  trading, pipeline, dataset. Do not write övervakad finjustering, slumpfrö
  or faltningsnät.
- Do not translate jargon word for word. Say what the thing does: "Valvfilen
  tål en krasch medan den sparas" (not "atomära filskrivningar"), "dataset
  över bolagshändelser" (not "händelsedataset"), "dokumentationen anger vilka
  angrepp valvet skyddar mot" (not "dokumenterad hotmodell").
- Word choices: "molntjänst" (not "i molnet"), "störningar" for radar clutter
  (not "falska ekon"), "fakturaskanning", "CLI-" (not "för kommandoraden").
  Avoid "hela kedjan".
- "finjusterar modellerna så att de ..." (not "till att ...").
- Decimal comma and a space before the per cent sign (18,1 %). Months in
  lower case (jan 2027).
- Job titles held in English, course names, thesis titles and repository
  names stay in English.
- No semicolons. Do not start two sentences in a row with the same verb.
- Skills headings and nouns: "Ekonomi" (not "Ekonomi och kontor"),
  "fine-tuning av språkmodeller", "mixed models".

Every rejected wording and its accepted replacement is logged in
`sv/language-corrections.md`. Add a row there when a new correction comes up.

## Voice

Nothing on the CV is written in the third person. That covers both languages, the main templates and every
application copy:

- No "he", "his" or "Douglas" in English, and no "han" or "hans" in Swedish.
- No verb in the third person either: not "Builds LLM systems" or "Works across the full pipeline". English
  shows the person in the verb, so these read as "he builds".
- Write a profile sentence without a subject instead: a noun phrase ("Experience building AI agents",
  "Four years in a finance office"), or the past tense in bullets ("Built", "Ran", "Found"), which fits any person.
- A sentence about a system is fine ("Runs on Google Cloud"), since its subject is the system.
- Swedish verbs do not change with the person, so "Bygger" and "Utvecklar" are fine as they are.
- Cover letters are in the first person ("I", "jag").

Application folders sent before 2026-11-15 keep their wording as sent. Many of their profiles use "Builds" or
"Works", so rewrite those sentences when a profile is copied into a new application.

## Macros

```tex
\cventry{Title}{Organisation}{Location}{Dates}
\cvproject{Name}{Tech stack}{Link text}{Link URL}{Date}
\cvline{Text}{Dates}                       % compact one-line entry
\begin{cvitems} \item ... \end{cvitems}    % bullets under an entry
\begin{cvskills} \cvskill{Label}{Items} \end{cvskills}
```

Empty arguments are allowed and are left out of the output.
## Style

Serif text (Charter) with a burgundy accent. Options go on the first line of
the `.tex` file, for example `\documentclass[slate,noicons]{cv}`:

- Colour: `burgundy` (default), `blue`, `teal`, `green`, `slate`.
- `noicons`: plain contact line with thin separator bars instead of icons.

Colours, font size and spacing are set at the top of `cv.cls`.
