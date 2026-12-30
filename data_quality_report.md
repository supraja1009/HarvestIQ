# Data Quality Report — Kolar APMC Tomato Market Data

## Scope

This report documents checks on the supplied market-price CSV and the supplied KFA transaction ZIP archive. The original source files were not modified. This report package contains documentation and derived audit summaries only; it does not contain edited source data.

## Source files

| Source | Observed contents |
|---|---|
| `35985678-0d79-46b4-9ed6-6f13308a1d24_44464bd0d76ccfabeba21b1fa33ef544(1).csv` | 1,659 rows, 11 columns |
| `KFA_Transactions_Dec2025_Oct2026.zip` | 12 monthly CSV files, December 2025–November 2026 |

SHA-256 checksums of the supplied files:

- Market CSV: `a80394fa26d48de1910f5962a45277df484891e5d450fedf2091e31bfe61378c`
- KFA ZIP: `0fb45683934a296b90fdd257ad0861d5af8438eb96a4d52142a0799f3d376238`

## Market CSV checks

- Parsed date range: **2025-12-01 to 2026-11-30**.
- Invalid or unparseable `Arrival_Date` values: **0**.
- Commodity values: **Tomato only**.
- Distinct market names: **10**.
- Total records: **1,659**.
- All 12 months in the requested period have at least one row.
- Price columns present: `Min_Price`, `Max_Price`, `Modal_Price`.
- Date column present: `Arrival_Date`.
- Arrival quantity column: **not present**.
- Missing values in the 11 source columns: **0**.
- Exact duplicate full rows: **0**.

## Kolar APMC-only check

The CSV is **not** restricted to Kolar APMC. It contains 10 markets.

- Kolar APMC rows: **312**.
- Kolar APMC distinct arrival dates: **311**.
- Variety values within Kolar APMC: `Tomato` (310 rows), `Hybrid` (2 rows).
- One arrival date has two Kolar APMC rows: **2026-08-01**. The rows have different price values, so they are not exact duplicate records.

Therefore, the source does not meet a strict “Tomato variety + Kolar APMC only” requirement without a separate filtering step. No filtering was applied to the original file.

## Calendar dates without a Kolar APMC row

There are **54 calendar dates** in the 12-month period for which the supplied CSV has no Kolar APMC row. The full list is in `kolar_apmc_dates_without_records.csv`.

These are calendar-date gaps only. They are **not confirmed missing trading sessions**: market holidays, weekly closures, and non-reporting days have not been independently verified.

## Monthly coverage

See `monthly_coverage_summary.csv` for monthly counts across all markets and Kolar APMC, plus calendar-date gaps.

## KFA ZIP archive inventory

The ZIP contains 12 monthly CSV files, each with 18 columns. The archive inventory and row counts are in `zip_file_inventory.csv`.

The KFA transaction archive and the market-price CSV are different datasets with different schemas and purposes. Their row counts should not be compared as if they were matching transaction records.

## Download date

The original download date is **not established** by the supplied CSV contents. No download timestamp has been independently verified. Record the actual download date from the source portal or download log when available; do not substitute the upload date.

## Conclusion

The market CSV confirms Tomato commodity rows and all twelve calendar months, and it contains price fields. However, it is not Kolar APMC-only, includes two `Hybrid` variety rows at Kolar APMC, and does not contain an arrival quantity field. The 54 calendar dates without Kolar APMC records require market-calendar/source confirmation before being described as missing trading days.

**Integrity note:** The source CSV and ZIP were read for inspection only. They were not edited, overwritten, or filled.
