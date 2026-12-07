# Test Report — Club Expense Cleaning & Analysis

All test cases below were executed against `clean_and_analyze.py` using `test_expenses.py` on the local dataset (`expenses.csv`).

## 1. Execution Summary Table

| Case ID | Input / Scenario | Expected Behavior | Actual Behavior | Result |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Normal input (`expenses.csv`, 14 raw rows across 3 categories) + manual verification of `Supplies` total | Remove 1 duplicate (`TXN-1004`), keep 13 rows, parse `" 450.00 "` to `450.0`, impute `TXN-1007` with category median (`258.00`), yielding `Supplies` total = `1619.00 INR` (tolerance `1e-9`) | 13 clean rows produced; `Supplies` total = `1619.00 INR` (`240.50 + 650.00 + 258.00 + 195.00 + 275.50`) | **PASS** |
| **TC-02** | Boundary: Empty DataFrame with valid column headers | Reject empty input with a descriptive `ValueError` rather than returning an empty summary | Raised `ValueError: Input expense table is empty. Cannot compute category totals.` | **PASS** |
| **TC-03** | Boundary: All-missing `amount` column (`""` and `NaN`) | Reject input with a `ValueError` instead of silently imputing `NaN` or reporting `0.00` | Raised `ValueError: All values in 'amount' column are missing or non-numeric. Cannot impute or sum.` | **PASS** |
| **TC-04** | Boundary: Unexpected category (`"Travel"`) outside allowed club categories | Halt execution with a `ValueError` listing the unrecognized category | Raised `ValueError: Unexpected category values found: ['Travel']. Allowed categories: ['Events', 'Refreshments', 'Supplies']` | **PASS** |
| **TC-05** | Controlled variation: Switching imputation policy from category median to category mean | Mean imputation on `Supplies` (`(240.50 + 650.00 + 195.00 + 275.50) / 4 = 340.25`) increases `Supplies` total from `1619.00` to `1701.25 INR` (`+82.25 INR`) | Mean imputation produced `1701.25 INR` (`+82.25 INR` higher than median imputation) | **PASS** |

---

## 2. Raw Console Output from `clean_and_analyze.py`

```text
=== Cleaning Audit Summary ===
original_rows: 14
clean_rows: 13
duplicates_removed: 1
duplicate_ids: ['TXN-1004']
missing_amounts_imputed: 1

=== Category Totals (INR) ===
    category  transaction_count  imputed_count  total_amount
      Events                  4              0        2180.0
    Supplies                  5              1        1619.0
Refreshments                  4              0        1530.0

Grand Total (includes imputed estimate): INR 5,329.00
Saved cleaned dataset to 'clean.csv' and chart to 'category_totals.png'.
```

## 3. Raw Console Output from `test_expenses.py`

```text
case_id                                                               scenario                                                                     expected                                                                                                               actual status
  TC-01              Normal dataset (14 raw -> 13 clean) & manual Supplies sum                       13 clean rows; Supplies total = 1619.00 INR (tol 1e-9)                                                                          13 clean rows; Supplies total = 1619.00 INR   PASS
  TC-02                                            Boundary: Empty input table                                          Raise ValueError with clear message                                            ValueError: Input expense table is empty. Cannot compute category totals.   PASS
  TC-03                                    Boundary: All-missing amount column                            Raise ValueError rather than returning 0.00 total                          ValueError: All values in 'amount' column are missing or non-numeric. Cannot impute or sum.   PASS
  TC-04                               Boundary: Unexpected category ('Travel')                                 Raise ValueError listing unexpected category ValueError: Unexpected category values found: ['Travel']. Allowed categories: ['Events', 'Refreshments', 'Supplies']   PASS
  TC-05 Controlled variation: Mean imputation vs Median imputation on Supplies Mean imputation yields 1701.25 INR (+82.25 INR higher due to 650.00 outlier)                                                               Mean imputation yields 1701.25 INR (diff = +82.25 INR)   PASS
```
