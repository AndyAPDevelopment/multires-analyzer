from properties import calculations as calc

def analyze_property(prop):

    """Run every calculation for one Property and return the results as a dict."""

    # --- Gather inputs from the database ---
    # prop.units works because of related_name="units" on Unit's ForeignKey.

    monthly_rents = [unit.monthly_rent for unit in prop.units.all()]
    
    fixed_expenses = [
        prop.property_taxes, prop.insurance, prop.utilities,
        prop.maintenance, prop.other_expenses,
    ]

    purchase_costs = [
        prop.appraisal_fee, prop.legal_fees, prop.inspection_fee,
        prop.land_transfer_tax, prop.financing_fees,
    ]

    # --- Income and expenses ---
    goi = calc.gross_operating_income(monthly_rents, prop.other_annual_income)
    egi = calc.effective_gross_income(goi, prop.vacancy_rate)
    expenses = calc.total_operating_expenses(egi, fixed_expenses, prop.management_pct)
    noi = calc.net_operating_income(egi, expenses)

    # --- Financing and cash flow ---
    loan = calc.loan_amount(prop.purchase_price, prop.down_payment_pct)
    payment = calc.monthly_mortgage_payment(loan, prop.interest_rate, prop.amortization_years)
    ads = calc.annual_debt_service(payment)
    cash_flow = calc.annual_cash_flow(noi, ads)
    cash_required = calc.total_cash_required(
        prop.purchase_price, prop.down_payment_pct, purchase_costs
    )

    # --- Results, in one dictionary (like a struct of named values) ---
    return {
        "goi": goi,
        "egi": egi,
        "total_expenses": expenses,
        "noi": noi,
        "monthly_payment": payment,
        "annual_debt_service": ads,
        "annual_cash_flow": cash_flow,
        "total_cash_required": cash_required,
        "cap_rate": calc.cap_rate(noi, prop.purchase_price),
        "cash_on_cash": calc.cash_on_cash_return(cash_flow, cash_required),
        "dscr": calc.debt_service_coverage_ratio(noi, ads),
        "grm": calc.gross_rent_multiplier(prop.purchase_price, goi),
        "cost_per_door": calc.cost_per_door(prop.purchase_price, prop.num_doors),
        "monthly_profit_per_door": calc.monthly_profit_per_door(cash_flow, prop.num_doors),
        "payback_years": calc.payback_period_years(cash_required, cash_flow),
    }