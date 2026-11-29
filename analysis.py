"""Numbers behind the report Case_Douglas_Fernstedt.pdf.

Put this script in the same folder as the case file
"Case Protector Analyst 2026 .xlsx" and run:
    python3 analysis.py

The output follows the sections of the report. Only numpy is needed: the
Excel file is read with the standard library.
"""

import datetime
import math
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path
from typing import NamedTuple

import numpy as np

# The case file, expected in the same folder as this script. The file as sent
# has a space before ".xlsx", so the name is matched with or without it.
CASE_FILE_PATTERN = "Case Protector Analyst 2026*.xlsx"


def find_case_file():
    """Return the path of the case file next to this script."""
    folder = Path(__file__).parent
    matches = sorted(folder.glob(CASE_FILE_PATTERN))
    if not matches:
        raise SystemExit(f"Case file not found. Put it in {folder}")
    return matches[0]


XLSX = find_case_file()

# An xlsx file is a zip archive, and the 'Claims' tab is this sheet inside it.
CLAIMS_SHEET = "xl/worksheets/sheet2.xml"

# Given by the case.
VEHICLES = {2022: 1, 2023: 2, 2024: 87, 2025: 100}
VEHICLES_2026 = 100
INFLATION = 0.05
COMPETITOR_PREMIUM = 450_000

# Chosen in the report.
ALL_YEARS = (2022, 2023, 2024, 2025)
PRICING_YEAR = 2026
RECOMMENDED_PREMIUM = 400_000
PREMIUM_LEVELS = (300_000, 330_000, 375_000, 400_000, 425_000, 450_000)
FULL_CREDIBILITY_CLAIMS = 1082
N_SIM = 100_000
SEED = 2026


class Claim(NamedTuple):
    date: datetime.date
    year: int
    cost: float  # SEK, in the prices of the claim year


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------

def read_claims(path):
    """Return every row of the 'Claims' tab as a Claim."""
    ns = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    with zipfile.ZipFile(path) as xlsx:
        sheet = ET.fromstring(xlsx.read(CLAIMS_SHEET))

    excel_day_zero = datetime.date(1899, 12, 30)  # Excel stores dates as day numbers
    claims = []
    for row in list(sheet.iter(ns + "row"))[1:]:  # skip the header row
        cells = row.findall(ns + "c")
        day_number, year, cost = [cell.find(ns + "v").text for cell in cells]
        date = excel_day_zero + datetime.timedelta(days=int(day_number))
        claims.append(Claim(date, int(year), float(cost)))
    return claims


def inflation_factor(year, inflation):
    """Factor that moves an amount from the given year to the 2026 price level."""
    return (1 + inflation) ** (PRICING_YEAR - year)


def costs_at_2026_prices(claims, inflation):
    """The cost of every claim, moved to the 2026 price level."""
    return np.array(
        [claim.cost * inflation_factor(claim.year, inflation) for claim in claims]
    )


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------

def estimate(claims, years, inflation):
    """Estimates for 2026 from the claims of the given years.

    The model is N ~ Poisson(w * frequency) claims with independent amounts X,
    so that E[S] = w * frequency * E[X] and Var[S] = w * frequency * E[X^2].
    """
    used = [claim for claim in claims if claim.year in years]
    x = costs_at_2026_prices(used, inflation)
    n = len(x)
    exposure = sum(VEHICLES[year] for year in years)
    w = VEHICLES_2026

    frequency = n / exposure  # claims per vehicle year
    severity = x.mean()       # cost per claim, nil claims included

    # Number of claims: estimation error, random variation in 2026, and both.
    se_claims = w * math.sqrt(n) / exposure
    sd_claims_2026 = math.sqrt(w * frequency)

    # Claim cost: the same three. E[X^2] is estimated by the mean of x^2.
    se_cost = w * math.sqrt((x**2).sum()) / exposure
    sd_cost_2026 = math.sqrt(w * frequency * (x**2).mean())

    return {
        "x": x,
        "claims": n,
        "exposure": exposure,
        "frequency": frequency,
        "severity": severity,
        "expected_claims": w * frequency,
        "se_claims": se_claims,
        "sd_claims_2026": sd_claims_2026,
        "sd_claims_total": math.hypot(se_claims, sd_claims_2026),
        "expected_cost": w * frequency * severity,
        "se_cost": se_cost,
        "sd_cost_2026": sd_cost_2026,
        "sd_cost_total": math.hypot(se_cost, sd_cost_2026),
    }


def simulate_2026(est, rng):
    """Simulate the 2026 claim cost N_SIM times with the bootstrap.

    Step 1 redraws the history, which reflects the estimation error.
    Step 2 draws 2026 from that history, which reflects the random variation.
    """
    x, n, exposure = est["x"], est["claims"], est["exposure"]
    cost = np.zeros(N_SIM)
    for i in range(N_SIM):
        # Step 1: a new history.
        n_history = rng.poisson(n)
        if n_history == 0:
            continue  # no claims in the history, so none in 2026
        history = rng.choice(x, n_history)

        # Step 2: 2026, with the frequency and the amounts of that history.
        frequency = n_history / exposure
        n_2026 = rng.poisson(VEHICLES_2026 * frequency)
        cost[i] = rng.choice(history, n_2026).sum()
    return cost


# ---------------------------------------------------------------------------
# Output, in the order of the report
# ---------------------------------------------------------------------------

def print_data(claims):
    """Section 2: Table 1 and the five observations."""
    print("DATA")
    print("  year   vehicles  claims  nil     cost  "
          "claims/vehicle  cost/vehicle  cost/claim")
    for year in ALL_YEARS:
        costs = [claim.cost for claim in claims if claim.year == year]
        print_data_row(year, VEHICLES[year], costs)
    print_data_row("total", sum(VEHICLES.values()), [claim.cost for claim in claims])

    costs = np.array([claim.cost for claim in claims])
    paid = costs[costs > 0]
    five_largest = np.sort(costs)[-5:].sum()
    print(f"  paid claims: {len(paid)}, mean {paid.mean():,.0f}, "
          f"median {np.median(paid):,.0f}")
    print(f"  largest claim: {costs.max():,.0f}")
    print(f"  five largest claims: {five_largest / costs.sum():.0%} of the total cost")

    repeated = Counter((claim.year, claim.cost) for claim in claims if claim.cost > 0)
    for (year, cost), count in repeated.items():
        if count > 1:
            print(f"  repeated amount in {year}: {cost:,.2f} occurs {count} times")


def print_data_row(label, vehicles, costs):
    n, nil, total = len(costs), costs.count(0), sum(costs)
    print(f"  {label!s:5}  {vehicles:8d}  {n:6d}  {nil:3d}  {total:7,.0f}  "
          f"{n / vehicles:14.2f}  {total / vehicles:12,.0f}  {total / n:10,.0f}")


def print_assumption_checks(claims):
    """Section 3: what the claim dates say about A1 and A3."""
    print("\nASSUMPTION CHECKS")
    for year in (2024, 2025):
        months = {claim.date.month for claim in claims if claim.year == year}
        print(f"  A1: {year} has claims in {len(months)} of 12 months")

    claims_per_date = Counter(claim.date for claim in claims)
    for date, count in claims_per_date.items():
        if count > 1:
            costs = [claim.cost for claim in claims if claim.date == date]
            print(f"  A3: {date} has {count} claims, with costs {costs}")


def print_claim_count(base):
    """Question 1."""
    low = base["expected_claims"] - 1.96 * base["sd_claims_total"]
    high = base["expected_claims"] + 1.96 * base["sd_claims_total"]
    print("\nQUESTION 1: NUMBER OF CLAIMS IN 2026")
    print(f"  frequency         {base['frequency']:.3f}  "
          f"({base['claims']} claims / {base['exposure']} vehicle years)")
    print(f"  expected claims   {base['expected_claims']:.1f}")
    print(f"  estimation error  {base['se_claims']:.1f}")
    print(f"  random variation  {base['sd_claims_2026']:.1f}")
    print(f"  both together     {base['sd_claims_total']:.1f}")
    print(f"  95% range         {low:.0f} to {high:.0f}  (normal approximation)")


def print_claim_cost(claims, base):
    """Question 2: Table 2, the estimates and their uncertainty."""
    print("\nQUESTION 2: CLAIM COST IN 2026")
    print("  year     cost  factor  cost at 2026 prices")
    for year in ALL_YEARS:
        cost = sum(claim.cost for claim in claims if claim.year == year)
        factor = inflation_factor(year, INFLATION)
        print(f"  {year}  {cost:7,.0f}  {factor:.4f}  {cost * factor:19,.0f}")
    total = sum(claim.cost for claim in claims)
    print(f"  total {total:7,.0f}          {base['x'].sum():19,.0f}")

    print(f"  severity          {base['severity']:9,.0f}")
    print(f"  expected cost     {base['expected_cost']:9,.0f}  "
          f"({base['expected_cost'] / VEHICLES_2026:,.0f} per vehicle)")
    print(f"  estimation error  {base['se_cost']:9,.0f}  "
          f"({base['se_cost'] / base['expected_cost']:.0%} of the expected cost)")
    print(f"  random variation  {base['sd_cost_2026']:9,.0f}")
    print(f"  both together     {base['sd_cost_total']:9,.0f}")


def print_simulation(sim):
    """Question 2: Table 3."""
    print("\n  simulated claim cost")
    print(f"  mean {sim.mean():,.0f}, standard deviation {sim.std():,.0f}")
    for percent in (50, 75, 90, 95):
        print(f"  percentile {percent}%  {np.percentile(sim, percent):9,.0f}")


def print_premium(base, sim):
    """Question 3: Table 4 and the figures behind the recommendation."""
    print("\nQUESTION 3: PREMIUM")
    print("  premium  expected loss ratio  P(claims > premium)")
    for premium in PREMIUM_LEVELS:
        print(f"  {premium:7,}  {base['expected_cost'] / premium:19.0%}  "
              f"{(sim > premium).mean():19.0%}")

    margin = RECOMMENDED_PREMIUM - base["expected_cost"]
    two_standard_errors = base["expected_cost"] + 2 * base["se_cost"]
    print(f"  recommended premium        {RECOMMENDED_PREMIUM:9,}")
    print(f"  expected margin            {margin:9,.0f}  "
          f"({margin / base['sd_cost_total']:.1f} standard deviations)")
    print(f"  expected cost + 2 std err  {two_standard_errors:9,.0f}")
    undercut = 1 - RECOMMENDED_PREMIUM / COMPETITOR_PREMIUM
    print(f"  below the competitor       {undercut:9.0%}")
    print(f"  share of the {FULL_CREDIBILITY_CLAIMS:,} claims for full credibility: "
          f"{base['claims'] / FULL_CREDIBILITY_CLAIMS:.0%}")


def print_sensitivity(claims, base):
    """Question 4 and Section 6: Table 5."""
    cases = [
        ("all years, 5% inflation (base case)", ALL_YEARS, INFLATION),
        ("all years, no inflation", ALL_YEARS, 0.0),
        ("only 2024 and 2025, 5% inflation", (2024, 2025), INFLATION),
        ("only 2024, 5% inflation", (2024,), INFLATION),
        ("only 2025, 5% inflation", (2025,), INFLATION),
    ]
    print("\nQUESTION 4 AND SENSITIVITY")
    print(f"  {'choice':36}  claims     cost  against base case")
    for label, years, inflation in cases:
        case = estimate(claims, years, inflation)
        change = case["expected_cost"] / base["expected_cost"] - 1
        print(f"  {label:36}  {case['expected_claims']:6.1f}  "
              f"{case['expected_cost']:7,.0f}  {change:+17.1%}")

    no_inflation = estimate(claims, ALL_YEARS, 0.0)
    effect = base["expected_cost"] / no_inflation["expected_cost"] - 1
    print(f"  effect of inflation on the expected cost: {effect:+.1%}")


def print_poisson_fit(claims):
    """Section 7: two simple checks of the Poisson model."""
    print("\nPOISSON FIT")

    # 1. Do 2024 and 2025 have the same frequency? Compare the difference
    #    with its standard error.
    n_2024 = sum(1 for claim in claims if claim.year == 2024)
    n_2025 = sum(1 for claim in claims if claim.year == 2025)
    rate_2024 = n_2024 / VEHICLES[2024]
    rate_2025 = n_2025 / VEHICLES[2025]
    se_difference = math.sqrt(
        n_2024 / VEHICLES[2024] ** 2 + n_2025 / VEHICLES[2025] ** 2
    )
    print(f"  frequency 2024 {rate_2024:.3f}, 2025 {rate_2025:.3f}: "
          f"difference {rate_2024 - rate_2025:.3f}, standard error {se_difference:.3f}")

    # 2. A Poisson count has variance equal to its mean.
    monthly = np.array([
        sum(1 for claim in claims if claim.year == year and claim.date.month == month)
        for year in (2024, 2025)
        for month in range(1, 13)
    ])
    mean, variance = monthly.mean(), monthly.var(ddof=1)
    print(f"  claims per month 2024 to 2025: mean {mean:.2f}, variance {variance:.2f}, "
          f"variance / mean {variance / mean:.2f}")


def main():
    claims = read_claims(XLSX)
    base = estimate(claims, ALL_YEARS, INFLATION)
    sim = simulate_2026(base, np.random.default_rng(SEED))

    print_data(claims)
    print_assumption_checks(claims)
    print_claim_count(base)
    print_claim_cost(claims, base)
    print_simulation(sim)
    print_premium(base, sim)
    print_sensitivity(claims, base)
    print_poisson_fit(claims)


if __name__ == "__main__":
    main()
