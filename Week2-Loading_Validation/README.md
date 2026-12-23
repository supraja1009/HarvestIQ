# HarvestIQ – Week 2: Load and Validate Files

## 1. Project Objective

Standardise quantity measurements across 12 monthly tomato transaction files and protect farmer identities by replacing original identifiers with anonymous codes.

## 2. Quantity Standardisation

**Client's standard unit: Kilogram (Kg)**

The monthly transaction files contained three quantity units:

| Original Unit | Conversion Rule | Standard Unit |
|---|---|---|
| Kg | 1 Kg = 1 Kg | Kg |
| Crates | 1 Crate = 15 Kg | Kg |

| Qtl (Quintal) | 1 Qtl = 100 Kg | Kg |

All quantities were converted into kilograms using Python and Pandas.

The converted quantity was stored in the original `QTY` column, and the `UNIT` column was standardised to `Kg`.

Original input files were preserved without modification.

## 3. Farmer Identifier Anonymisation

Original farmer identifiers were replaced with anonymous codes such as F001, F002 and F003.

A consistent mapping was generated across all 12 monthly files to ensure that the same farmer retained the same anonymous code.

The mapping was maintained in memory and was not exported as a separate file.

## 4. Personal Information Protection

The following columns were removed from the processed output files:

- PARTY_NAME
- MOBILE
- VILLAGE

## 5. Processing Summary

| Description | Result |
|---|---:|
| Monthly files processed | 12 |
| Total transaction records | 6,173 |
| Distinct farmer identifiers anonymised | 420 |
| Standard quantity unit | Kg |
| Output files generated | 12 |

## 6. Validation Results

Automated Python validation was performed to check:

- Quantity conversion accuracy.
- Standardisation of all quantity units to Kg.
- Consistency of farmer anonymous codes.
- Removal of specified personal information columns.
- Record-count consistency between input and output files.

**Result: All implemented validation checks passed with zero reported errors.**

## 7. Technology Used

- Python
- Pandas
- Visual Studio Code
- CSV files
