# RUN: Investment Analyst (Finance, Stockholm)

- Link: not recorded. The ad was pasted by Douglas into the chat on 2026-12-05 (saved below; no PDF print)
- Apply: **through LinkedIn, with the CV and a short introduction explaining what interests you about the role**
- Deadline: not stated
- Contact: not stated
- Employer: RUN, invests in independent artists and music catalogues; teams in Stockholm and Los Angeles. The role
  sits in Finance, in the Analyst team, and reports to the CFO
- Place: Stockholm (the ad names the Stockholm team). The profile ends "Relocating to Stockholm"
- Language: the ad is in English, so the CV is in English

## Process notes

- Replaces the BlackRock 2027 Analyst Program draft, which Douglas asked to remove on 2026-12-05 (its Stockholm
  deadline had passed). The folder, build output and tracker row were deleted.
- First application to RUN (checked against the tracker 2026-12-05).
- The short introduction is required. It should say what interests Douglas about the role; any interest in music
  must come from Douglas, not be assumed.

## Ad (pasted by Douglas, 2026-12-05)

> RUN invests in independent artists and music catalogues, combining financial analysis, technology and music industry
> expertise. With teams in Stockholm and Los Angeles, we help artists access capital through deals built around their
> music. We're looking for an Investment Analyst who combines strong financial understanding with hands-on software
> development skills to evaluate opportunities, structure deals and improve the tools behind our investment decisions.
>
> About the role: You'll own the analytical process from receiving royalty statements to recommending an offer. You'll
> investigate the data, understand catalogue performance, build and assess forecasts, and recommend the deal structure
> and economics that best fit each opportunity. Financial judgement is central to the role. You'll need to understand
> cash flows, valuation, investment returns and risk, challenge assumptions, and translate your analysis into a clear
> commercial recommendation. You'll also use SQL and Python to investigate underlying data, validate model outputs and
> improve analytical workflows within our internal investment platform. Alongside individual deals, you'll support the
> CFO with portfolio analysis, assessing how potential investments affect returns, concentration and diversification.
> The role sits within Finance and is part of the Analyst team; you'll report to the CFO and collaborate closely with the
> Deal Team, Tech, and Artist Success.
>
> What you'll do:
> - Own deal analysis: organize and validate royalty statements and supporting information, resolve inconsistencies,
>   and ensure the analysis covers the correct catalogue and rights.
> - Forecast and value opportunities: analyze historical performance, assess cash flows and investment returns, and run
>   forecasts, valuations and P&Ls using RUN's models and benchmarks.
> - Recommend deal structures: compare terms and economics, test assumptions and downside scenarios, and propose the best
>   offer or set of offers with a clear explanation of the risks and expected returns.
> - Work with data and code: use SQL and Python to query underlying data, trace discrepancies, validate calculations and
>   automate recurring analysis.
> - Keep opportunities moving: identify blockers, coordinate with the relevant teams, and take responsibility for
>   progressing deals from submission to recommendation.
> - Support portfolio decisions: assess potential acquisitions against the existing portfolio and help the CFO evaluate
>   capital allocation, concentration and risk-return characteristics.
> - Improve our tools and processes: work with Tech to improve statement processing, forecasting, valuation tools and
>   deal workflows.
>
> What you'll bring:
> - Strong financial literacy and analytical judgement. You understand financial statements, cash-flow forecasting,
>   valuation and investment return metrics, including IRR, multiples and discounted cash flow. You can challenge
>   assumptions and explain what makes an investment attractive.
> - Strong software development skills, including fluency in SQL and Python. You can independently write, debug and
>   maintain code, work with complex datasets, and investigate how data moves through a system.
> - Practical experience using AI tools for coding, data analysis or workflow automation, and a keen interest in
>   exploring new applications while critically evaluating their outputs.
> - Strong Excel or Google Sheets skills, including experience building and reviewing financial models.
> - Confidence reading and understanding an existing codebase, using Git and collaborating on code changes.
> - A background in finance, economics, computer science, engineering or another analytical field, supported by
>   practical financial and programming skills.
> - A structured approach and the curiosity to investigate numbers that don't look right.
> - The ability to turn complex analysis into clear, commercially sound recommendations.
> - Ownership, initiative and a collaborative approach to solving problems across teams.
> - An interest in music, royalties and the economics behind an artist's catalogue. Previous music industry experience
>   is welcome, but not essential.
>
> What you'll get: a role with direct responsibility for work that shapes investment decisions and improves the systems
> behind them. You'll work closely with the CFO and colleagues across finance, technology and music, building
> experience in individual deal underwriting, portfolio analysis and the development of investment tools.
>
> Interested? Apply through LinkedIn with your CV and a short introduction explaining what interests you about the role.

## What they ask for

| Requirement | Where the CV answers it |
| --- | --- |
| From raw data to a recommended offer, with risks and expected returns | Pricing case (first project, in the profile): four years of claims to a recommended premium, expected margin SEK 139,000, a loss in about one year in eight, 11 % below the competitor |
| Test assumptions and downside scenarios | Pricing case: every assumption listed with its reason, sensitivity to inflation, 100,000 simulated years for the probability of a loss |
| Forecasts from historical performance | Forecasting project (GARCH, intervals checked in a rolling backtest); pricing case (claims moved to 2026 prices) |
| Cash flows, valuation, IRR, multiples, DCF | **Not covered.** Financial Accounting (B) and four years of accounting at Partille are the nearest. Nothing claimed. See Notes |
| Portfolio analysis: returns, concentration, diversification, risk-return | Thesis: portfolio allocation with each position capped at 12.5 %, Sharpe-ratio and CVaR objectives, results against the index after costs |
| SQL and Python fluency; complex datasets; how data moves through a system | Himode datasets with SQL from PostgreSQL; the assistant's data collected into BigQuery twice per weekday; Programming row |
| Trace discrepancies, validate calculations | Himode: a model ported into Qlib and LEAN with exact prediction parity. Partille: payment files of up to SEK 100 million per day |
| Statement processing | Partille: evaluated OCR-based extraction of invoice data in Python. The assistant ingests report PDFs |
| AI tools for coding and analysis, critically evaluated | Claude Code daily (profile, Tools row). The assistant's output checked on 32 labelled questions |
| Excel or Sheets, financial models | **Weak.** Excel daily at Partille; no financial model in Excel claimed |
| Existing codebase, Git, collaborating on code | Himode: worked inside the existing Qlib and LEAN codebases; Git in the Programming row |
| Clear commercial recommendations | Pricing case recommendation; Himode: presented to the founder which ideas held up |
| Ownership, initiative | Partille (payments, fund accounting); own projects deployed |
| Interest in music and royalties | **Not shown.** Only Douglas can say. See Notes |
| NATO rule | NATO in one line |

## How the CV was tailored

One page in English, ordered Profile, Projects, Experience, Education, Skills (projects first: the pricing case is the
closest thing to underwriting a deal):

- Profile: from raw data to an offer (the pricing case), the thesis with concentration limits, Partille, daily Python,
  SQL and Claude Code, "Relocating to Stockholm".
- Pricing case in three bullets: the model, the simulated loss distribution, the recommendation with margin and
  downside, assumptions and sensitivity.
- Forecasting, the assistant (data pipeline and checked AI output) and NATO in one bullet each.
- Himode in three bullets: data and models, work inside existing codebases with exact parity, the presentation.
- Partille in two bullets: payments and fund accounting, then Power BI and the OCR evaluation.
- MSc with the thesis in two bullets (portfolio, position cap, risk objectives, results). BSc with Financial
  Accounting.
- Skills: programming, quantitative, tools (Claude Code, Excel, Power BI, Visma), languages.

Left out: MCP server, TabPFN, statistics coursework, live stock prices, password manager, drawing program, home
cluster, tutoring, earlier jobs. The thesis title (space).

## Notes

- **DCF, IRR and multiples** are named requirements. Before an interview, practise valuing a decaying royalty stream:
  forecast the yearly cash flow (catalogues usually decay, then flatten), discount it, compute the price that gives a
  target IRR, and the multiple of last year's earnings that the price implies. The pricing case's habit of listing
  assumptions and testing downside carries straight over.
- **Music.** The introduction must say what interests Douglas about the role. If Douglas has an interest in music or
  royalties, it belongs there; if not, the honest angle is the mix of underwriting and code.
- Facts checked: the pricing case README, the thesis abstract (12.5 % position limit), the assistant's README
  (commit f020ebb). Claude Code daily from Douglas (Ericsson AI Lead Engineer, 2026-12-03).
- My wording, for Douglas to check: "Experience turning raw data into an offer", "Ported a direction model into the
  existing Qlib and LEAN codebases", "checked its output on 32 labelled questions".

## Log

- 2026-12-05: created, CV built (one page)
- 2026-12-05: applied (sent via LinkedIn with CV and a short introduction)
