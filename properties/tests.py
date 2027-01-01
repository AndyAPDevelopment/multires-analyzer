from django.test import TestCase

from decimal import Decimal as D

from django.test import SimpleTestCase

from properties import calculations as calc

from properties.evaluation import check_target, evaluate


# SimpleTestCase = a Django test that doesn't touch the database (fast).
# Every method whose name starts with "test_" runs as its own test.
class CalculationsTest(SimpleTestCase):

    def setUp(self):
        # Runs before each test: the same sample 4-unit building.
        self.goi = calc.gross_operating_income([D("2400")] * 4)
        self.egi = calc.effective_gross_income(self.goi, D("2"))
        self.expenses = calc.total_operating_expenses(
            self.egi, [D("9000"), D("4000"), D("3000")], D("5")
        )
        self.noi = calc.net_operating_income(self.egi, self.expenses)
        loan = calc.loan_amount(D("1300000"), D("20"))
        self.payment = calc.monthly_mortgage_payment(loan, D("4.5"), 25)
        self.ads = calc.annual_debt_service(self.payment)

    def test_income(self):
        # 4 units x $2,400 x 12 months, then minus 2% vacancy.
        self.assertEqual(self.goi, D("115200"))
        self.assertEqual(self.egi, D("112896"))

    def test_noi(self):
        # EGI minus $16,000 fixed costs and 5% management.
        self.assertEqual(self.noi, D("91251.20"))

    def test_mortgage_payment(self):
        # Compare after rounding to cents, since the raw result has many decimals.
        self.assertEqual(round(self.payment, 2), D("5780.66"))

    def test_key_indicators(self):
        self.assertEqual(round(calc.cap_rate(self.noi, D("1300000")), 2), D("7.02"))
        self.assertEqual(round(calc.debt_service_coverage_ratio(self.noi, self.ads), 2), D("1.32"))

    def test_payback_none_when_losing_money(self):
        # A building that loses money never pays back your cash.
        self.assertIsNone(calc.payback_period_years(D("100000"), D("-500")))

class EvaluationTest(SimpleTestCase):

    def test_check_target_rules(self):
        # "min" passes at or above the target, "max" passes at or below it.
        self.assertTrue(check_target(D("1.3"), "min", D("1.2")))
        self.assertFalse(check_target(D("1.1"), "min", D("1.2")))
        self.assertTrue(check_target(D("10"), "max", D("12")))
        # A missing value (like no payback) always counts as a red flag.
        self.assertFalse(check_target(None, "max", D("15")))

    def test_all_targets_met_scores_100(self):
        # A made-up dream deal that beats every target.
        great_deal = {
            "cap_rate": D("9"), "cash_on_cash": D("12"), "dscr": D("1.5"),
            "grm": D("8"), "monthly_profit_per_door": D("300"),
            "cost_per_door": D("150000"), "payback_years": D("8"),
        }
        report = evaluate(great_deal)
        self.assertEqual(report["score"], 100)
        self.assertEqual(report["recommendation"], "Strong candidate")