
# December 2025 Load Validation Report

## 1. Source File

- **File:** `KFA_trades_2025_12.csv`
- **Month:** December 2025
- **Records Reviewed:** 402 rows
- **Working Copy:** Validation was performed on a separate working copy. The original source data was preserved.

## 2. Validation Work

The December 2025 data was checked for missing values, unit-rate combinations, and data quality issues.

- Total records checked: 402
- Blank values were counted in important columns.
- Rejection percentage validation was completed.
- No invalid rejection percentage values were found.
- No unsupported data corrections were made.
- Potential unit-rate mismatches were flagged for further business review.

### Unit-Rate Review Summary

| Unit | Potential Review Rows |
|---|---:|
| Kg | 61 |
| Crates | 86 |
| Qtl | 41 |
| **Total** | **188** |

These 188 records are potential mismatches based on the BRD rate rules. They are not confirmed errors and require business clarification.

## 3. Row Status Summary

| Status | Count |
|---|---:|
| loaded | 402 |
| loaded with stated correction | 0 |
| set aside | 0 |
| **Total** | **402** |

All 402 rows currently have the `loaded` status in the working copy.

The 188 potential unit-rate review records have been given written review reasons in the `Review_Reason` column. Their business review and final classification are still pending.

## 4. Data Quality Findings

| Column | Blank Count |
|---|---:|
| PARTY_CODE | 15 |
| MARKET | 86 |
| PAY_DATE | 31 |
| REMARKS | 159 |
| REJECT_PCT | 109 |
| TRUCK_NO | 373 |

Blank values have been counted and documented. No missing source values were filled without supporting information.

## 5. Current Validation Result

December 2025 validation checks have been performed on 402 records.

- 402 records have been labelled `loaded`.
- 188 potential unit-rate mismatches have been flagged.
- No unsupported corrections or exclusions have been applied.
- Business review of the flagged records is pending.
- Final row-wise classification and approval are pending.

**Current Status: Preliminary Validation Completed — Final Review Pending.**

## 6. Data Privacy

Personal information such as farmer names, mobile numbers, and other private details must not be shared in a public repository.

Only reports and files approved for public sharing should be uploaded to GitHub.

## 7. Next Steps

1. Obtain business clarification for the 188 flagged unit-rate records.
2. Complete row-wise status verification.
3. Record any approved corrections with written reasons.
4. Record any set-aside rows with written reasons.
5. Confirm final status counts.
6. Complete validation for the remaining monthly files.

---

**Project:** HarvestIQ – Phase 1 Data Foundation and Market Analytics  
**Client:** Kolar Fresh Agro Aggregators Pvt. Ltd.  
**Reporting Month:** December 2025  
**Report Status:** Preliminary
