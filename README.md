# Week 1 Assessment – Python & Data Engineering

## Folder structure
- `task1/` – Python functions, OOP, exceptions, comprehensions and loops
- `task2/` – CSV/JSON file handling, REST API and environment variables
- `task3/` – NumPy, Pandas data cleaning, joins and four Matplotlib charts
- `task4/` – Jupyter notebook, Git/GitHub workflow and submission checklist

## Setup
1. Create a virtual environment at the repository root:
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Run each task from its folder:
   - `cd task1` then `python src/task1.py`
   - `cd ../task2` then `python src/task2.py`
   - `cd ../task3` then `python src/task3.py`
4. Open `task4/notebooks/assessment.ipynb` in Jupyter.

## Five-line findings summary
1. The employee source dataset contains 8 records across Sales, HR, IT and Finance.
2. Five employees have salaries above 50,000.
3. Chennai has four employees in the supplied dataset.
4. IT has the largest headcount with three employees.
5. Legal is listed in the department master data but has no employees.

## Submission
See `task4/SUBMISSION_CHECKLIST.md`. Do not commit `.env`, API keys or passwords.
