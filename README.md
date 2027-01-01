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
- [x] **Step 2**: Database models (`Property`, `Unit`) and Django Admin
- [x] **Step 3**: Pure Python financial calculation engine + red-flag scoring & unit tests
- [ ] **Step 4**: Input forms and Actual-vs-Target property dashboard
- [ ] **Step 4b**: Editable targets: move `TARGETS` into a `TargetSetting` model, editable in admin and a settings page
- [ ] **Step 5**: Rent roll CSV upload and summary report

## Step 1 Cheat Sheet: Project Setup

### Every time you sit down to work

```bash
cd ~/Documents/odin-project/repos/multires-analyzer
source .venv/bin/activate      # prompt shows (.venv) when active
python manage.py runserver     # http://127.0.0.1:8000, stop with Ctrl+C
```

Tip: keep `runserver` in one terminal tab and run other commands in a second tab.

### What we set up and why

| Item | What it is | Why |
| --- | --- | --- |
| `.venv/` | Virtual environment: this project's own copy of Python packages | Keeps Django out of Fedora's system Python. Hidden folder (`Ctrl+H` in Files, or `ls -la`). |
| `requirements.txt` | List of packages and exact versions | `.venv` isn't on GitHub, so anyone can rebuild it with `pip install -r requirements.txt`. |
| `manage.py` | Django's command-line tool for this project | Runs the server, migrations, shell, tests. |
| `config/` | The project: global settings (`settings.py`) and top-level URLs (`urls.py`) | Named `config` and created with `.` so `manage.py` sits at the repo root. |
| `properties/` | Our app: models, admin, math, tests | One self-contained feature module. |
| `.gitignore` | Files Git should never track | Keeps `.venv/`, `__pycache__/`, `*.pyc`, and `db.sqlite3` off GitHub. |

### Setup commands (run once)

| Command | What it does |
| --- | --- |
| `python3 -m venv .venv` | Creates the virtual environment folder. |
| `pip install django` | Installs Django into `.venv`. |
| `pip freeze > requirements.txt` | Saves the installed package list to a file (`>` redirects output). |
| `django-admin startproject config .` | Creates the project skeleton: `manage.py` and `config/`. |
| `python manage.py startapp properties` | Creates the `properties` app folder. |

### Git basics

| Command | What it does |
| --- | --- |
| `git status` | Shows changed and untracked files. Press `q` to exit if it opens a pager. |
| `git add .` | Stages every change for the next commit. |
| `git commit -m "message"` | Saves a local checkpoint. Works offline; make as many as you like. |
| `git remote add origin <url>` | Links the local repo to GitHub (once). |
| `git push -u origin main` | First push. After that, just `git push`. |
| `git commit --amend -m "new message"` | Rewords the last commit. If already pushed, follow with `git push --force-with-lease`. |

Flow: edit, then `git add`, then `git commit`, then `git push`. Commits live locally until you push.

### Gotchas learned
- A `>` prompt means bash is waiting for you to finish something, usually a missing closing quote. Press `Ctrl+C` and retype.
- Stuck in vim after `git commit` without `-m`: press `Esc`, type `:wq`, press `Enter`. In nano: `Ctrl+O`, `Enter`, `Ctrl+X`.
- Edit files in VS Code with `code filename.py` instead of nano.
- Save a file (`Ctrl+S`) before committing it, or Git commits the old version.

## Step 2 Cheat Sheet: Database Models and Admin

### Files and what they do

| File | What it does |
| --- | --- |
| `config/settings.py` | `'properties'` added to `INSTALLED_APPS` so Django knows our app exists. |
| `properties/models.py` | Defines the tables as Python classes: `Property` (one building) and `Unit` (one apartment in the rent roll). |
| `properties/migrations/` | Auto-generated files describing each change to the tables. Commit them so anyone who clones gets the same tables. |
| `properties/admin.py` | Registers `Property` in Django Admin, with units shown inline on the building's page. |
| `db.sqlite3` | The local database file. Ignored by Git. |

### Database tables

```mermaid
erDiagram
    PROPERTY ||--o{ UNIT : "has many"
    PROPERTY {
        int id PK
        string address
        int num_doors
        decimal purchase_price
        decimal vacancy_rate
        decimal interest_rate
    }
    UNIT {
        int id PK
        int property_id FK
        string unit_label
        decimal monthly_rent
        bool is_occupied
    }
```

One property has zero or more units, linked by a `ForeignKey`. Deleting a property deletes its units (`on_delete=models.CASCADE`).

### How the ORM maps to SQL

| Django | SQL |
| --- | --- |
| A class (`class Unit(models.Model)`) | A table (`properties_unit`) |
| A class attribute (`monthly_rent = ...`) | A column |
| One object of the class | One row |
| `ForeignKey(Property, ...)` | `property_id` column referencing `properties_property(id)` |
| `Property.objects.first()` | `SELECT * FROM properties_property LIMIT 1` |

Django adds the `id` primary key automatically. Money uses `DecimalField` to avoid floating-point rounding errors.

### Key ideas
- **Project vs. app**: the project (`config/`) is the whole site. An app (`properties/`) is one self-contained feature module, plugged in via `INSTALLED_APPS`.
- **`class Meta`**: settings about the table itself, not its columns. We used `verbose_name_plural = "properties"` to fix Django's automatic "Propertys" label in the admin.
- **`related_name="units"`**: lets us write `prop.units.all()` to get a building's units.
- **`TabularInline`**: shows a building's units as a small table on its admin page.

### Commands

| Command | When to use it |
| --- | --- |
| `python manage.py makemigrations` | After changing `models.py`. Writes a migration file describing the change. |
| `python manage.py migrate` | Applies migration files to `db.sqlite3`. Also creates Django's built-in tables on a fresh project. |
| `python manage.py sqlmigrate properties 0001` | Shows the real SQL a migration runs. |
| `python manage.py createsuperuser` | Creates a login for `http://127.0.0.1:8000/admin`. |
| `python manage.py shell` | Python prompt with the project loaded, for trying out code. |

### Gotchas learned
- `code admin` creates a file literally named `admin`. Always include the extension: `code properties/admin.py`.
- In `INSTALLED_APPS`, your own app is just `'properties'`, not `'django.contrib.properties'`.
- `class Meta` must be indented inside the model class, or Python treats it as a separate class.
- Run commands from the project folder (the one with `manage.py`). Use `pwd` if lost.

## Step 3 Cheat Sheet: Financial Engine

### Files and why they exist

| File | What it does | Why it's separate |
| --- | --- | --- |
| `properties/calculations.py` | Pure math functions (NOI, mortgage payment, cap rate...). Numbers in, one number out. | No Django or database, so it's easy to check by hand and test. |
| `properties/analysis.py` | `analyze_property(prop)` pulls a `Property` and its units from the database, runs every calculation, and returns a dictionary of named results. | Connects the database to the math, so `calculations.py` stays pure. |
| `properties/evaluation.py` | `TARGETS` list, `check_target()`, and `evaluate()`. Compares results to targets, gives green/red flags, a 0-100 score, and a recommendation. | Targets are data, not code. Change a number in one place without touching the logic. |
| `properties/tests.py` | 7 unit tests with hand-checked answers. Run with `python manage.py test properties`. | Safety net: if a formula breaks later, a test fails right away. |

### How they connect

```mermaid
flowchart LR
    DB[(Property + Units in database)] --> A[analysis.py<br/>analyze_property]
    C[calculations.py<br/>formulas] --> A
    A -->|results dict| E[evaluation.py<br/>evaluate]
    T[TARGETS list] --> E
    E --> R[Flags + score + recommendation]
```

### Core formulas (the chain)

Percentages are entered the human way (4.5 means 4.5%).

| Metric | Formula |
| --- | --- |
| Gross Operating Income (GOI) | sum of monthly rents × 12 + other annual income |
| Effective Gross Income (EGI) | GOI × (1 − vacancy %) |
| Operating Expenses | fixed yearly expenses + EGI × management % |
| Net Operating Income (NOI) | EGI − operating expenses |
| Loan Amount | purchase price × (1 − down payment %) |
| Monthly Mortgage Payment | P × r / (1 − (1 + r)^−n), where P = loan, r = annual rate ÷ 12, n = years × 12 |
| Annual Debt Service (ADS) | monthly payment × 12 |
| Annual Cash Flow | NOI − ADS |
| Total Cash Required | purchase price × down payment % + purchase costs |

### Key indicators and default targets

| Indicator | Formula | Meaning | Default target |
| --- | --- | --- | --- |
| Cap Rate | NOI ÷ price × 100 | Return if bought all cash; compares buildings regardless of financing | ≥ 6% |
| Cash-on-Cash Return | annual cash flow ÷ total cash required × 100 | Return on the cash you actually put in | ≥ 8% |
| DSCR | NOI ÷ ADS | How many times NOI covers the mortgage; lenders want about 1.2+ | ≥ 1.2 |
| Gross Rent Multiplier (GRM) | price ÷ GOI | Years of gross rent the price equals; lower is better | ≤ 12 |
| Monthly Profit per Door | annual cash flow ÷ 12 ÷ number of doors | Average monthly cushion per unit | ≥ $100 |
| Cost per Door | price ÷ number of doors | Price per unit; compares buildings of different sizes | ≤ $250,000 |
| Payback Period | total cash required ÷ annual cash flow | Years to earn back your cash; none if cash flow is negative | ≤ 15 years |

**Score** = share of targets met × 100. 80+ means "Strong candidate", 50-79 "Worth a closer look", and under 50 "Likely pass".

### Python gotchas learned
- Indentation is the block structure (like C's `{}`). A `return` indented inside a loop ends the function on the first pass.
- In `python manage.py shell`, press Enter twice after an indented block, and restart the shell after editing a file.
- Use `Decimal`, not `float`, for money.

## Local Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver