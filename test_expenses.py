import math
import pandas as pd
import numpy as np
from clean_and_analyze import clean_expenses, summarize_by_category


def run_test_suite():
    results = []

    # Case TC-01: Normal execution on expenses.csv + manual Supplies total verification
    raw_df = pd.read_csv("expenses.csv", dtype={"amount": str})
    clean_df, audit = clean_expenses(raw_df)
    summary = summarize_by_category(clean_df)

    # Manual calculation for Supplies:
    # Known valid Supplies rows after dropping duplicate TXN-1004 (650.00):
    # TXN-1001 (240.50), TXN-1004 (650.00), TXN-1010 (195.00), TXN-1013 (275.50)
    # Sorted known Supplies amounts: [195.00, 240.50, 275.50, 650.00] -> median = (240.50 + 275.50)/2 = 258.00
    # Expected Supplies total = 240.50 + 650.00 + 258.00 + 195.00 + 275.50 = 1619.00
    supplies_total = float(summary.loc[summary["category"] == "Supplies", "total_amount"].iloc[0])
    expected_supplies = 1619.00
    passed_tc01 = (
        audit["original_rows"] == 14
        and audit["clean_rows"] == 13
        and math.isclose(supplies_total, expected_supplies, rel_tol=1e-9)
    )
    results.append({
        "case_id": "TC-01",
        "scenario": "Normal dataset (14 raw -> 13 clean) & manual Supplies sum",
        "expected": "13 clean rows; Supplies total = 1619.00 INR (tol 1e-9)",
        "actual": f"{audit['clean_rows']} clean rows; Supplies total = {supplies_total:.2f} INR",
        "status": "PASS" if passed_tc01 else "FAIL",
    })

    # Case TC-02: Boundary - Empty table
    empty_df = pd.DataFrame(columns=["transaction_id", "date", "category", "description", "amount"])
    try:
        clean_expenses(empty_df)
        results.append({
            "case_id": "TC-02",
            "scenario": "Boundary: Empty input table",
            "expected": "Raise ValueError with clear message",
            "actual": "No error raised",
            "status": "FAIL",
        })
    except ValueError as exc:
        results.append({
            "case_id": "TC-02",
            "scenario": "Boundary: Empty input table",
            "expected": "Raise ValueError with clear message",
            "actual": f"ValueError: {exc}",
            "status": "PASS",
        })

    # Case TC-03: Boundary - All-missing amount column
    all_missing_df = pd.DataFrame({
        "transaction_id": ["TXN-201", "TXN-202"],
        "category": ["Events", "Supplies"],
        "amount": ["", np.nan],
    })
    try:
        clean_expenses(all_missing_df)
        results.append({
            "case_id": "TC-03",
            "scenario": "Boundary: All-missing amount column",
            "expected": "Raise ValueError rather than returning 0.00 total",
            "actual": "No error raised",
            "status": "FAIL",
        })
    except ValueError as exc:
        results.append({
            "case_id": "TC-03",
            "scenario": "Boundary: All-missing amount column",
            "expected": "Raise ValueError rather than returning 0.00 total",
            "actual": f"ValueError: {exc}",
            "status": "PASS",
        })

    # Case TC-04: Boundary - Unexpected category
    bad_cat_df = pd.DataFrame({
        "transaction_id": ["TXN-301"],
        "category": ["Travel"],
        "amount": ["500.00"],
    })
    try:
        clean_expenses(bad_cat_df)
        results.append({
            "case_id": "TC-04",
            "scenario": "Boundary: Unexpected category ('Travel')",
            "expected": "Raise ValueError listing unexpected category",
            "actual": "No error raised",
            "status": "FAIL",
        })
    except ValueError as exc:
        results.append({
            "case_id": "TC-04",
            "scenario": "Boundary: Unexpected category ('Travel')",
            "expected": "Raise ValueError listing unexpected category",
            "actual": f"ValueError: {exc}",
            "status": "PASS",
        })

    # Case TC-05: Controlled variation - Mean vs. Median imputation sensitivity
    # Compare Supplies total under median imputation (258.00) vs mean imputation (340.25)
    raw_numeric = pd.to_numeric(raw_df["amount"].astype(str).str.strip(), errors="coerce")
    dedup = raw_df.assign(amount=raw_numeric).drop_duplicates(subset=["transaction_id"], keep="first")
    mean_fill = dedup[dedup["category"] == "Supplies"]["amount"].mean()
    supplies_mean_total = dedup[dedup["category"] == "Supplies"]["amount"].fillna(mean_fill).sum()
    diff = supplies_mean_total - supplies_total
    passed_tc05 = math.isclose(supplies_mean_total, 1701.25, rel_tol=1e-9)
    results.append({
        "case_id": "TC-05",
        "scenario": "Controlled variation: Mean imputation vs Median imputation on Supplies",
        "expected": "Mean imputation yields 1701.25 INR (+82.25 INR higher due to 650.00 outlier)",
        "actual": f"Mean imputation yields {supplies_mean_total:.2f} INR (diff = +{diff:.2f} INR)",
        "status": "PASS" if passed_tc05 else "FAIL",
    })

    report_df = pd.DataFrame(results)
    print(report_df.to_string(index=False))
    return report_df


if __name__ == "__main__":
    run_test_suite()
