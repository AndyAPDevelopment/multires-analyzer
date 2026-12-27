# Multi-Residential Property Decision Assistant (`multires-analyzer`)

A full-stack Python and Django web application for quickly evaluating multi-residential real estate purchases.

## What It Does (v1)
- Captures property details, purchase costs, financing terms, annual expenses, and a unit-by-unit rent roll
- Calculates core underwriting metrics: GOI, Effective Gross Income, NOI, Annual Debt Service, Total Cash Required, and Monthly/Annual Cash Flow
- Displays an **Actual vs. Target** key indicators panel with red/green flags:
  - Cost per Door
  - Gross Rent Multiplier (GRM)
  - Cap Rate
  - Cash-on-Cash Return (ROI)
  - Avg. Monthly Profit per Door
  - Debt Service Coverage Ratio (DSCR)
  - Payback Period
- Supports rent roll CSV upload and generates a summary report with a recommendation score

## Tech Stack
- Python 3 + Django
- SQLite (local development)
- Django Templates + CSS Flexbox/Grid

## Roadmap
- [x] **Step 1**: Project setup, `.venv`, Django skeleton (`config` + `properties`), initial GitHub push
- [ ] **Step 2**: Database models (`Property`, `Unit`) and Django Admin
- [ ] **Step 3**: Pure Python financial calculation engine + red-flag scoring & unit tests
- [ ] **Step 4**: Input forms and Actual-vs-Target property dashboard
- [ ] **Step 5**: Rent roll CSV upload and summary report

## Local Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver