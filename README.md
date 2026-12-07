# Expense-Data-Cleaning
Week 01: Python for AI, NumPy &amp; Pandas mini lab

# Club Expense Cleaning & Category Summary

## Purpose and Limitations

This mini-lab cleans a small college club expense ledger (`expenses.csv`), handles duplicate entries and text-formatted numbers, fills in missing amounts with a clear rule, calculates category totals, and saves a cleaned CSV (`clean.csv`) along with a labeled bar chart (`category_totals.png`) across `Events`, `Refreshments`, and `Supplies`.

**Limitations:**

* **Imputed values are estimates, not verified receipts:** Missing amounts (such as `TXN-1007`) are filled using the category median (`258.00 INR` for `Supplies`) and flagged with `is_imputed = True` in `clean.csv`. Treat imputed entries as rough estimates rather than confirmed accounting records until actual receipts are checked.
* **Deduplication relies on `transaction_id`:** Double-imported rows sharing the same `transaction_id` are removed (`keep="first"`). If the same expense was entered twice under two different IDs, the script will not detect it automatically.
* **Fixed category list:** Only `Events`, `Refreshments`, and `Supplies` are accepted by default; any other category raises an error instead of silently plotting an unverified group.

---

## Project Files and Where Outputs Go

All files live in the project folder (`week1_expense_analytics/`). After running the scripts, generated outputs appear in that same folder:

* `generate_raw_data.py` — creates the synthetic 14-row `expenses.csv` input file.
* `expenses.csv` — original raw input dataset (fictional college club expenses created for this lab).
* `clean_and_analyze.py` — validates columns and categories, removes duplicate `transaction_id` rows, converts amounts to numeric, imputes missing amounts, computes category totals, and writes `clean.csv` and `category_totals.png`.
* `test_expenses.py` — runs normal, manual-sum, boundary/error, and imputation-comparison checks.
* `clean.csv` — **generated output** containing the 13 cleaned rows, numeric `amount` values, and an `is_imputed` flag.
* `category_totals.png` — **generated output** bar chart showing total spend in INR per category.
* `TEST_REPORT.md` — recorded test cases, expected vs. actual behavior, and terminal output logs.
* `requirements.txt` — Python dependencies (`numpy`, `pandas`, `matplotlib`).

---

## Environment Setup

Requires Python 3.9 or newer. Open a terminal or PowerShell inside the project folder and install the dependencies:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt

```

---

## Execution Order and Expected Behavior

Run the commands in order from inside the project folder (`week1_expense_analytics/`):

1. **(Optional) Generate or restore `expenses.csv`:**
```bash
python generate_raw_data.py

```


*Expected behavior:* Writes 14 fictional expense rows to `expenses.csv` and prints `Saved 14 raw records to expenses.csv`. (Skip this step if you want to keep the existing `expenses.csv` as-is.)
2. **Clean the data, calculate totals, and build the chart:**
```bash
python clean_and_analyze.py

```


*Expected behavior:* Prints the cleaning audit summary (`14` raw rows -> `13` clean rows, `1` duplicate removed for `TXN-1004`, `1` missing amount imputed for `TXN-1007`), prints category totals (`Events`: `2180.0`, `Supplies`: `1619.0`, `Refreshments`: `1530.0` in INR) and grand total (`INR 5,329.00`), and creates `clean.csv` and `category_totals.png` in the project directory.
3. **Run the verification tests:**
```bash
python test_expenses.py

```


*Expected behavior:* Runs test cases `TC-01` through `TC-05` (normal run + manual `Supplies` total check, empty table, all-missing `amount` column, unexpected category, and median vs. mean imputation comparison) and prints `PASS` for each row.

---

## Observations and Cleaning Notes

* **Duplicate IDs vs. valid repeated amounts:** `TXN-1004` (`Printer ink cartridge`, `650.00 INR`) appears twice with the same `transaction_id` and is deduplicated to one row. Meanwhile, `TXN-1002` (committee tea/biscuits) and `TXN-1009` (coding sprint water bottles) both have `300.00 INR`, but have separate transaction IDs, dates, and descriptions, so both remain in `clean.csv`.
* **Whitespace in text amounts:** `TXN-1005` had leading and trailing spaces (`" 450.00 "`). Stripping whitespace before `pd.to_numeric(..., errors="coerce")` parsed it cleanly as `450.0`.
* **Category median vs. category mean:** For `TXN-1007` under `Supplies`, the category median (`258.00 INR`) was used rather than the mean (`340.25 INR`) because a single `650.00 INR` printer ink entry pulls the mean up by `+82.25 INR` (`TC-05`).
* **Boundary behavior:** Empty tables, all-missing `amount` columns, and unexpected categories raise `ValueError` with a descriptive message rather than returning a `0.00` total or an unverified bar.
