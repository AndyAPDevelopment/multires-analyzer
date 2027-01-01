from decimal import Decimal as D

# Targets for the Actual vs. Target panel.
# "min" = the actual value must be at least the target (higher is better).
# "max" = the actual value must be at most the target (lower is better).
# These are starting points; tune them to your market and strategy.

TARGETS = [
    {"metric": "cap_rate", "label": "Cap Rate (%)", "rule": "min", "target": D("6")},
    {"metric": "cash_on_cash", "label": "Cash-on-Cash Return (%)", "rule": "min", "target": D("8")},
    {"metric": "dscr", "label": "Debt Service Coverage Ratio", "rule": "min", "target": D("1.2")},
    {"metric": "grm", "label": "Gross Rent Multiplier", "rule": "max", "target": D("12")},
    {"metric": "monthly_profit_per_door", "label": "Monthly Profit per Door ($)", "rule": "min", "target": D("100")},
    {"metric": "cost_per_door", "label": "Cost per Door ($)", "rule": "max", "target": D("250000")},
    {"metric": "payback_years", "label": "Payback Period (years)", "rule": "max", "target": D("15")},
]

def check_target(actual, rule, target):
    # True = green flag (target met), False = red flag (target missed).

    if actual is None:
        # e.g. a payback period that never happens
        return False
    
    if rule == "min":
        return actual >= target
    return actual <= target

def evaluate(results):
    #Compare the results from analyze_property() against TARGETS and score the deal.

    indicators = []
    for t in TARGETS:

        # copy the target so we don't change TARGETS
        row = dict(t)

        # look up the matching metric by name
        row["actual"] = results[t["metric"]]
        row["passed"] = check_target(row["actual"], t["rule"], t["target"])
        indicators.append(row)

    # Score = share of targets met, from 0 to 100.
    passed_count = len([row for row in indicators if row["passed"]])
    score = round(D(passed_count) / len(indicators) * 100)

    if score >= 80:
        recommendation = "Strong candidate"
    elif score >= 50:
        recommendation = "Worth a closer look"
    else:
        recommendation = "Likely pass"

    return {"indicators": indicators, "score": score, "recommendation": recommendation}