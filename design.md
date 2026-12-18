# HarvestIQ – Design Document

## 1. Data Flow

### Input Files
- 12 monthly client transaction CSV files (December 2025 to November 2026).
- Daily tomato price and arrivals data from Kolar and Chintamani APMCs.

### Cleaning Steps
- Validate transaction dates, types, quantities and rates.
- Standardize transaction types and quantity units.
- Convert crate quantities using 15 kg per crate and quintal quantities using 100 kg per quintal.
- Identify duplicate records, missing values and invalid records.
- Record all corrections and excluded records with reasons.
- Validate market prices and report missing market dates.

### Output Tables
- Clean Transactions Table.
- Farmers Table using farmer codes only.
- Buyers Table.
- Collection Points Table.
- Markets Table.
- Calendar Table.
- Daily Market Prices Table.
- ## 2. Data Tables

### Transactions Table
- Store cleaned purchase and sales transaction records.
- Include transaction date, type, party code, variety, grade, quantity, unit, rate, amount and rejection details.

### Farmers Table
- Store farmer codes only.
- Do not expose farmer names or mobile numbers outside raw files.

### Buyers Table
- Store buyer codes and buyer details.

### Collection Points Table
- Store collection point information.

### Markets Table
- Store Kolar and Chintamani APMC market information.

### Calendar Table
- Store calendar dates for daily and monthly analysis.

### Daily Market Prices Table
- Store daily minimum, maximum and modal prices and arrivals by market and variety.

## 3. Measures

- Average Purchase Price per kg by day and grade.
- Average Sale Price per kg by buyer and grade.
- Rejection Percentage by collection point, month and grade.
- Margin per kg sold after accounting for rejection and freight.
- Payment Delay Days for farmers and buyers.
- Purchase Volume by collection point and month.
- Comparison of company purchase prices with Kolar APMC modal prices.

## 4. Data Quality Checks

- Check that all 12 monthly files are loaded and row counts are reconciled.
- Validate transaction dates, types, quantities and rates.
- Identify exact duplicate records and test rows.
- Check that quantities are standardized to kilograms.
- Verify price conversions from crates, kilograms and quintals.
- Record missing and invalid values with reasons.
- Check that minimum market price is not greater than modal price and modal price is not greater than maximum price.
- List missing market data days for each market.
- Ensure farmer names and mobile numbers are not exposed in reports or dashboards.
- Stop the pipeline when required validation checks fail.
