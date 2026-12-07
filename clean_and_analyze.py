import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ALLOWED_CATEGORIES = {"Events", "Refreshments", "Supplies"}


def clean_expenses(df: pd.DataFrame, allowed_categories=ALLOWED_CATEGORIES):
    """
    Validate, deduplicate, coerce types, and impute missing values on a club expense DataFrame.
    Returns (cleaned_df, audit_summary_dict).
    """
    if df is None or df.empty:
        raise ValueError("Input expense table is empty. Cannot compute category totals.")

    required_cols = {"transaction_id", "category", "amount"}
    missing_cols = required_cols - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing required columns: {sorted(missing_cols)}")

    working = df.copy()
    original_rows = len(working)

    # Check unexpected categories before modification
    found_categories = set(working["category"].dropna().astype(str).str.strip().unique())
    unexpected = found_categories - set(allowed_categories)
    if unexpected:
        raise ValueError(
            f"Unexpected category values found: {sorted(unexpected)}. "
            f"Allowed categories: {sorted(allowed_categories)}"
        )

    # Standardize whitespace in string columns
    working["transaction_id"] = working["transaction_id"].astype(str).str.strip()
    working["category"] = working["category"].astype(str).str.strip()

    # Convert amount from text/mixed types to numeric
    working["amount"] = pd.to_numeric(
        working["amount"].astype(str).str.strip().replace({"": np.nan, "nan": np.nan, "None": np.nan}),
        errors="coerce",
    )

    if working["amount"].isna().all():
        raise ValueError("All values in 'amount' column are missing or non-numeric. Cannot impute or sum.")

    missing_before = int(working["amount"].isna().sum())

    # Identify and remove duplicate transaction_id rows (keep first occurrence)
    # Valid repeated amounts with distinct transaction_id values are preserved.
    duplicate_mask = working.duplicated(subset=["transaction_id"], keep="first")
    duplicate_ids = working.loc[duplicate_mask, "transaction_id"].tolist()
    working = working.loc[~duplicate_mask].copy()

    # Imputation policy: category-wise median for missing amounts (with global median fallback)
    # Flag imputed rows explicitly so they are never confused with verified accounting receipts.
    working["is_imputed"] = working["amount"].isna()
    category_medians = working.groupby("category")["amount"].transform("median")
    global_median = working["amount"].median()
    working["amount"] = working["amount"].fillna(category_medians).fillna(global_median)

    audit = {
        "original_rows": original_rows,
        "clean_rows": len(working),
        "duplicates_removed": len(duplicate_ids),
        "duplicate_ids": duplicate_ids,
        "missing_amounts_imputed": missing_before,
    }
    return working, audit


def summarize_by_category(clean_df: pd.DataFrame) -> pd.DataFrame:
    summary = (
        clean_df.groupby("category", as_index=False)
        .agg(
            transaction_count=("transaction_id", "count"),
            imputed_count=("is_imputed", "sum"),
            total_amount=("amount", "sum"),
        )
        .sort_values("total_amount", ascending=False)
        .reset_index(drop=True)
    )
    return summary


def plot_category_totals(summary_df: pd.DataFrame, output_path: str = "category_totals.png"):
    fig, ax = plt.subplots(figsize=(7.5, 4.5), dpi=150)
    colors = ["#2b5c8f", "#3b8ea5", "#6ba292"]
    bars = ax.bar(summary_df["category"], summary_df["total_amount"], color=colors[: len(summary_df)], width=0.52)

    ax.set_title("College Club Expenses by Category (Cleaned)", fontsize=12, fontweight="bold", pad=12)
    ax.set_xlabel("Expense Category", fontsize=10)
    ax.set_ylabel("Total Amount (INR)", fontsize=10)
    ax.set_ylim(0, summary_df["total_amount"].max() * 1.18)
    ax.grid(axis="y", linestyle="--", alpha=0.45)
    ax.set_axisbelow(True)

    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"INR {height:,.2f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close(fig)


def main():
    input_path = "expenses.csv"
    clean_path = "clean.csv"
    chart_path = "category_totals.png"

    raw_df = pd.read_csv(input_path, dtype={"amount": str})
    clean_df, audit = clean_expenses(raw_df)
    clean_df.to_csv(clean_path, index=False)

    summary_df = summarize_by_category(clean_df)
    plot_category_totals(summary_df, chart_path)

    print("=== Cleaning Audit Summary ===")
    for k, v in audit.items():
        print(f"{k}: {v}")

    print("\n=== Category Totals (INR) ===")
    print(summary_df.to_string(index=False))
    print(f"\nGrand Total (includes imputed estimate): INR {clean_df['amount'].sum():,.2f}")
    print(f"Saved cleaned dataset to '{clean_path}' and chart to '{chart_path}'.")


if __name__ == "__main__":
    main()
