# Pricing a motor fleet for 2026

A pricing case from the recruitment process for an insurance analyst role
(Case Protector Analyst 2026), done in November 2026. The case gives four
years of claims for one motor fleet and asks for:

1. the expected number of claims in 2026,
2. the expected claim cost in 2026,
3. a premium for 2026, given that the nearest competitor asks 450,000 SEK,
4. whether the claims should be adjusted for inflation.

The report is `Case_Douglas_Fernstedt.pdf`. The numbers in it come from
`analysis.py`.

## Answers

| Question | Answer |
| --- | --- |
| Number of claims in 2026 | About 36, of which 18 are expected to lead to a payment. 95% range about 21 to 50 |
| Claim cost in 2026 | About 261,000 SEK. Standard error 68,000 SEK (26%). With the random variation of one year added, the standard deviation of the actual cost is 116,000 SEK |
| Premium | 400,000 SEK. Expected margin 139,000 SEK (loss ratio 65%), a loss in about one year in eight, and 11% below the competitor |
| Inflation | Yes. Moving the claims to the 2026 price level raises the expected claim cost by 8% |

## Method

- **Frequency and severity.** The number of claims is Poisson with the
  exposure in vehicle years, and the total cost is a compound Poisson sum, so
  `E[S] = w * frequency * severity` and `Var[S] = w * frequency * E[X^2]`.
- **No GLM.** The data has one fleet and no rating factors. A Poisson and
  gamma GLM would return the same averages, so the report uses them directly
  and spends the effort on the assumptions and the uncertainty.
- **No fitted distribution for the claim amounts.** The 68 observed amounts,
  moved to 2026 prices at 5% a year, are used as they are. 34 paid claims are
  too few to check a gamma fit.
- **Two kinds of uncertainty.** The estimation error (how well four years of
  claims pin down the expected cost) and the random variation of a single
  year are measured separately and then combined.
- **Bootstrap simulation.** 100,000 simulated years in two steps: redraw the
  history, then draw 2026 from that history. The percentiles give the
  probability that the claims exceed each premium level.
- **Checks.** Sensitivity to the years used and to inflation (the base case
  moves by -15% to +6%), and two checks of the Poisson model: the 2024 and
  2025 frequencies differ by 0.016 with a standard error of 0.087, and the
  monthly claim counts vary less than a Poisson model gives (variance about
  one seventh of the mean), so the Poisson ranges are the cautious choice.

The assumptions are listed one by one in Section 3 of the report, each with
its reason, and the limitations are in Section 7.

## Layout

| Path | Content |
| --- | --- |
| `Case_Douglas_Fernstedt.pdf` | The report as handed in, nine pages |
| `Case_Douglas_Fernstedt.tex` | Its LaTeX source |
| `analysis.py` | Every number in the report, printed in the order of its sections |
| `plots/simulated_cost.py` | The figure in the report (`plots/simulated_cost.png`) |

## Data

The case data, an Excel file from the company, is not included in this
repository. The report shows the yearly totals that the analysis starts from
(Table 1).

## How to run

Needs Python 3.11 or later. `analysis.py` needs only numpy and reads the
Excel file with the standard library. The figure also needs matplotlib.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Put the case file `Case Protector Analyst 2026 .xlsx` in this folder, then:

```sh
.venv/bin/python analysis.py               # all numbers in the report
.venv/bin/python plots/simulated_cost.py   # plots/simulated_cost.png
```

The simulation uses a fixed seed, so the output is the same on every run.

To build the report:

```sh
latexmk -pdf Case_Douglas_Fernstedt.tex
```

## References

The report cites Ohlsson and Johansson, *Non-Life Insurance Pricing with
Generalized Linear Models* (2010), Werner and Modlin, *Basic Ratemaking*
(2016), Goldburd et al., *Generalized Linear Models for Insurance Rating*
(2020), and Ross, *Introduction to Probability and Statistics for Engineers
and Scientists* (2014).
