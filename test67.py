"""
MEGA LAB: Company Data Analyzer (One Program, Multi-Tasks)

You will build ONE program that:
1) Cleans company employee data
2) Computes department summaries
3) Computes employee scores & rankings
4) Uses a JSON config file
5) Exports a final JSON report

Data Structure:
company -> departments -> employees -> {name, salary, years, performance}
Example:
company["IT"]["E201"]["salary"] -> 18000

-------------------------------------------------------------------
STUDENT INSTRUCTIONS:
- Complete each TASK in order.
- Do NOT change the provided data keys unless asked.
- Write clean, readable code.
-------------------------------------------------------------------
"""

import json
from typing import Dict, Any, Optional, List


# ============================================================
# STARTER DATA (Nested Structure)
# ============================================================

company: Dict[str, Dict[str, Dict[str, Any]]] = {
    "Sales": {
        "E101": {"name": "Reem", "salary": 12000, "years": 2, "performance": "high"},
        "E102": {"name": "Fahad", "salary": 15000, "years": 4, "performance": "med"},
        "E103": {"name": "Lama", "salary": None, "years": 1, "performance": "low"},   # missing salary
    },
    "IT": {
        "E201": {"name": "Noura", "salary": 18000, "years": 5, "performance": "high"},
        "E202": {"name": "Ali", "salary": 16000, "years": 3, "performance": "med"},
        "E203": {"name": "Saad", "salary": -5000, "years": 2, "performance": "high"},  # invalid salary
    },
    "HR": {
        "E301": {"name": "Mona", "salary": 11000, "years": 6, "performance": "low"},
        "E302": {"name": "Hessa", "salary": 13000, "years": None, "performance": "med"},  # missing years
    },
}


# ============================================================
# TASK 0 (JSON Config) - Create/Load config.json
# ============================================================
"""
Create a file named config.json next to this script with this content:

{
  "min_salary": 0,
  "bonus_per_year": 200,
  "perf_weights": {"low": 0, "med": 1, "high": 2},
  "report_file": "company_report.json"
}

Then load it using load_config().
"""

def load_config(path: str = "67.json") -> Dict[str, Any]:
    """
    TASK 0.1
    - Read JSON config from file.
    - Return it as a dictionary.
    """
    with open(path, "r", encoding="utf-8") as f: 
       config= json.load(f)

       print(config)
    # TODO: implement
    raise NotImplementedError
load_config("67.json")


# ============================================================
# TASK 1 (Functions & Cleaning) - Day 1 / Day 2 vibe
# ============================================================

def clean_salary(salary: Any, min_salary: int) -> Optional[float]:
    """
    TASK 1.1
    Rules:
    - If salary is None -> return None
    - If salary is not a number -> return None
    - If salary < min_salary -> return None
    - Otherwise return salary as float
    """
    if salary is None or salary is not int or salary < min_salary:
        return None
    else:
        return float(salary)
    # TODO: implement
    raise NotImplementedError
clean_salary(company)

def clean_years(years: Any) -> Optional[int]:
    """
    TASK 1.2
    Rules:
    - If years is None -> return None
    - If not an int -> return None
    - If years < 0 -> return None
    - Otherwise return years
    """
    if years == None or years != int or years < 0:
        return None
    else:
       return years 
    
    # TODO: implement
    raise NotImplementedError
clean_years(company)
def apply_cleaning(company_data: Dict[str, Dict[str, Dict[str, Any]]],
                   min_salary: int) -> None:
    """
    TASK 1.3
    - Modify company_data IN PLACE.
    - For every employee:
        employee["salary"] = clean_salary(...)
        employee["years"]  = clean_years(...)

    HINT:
    for dept_name, employees in company_data.items():
        for emp_id, emp in employees.items():
            ...
    """

          
    employee=company.values
    for dept_name, employees in company_data.items():
        for emp_id, emp in employees.items():
            employee["salary"] = clean_salary()
            employee["years"]  = clean_years()

    # TODO: implement
    raise NotImplementedError


# ============================================================
# TASK 2 (Nested Dict Access & Department Stats) - Day 4 vibe
# ============================================================

def get_employee(company_data: Dict[str, Dict[str, Dict[str, Any]]],
                 department: str,
                 emp_id: str) -> Optional[Dict[str, Any]]:
    """
    TASK 2.1
    - Return the employee dict if found, else return None.
    - Use .get() safely.
    """
    if 
    # TODO: implement
    raise NotImplementedError


def department_salary_stats(company_data: Dict[str, Dict[str, Dict[str, Any]]],
                            department: str) -> Dict[str, Any]:
    """
    TASK 2.2
    For a given department, compute:
    - count_employees
    - count_valid_salaries (salary not None)
    - mean_salary (ignore None salaries)
    - max_salary (ignore None salaries)
    - min_salary (ignore None salaries)

    Return result as a dict.

    HINT:
    salaries = [emp["salary"] for emp in employees.values() if emp["salary"] is not None]
    """
    # TODO: implement
    raise NotImplementedError


def company_overview(company_data: Dict[str, Dict[str, Dict[str, Any]]]) -> Dict[str, Any]:
    """
    TASK 2.3
    Build a summary dict:
    - departments: list of department names
    - total_employees
    - missing_salary_count
    - missing_years_count
    """
    # TODO: implement
    raise NotImplementedError


# ============================================================
# TASK 3 (Encoding + Score Calculation) - Day 2/3 vibe
# ============================================================

def encode_performance(label: Any, perf_weights: Dict[str, int]) -> int:
    """
    TASK 3.1
    - Convert performance label to number using perf_weights.
    - If label not found -> return -1
    """
    # TODO: implement
    raise NotImplementedError


def compute_employee_score(salary: Optional[float],
                           years: Optional[int],
                           perf_code: int,
                           bonus_per_year: int) -> Optional[float]:
    """
    TASK 3.2
    Define a simple score:
    score = salary + (years * bonus_per_year) + (perf_code * 500)

    Rules:
    - If salary is None OR years is None OR perf_code == -1 -> return None
    - Otherwise return score
    """
    # TODO: implement
    raise NotImplementedError


def add_scores(company_data: Dict[str, Dict[str, Dict[str, Any]]],
               perf_weights: Dict[str, int],
               bonus_per_year: int) -> None:
    """
    TASK 3.3
    - For each employee, create:
        emp["perf_code"]
        emp["score"]
    - Modify IN PLACE.
    """
    # TODO: implement
    raise NotImplementedError


# ============================================================
# TASK 4 (Ranking & Reporting) - Integration Task
# ============================================================

def top_employees(company_data: Dict[str, Dict[str, Dict[str, Any]]],
                  k: int = 3) -> List[Dict[str, Any]]:
    """
    TASK 4.1
    Return top-k employees across the whole company based on "score" (descending).

    Rules:
    - Ignore employees with score None
    - Each result should include:
        department, emp_id, name, score
    """
    # TODO: implement
    raise NotImplementedError


def build_report(company_data: Dict[str, Dict[str, Dict[str, Any]]],
                 config: Dict[str, Any]) -> Dict[str, Any]:
    """
    TASK 4.2
    Build final report dict containing:
    - overview (from company_overview)
    - department_stats (for each department)
    - top_employees (top 3 by score)
    """
    # TODO: implement
    raise NotImplementedError


# ============================================================
# TASK 5 (Save Report to JSON) - Day 5 vibe
# ============================================================

def save_report(report: Dict[str, Any], filename: str) -> None:
    """
    TASK 5.1
    Save report to JSON with nice formatting.

    HINT:
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    """
    # TODO: implement
    raise NotImplementedError


# ============================================================
# MAIN PROGRAM
# ============================================================

def main() -> None:
    config = load_config("config.json")

    # Step 1: Clean
    apply_cleaning(company, min_salary=config["min_salary"])

    # Step 2: Encode + Score
    add_scores(company,
               perf_weights=config["perf_weights"],
               bonus_per_year=config["bonus_per_year"])

    # Step 3: Build report
    report = build_report(company, config)

    # Step 4: Save
    save_report(report, config["report_file"])

    # Quick view
    print("✅ Report saved to:", config["report_file"])
    print("Overview:", report["overview"])
    print("Top employees:", report["top_employees"])


if __name__ == "__main__":
    main()
