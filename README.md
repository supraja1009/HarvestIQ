# Kolar APMC Tomato — Data Verification Reports

This folder contains GitHub-ready documentation generated from the supplied market-price CSV and KFA transaction ZIP.

## Files

- `data_quality_report.md` — detailed findings, limitations, and integrity notes.
- `monthly_coverage_summary.csv` — monthly row counts and calendar-date gaps.
- `kolar_apmc_dates_without_records.csv` — all calendar dates without a Kolar APMC row.
- `zip_file_inventory.csv` — monthly CSV inventory and row counts from the KFA ZIP.

## Important findings

- The market CSV contains 1,659 Tomato rows across 10 Kolar-district markets.
- Kolar APMC has 312 rows over 311 distinct dates.
- All twelve months from December 2025 through November 2026 are represented.
- Price columns (`Min_Price`, `Max_Price`, `Modal_Price`) are present.
- An arrival quantity column is not present.
- There are 54 calendar dates without a Kolar APMC row. These are not confirmed market trading-day omissions.
- The original source files were not modified.

See `data_quality_report.md` for complete details.
