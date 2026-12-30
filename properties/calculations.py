"""
Financial calculations for evaluating a multi-residential property.

Plain Python functions with no Django code.
Money and percentages use Decimal to avoid floating-point rounding errors.
Percent inputs are written the human way (4.5 means 4.5%).
"""

from decimal import Decimal

ZERO = Decimal("0")

def to_rate(pct):
    # Turn a percentage like 4.5 into a rate like 0.045 for the math.
    return Decimal(pct) / Decimal("100")



# ---------- Income ----------

def gross_operating_income(monthly_rents, other_annual_income=ZERO):
    # GOI: total yearly income if every unit is rented, plus parking, laundry, etc.
    return sum(monthly_rents, ZERO) * 12 + other_annual_income

def effective_gross_income(goi, vacancy_rate_pct):
    # EGI: income after setting aside a share for empty units (vacancy).
    return goi * (1 - to_rate(vacancy_rate_pct))

# ---------- X ----------



# ---------- Expenses ----------

def total_operating_expenses(egi, fixed_expenses, management_pct):
    # Fixed yearly costs (taxes, insurance, utilities...) plus management,
    # which is charged as a percentage of the income actually collected (EGI).
    return sum(fixed_expenses, ZERO) + egi * to_rate(management_pct)

def net_operating_income(egi, total_expenses):
    # NOI: yearly profit before mortgage payments. Most metrics build on this.
    return egi - total_expenses

# ---------- X ----------



# ---------- Financing ----------

def loan_amount(purchase_price, down_payment_pct):
    # How much we borrow: the price minus the down payment.
    return purchase_price * (1- to_rate(down_payment_pct))

def monthly_mortgage_payment(principal, annual_rate_pct, amortization_years):
    
    # Standard amortized loan formula: P * r / (1 - (1 + r) ** -n)

    r = to_rate(annual_rate_pct) / 12 # monthly interest rate
    n = amortization_years * 12 # total number of monthly payments

    if r == 0:
        return principal / n # no interest: just split it evenly
    return principal * r / (1 - (1 + r) ** -n)

def annual_debt_service(monthly_payment):
    # ADS: everything paid to the lender in a year.
    return monthly_payment * 12

def annual_cash_flow(noi, ads): 
    # What actually lands in your pocket each year after the mortgage.
    return noi - ads

def total_cash_required(purchase_price, down_payment_pct, purchase_costs):
    # Cash needed to close: down payment plus appraisal, legal, inspection, etc.
    down_payment = purchase_price * to_rate(down_payment_pct)
    return down_payment + sum(purchase_costs, ZERO)

# ---------- X ----------



# ---------- Key indicators ----------

def cap_rate(noi, purchase_price):
    # % return if you bought with all cash. Compares buildings regardless of financing.
    return noi / purchase_price * 100

def cash_on_cash_return(annual_cf, cash_required):
    # % return on the cash you actually put in.
    return annual_cf / cash_required * 100

def debt_service_coverage_ratio(noi, ads):
    # DSCR: how many times NOI covers the mortgage. Lenders want about 1.2 or more.
    return noi / ads

def gross_rent_multiplier(purchase_price, goi):
    # GRM: how many years of gross rent the price equals. Lower is better.
    return purchase_price / goi

def cost_per_door(purchase_price, num_doors):
    # Price per unit. A quick way to compare buildings of different sizes.
    return purchase_price / num_doors

def monthly_profit_per_door(annual_cf, num_doors):
    # Average monthly cash flow each unit brings in.
    return annual_cf / 12 / num_doors

def payback_period_years(cash_required, annual_cf):
    # Years of cash flow to earn back your cash. None if it never pays back.
    if annual_cf <= 0:
        return None
    return cash_required / annual_cf

# ---------- X ----------