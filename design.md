HarvestIQ – Design Document

1. Data Flow

Input Files

- 12 monthly client transaction CSV files (December 2025 to November 2026).
- Daily tomato price and arrivals data from Kolar and Chintamani APMCs.
- Public market data source: Agmarknet / data.gov.in, subject to source availability and verification.

Cleaning and Transformation Steps

1. Validate transaction dates, transaction types, quantities, units and rates.
2. Standardize all rates to ₹ per kg.
3. Convert quantities using:
   - 1 crate = 15 kg
   - 1 quintal = 100 kg
4. Convert rates to ₹/kg:
   - Rate per crate ÷ 15
   - Rate per quintal ÷ 100
   - Rate already per kg remains unchanged.
5. Apply the client rejection recording rule:
   - Rejection value ≤ 15: interpret and record as a percentage.
   - Rejection value > 15: interpret and record as number of crates.
   - Rejected quantity = rejection crates × 15 kg, where rejection is recorded in crates.
6. Calculate saleable quantity after rejection:
   - Saleable quantity = Purchased quantity − Rejected quantity.
   - For percentage rejection, rejected quantity = Purchased quantity × Rejection percentage ÷ 100.
7. Treat all brand names as Hybrid for analysis.
8. For mixed-grade trucks, split quantities using the grade shares of purchases on the same day at the same collection point.
9. Identify duplicate records, missing values and invalid records. Do not silently delete or change records.
10. Record every correction and every excluded record with its reason.
11. Validate market prices and report missing market dates without silently filling gaps.

Output Tables

- Clean Transactions Table
- Farmers Table (farmer codes only)
- Buyers Table
- Collection Points Table
- Markets Table
- Calendar Table
- Daily Market Prices Table
- Row Status and Correction Log

2. Data Tables

Transactions Table

Store cleaned purchase and sales transaction records.

Include:

- Transaction date and type
- Party code
- Variety and grade
- Collection point
- Quantity and original unit
- Standardized quantity in kg
- Original rate and unit
- Standardized rate in ₹/kg
- Amount
- Rejection value and rejection type
- Rejected quantity in kg
- Saleable quantity in kg
- Brand classification

Farmers Table

- Store farmer codes only.
- Do not expose farmer names or mobile numbers in reports, dashboards, logs or public repository files.

Buyers Table

Store buyer codes and relevant buyer details.

Collection Points Table

Store collection point information.

Markets Table

Store Kolar and Chintamani APMC market information.

Calendar Table

Store calendar dates for daily and monthly analysis.

Daily Market Prices Table

Store daily minimum, maximum and modal prices and arrivals by market and variety.

Row Status and Correction Log

Every source transaction row must receive one of these statuses:

- "loaded": Row loaded without correction.
- "loaded with correction": Row loaded after a documented correction.
- "set aside": Row excluded from the clean dataset with a written reason.

For each row, retain a traceable reference to its source file and source row number. Record the correction or exclusion reason wherever applicable.

3. Measures and Business Rules

Purchase and Sale Prices

- Average Purchase Price per kg by day and grade.
- Average Sale Price per kg by buyer and grade.
- All reported rates must be in ₹/kg.

Rejection and Saleable Quantity

- Rejection percentage by collection point, month and grade.
- Calculate saleable quantity after deducting rejected quantity.
- Rejection must reduce saleable quantity and must be considered in margin calculations.

Margin

Calculate margin using saleable quantity, not the original purchased quantity.

Margin per saleable kg:

(Net Sales Revenue + Sauce Factory Recovery Value − Purchase Cost − Freight Cost) ÷ Saleable Quantity

Use actual available transaction values and document any missing components. Do not treat missing values as zero without an approved rule.

Freight

Apply the client-provided freight rates:

- Delhi: ₹1.20/kg
- Hyderabad and Chennai: ₹0.70/kg
- Local: ₹0.15/kg

Crate Deposit

- Crate deposit is ₹100 per crate.
- The deposit is held until the crate is returned.
- It must be recorded separately.
- It is not part of tomato purchase price or tomato margin.

Market Comparison

- Compare company purchase prices with Kolar APMC market prices.
- Compare modern trade prices against the Kolar maximum price.
- Show comparisons by date, variety and grade wherever the data supports them.

Brand Classification

Treat all brand names as Hybrid for analysis.

Mixed-Grade Truck Allocation

For a truck containing mixed grades, allocate its quantity using the grade shares of purchases made on the same day at the same collection point. Document cases where the required purchase-share information is unavailable.

Other Measures

- Payment Delay Days for farmers and buyers.
- Purchase Volume by collection point and month.

4. Data Quality Checks

1. Check that all 12 monthly files are accounted for.
2. Reconcile source row counts with the total of all row statuses.
3. Ensure every row has exactly one valid status.
4. Ensure every "loaded with correction" row has a correction reason.
5. Ensure every "set aside" row has a written exclusion reason.
6. Validate transaction dates, types, quantities and rates.
7. Identify exact duplicate records and test rows.
8. Check that quantities are standardized to kilograms.
9. Verify crate and quintal conversions.
10. Verify all standardized rates are in ₹/kg.
11. Validate rejection calculations and saleable quantities.
12. Check that saleable quantity is not negative.
13. Check that crate deposits are separate from purchase price and margin.
14. Check that minimum market price ≤ modal price ≤ maximum market price.
15. List missing market data days for each market.
16. Verify modern trade comparisons use Kolar maximum prices.
17. Verify brand classification is Hybrid.
18. Verify mixed-grade truck splits use same-day, same-collection-point purchase grade shares.
19. Ensure farmer names and mobile numbers are not exposed in reports or dashboards.
20. Stop the pipeline when required validation checks fail.

5. Risks and Mitigation

Risk| Mitigation
Missing or incomplete transaction values| Record missing values and report their impact.
Incorrect quantity or rate units| Apply documented crate, kg and quintal conversions.
Incorrect rejection interpretation| Apply the client's ≤15 percentage and >15 crates rule.
Missing market data dates| Report gaps without silently filling them.
Duplicate or test records| Identify and document them before exclusion.
Mixed-grade truck allocation errors| Use same-day purchase grade shares at the same collection point.
Exposure of farmer personal information| Use farmer codes in analysis and reports.
Incorrect margin calculation| Use saleable kg and account for purchase cost, freight and sauce recovery value.

6. Decision Log and Client Rules

The following client-provided rules must be recorded in the project decision log:

- 1 crate = 15 kg.
- Crate deposit = ₹100 per crate, held until returned.
- Crate deposit is excluded from tomato purchase price and margin.
- All rates are standardized to ₹/kg.
- Rejection value ≤15 is recorded as a percentage.
- Rejection value >15 is recorded as crates.
- Modern trade prices are compared against Kolar maximum prices.
- All brand names are treated as Hybrid.
- Mixed-grade truck quantities are split using same-day purchase grade shares at the same collection point.
- Rejection reduces saleable quantity and must affect margin calculations.

7. Approval and Build Control

This document describes the proposed data flow, tables, measures, validation checks and client business rules.

Changes to client rules and assumptions must be recorded in the decision log.

The team will follow the client's approval process before proceeding beyond the approved first data slice. Any unresolved rule or missing information will be documented and raised for clarification rather than silently assumed. 
