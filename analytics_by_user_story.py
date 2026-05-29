from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

API_BASE_URL = "http://localhost:8080/api/analytics"
OUTPUT_DIR = Path("charts")
OUTPUT_DIR.mkdir(exist_ok=True)


def read_csv(endpoint_name: str) -> pd.DataFrame:
    url = f"{API_BASE_URL}/{endpoint_name}.csv"
    try:
        return pd.read_csv(url)
    except Exception as exc:
        raise RuntimeError(f"Could not read {url}. Make sure the Spring Boot backend is running.") from exc


def save_bar_chart(series, title: str, xlabel: str, ylabel: str, filename: str):
    series = series.fillna("Not defined") if hasattr(series, "fillna") else series
    counts = series.value_counts().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    counts.plot(kind="bar")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=160)
    plt.close()


def save_histogram(series, title: str, xlabel: str, ylabel: str, filename: str):
    values = pd.to_numeric(series, errors="coerce").dropna()
    plt.figure(figsize=(10, 6))
    values.plot(kind="hist", bins=6)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / filename, dpi=160)
    plt.close()


def user_story_01_users(users: pd.DataFrame):
    # HU-01: As an HR user, I need to register and authenticate users.
    save_bar_chart(users["documentType"], "HU-01 Users by document type", "Document type", "Users", "hu01_users_by_document_type.png")
    save_histogram(users["age"], "HU-01 User age distribution", "Age", "Users", "hu01_user_age_distribution.png")


def user_story_02_employees(employees: pd.DataFrame):
    # HU-02: As an HR analyst, I need to manage employee records.
    save_bar_chart(employees["department"], "HU-02 Employees by department", "Department", "Employees", "hu02_employees_by_department.png")
    save_bar_chart(employees["status"], "HU-02 Employees by status", "Status", "Employees", "hu02_employees_by_status.png")


def user_story_03_contracts(contracts: pd.DataFrame):
    # HU-03: As a contract manager, I need to manage contract lifecycle data.
    save_bar_chart(contracts["contractType"], "HU-03 Contracts by type", "Contract type", "Contracts", "hu03_contracts_by_type.png")
    save_bar_chart(contracts["status"], "HU-03 Contracts by status", "Status", "Contracts", "hu03_contracts_by_status.png")


def main():
    users = read_csv("users")
    employees = read_csv("employees")
    contracts = read_csv("contracts")

    user_story_01_users(users)
    user_story_02_employees(employees)
    user_story_03_contracts(contracts)

    print("Analytics completed. Charts generated in:", OUTPUT_DIR.resolve())
    for chart in sorted(OUTPUT_DIR.glob("*.png")):
        print("-", chart.name)


if __name__ == "__main__":
    main()
