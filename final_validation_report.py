import pandas as pd
from pathlib import Path

# =====================================
# 1. PROJECT FOLDER
# =====================================

SCRIPT_FOLDER = Path(__file__).resolve().parent

# Automatically locate project root
PROJECT_FOLDER = None

for folder in [SCRIPT_FOLDER, *SCRIPT_FOLDER.parents]:
    if (folder / "data").is_dir():
        PROJECT_FOLDER = folder
        break

if PROJECT_FOLDER is None:
    raise FileNotFoundError(
        "Project data folder could not be located."
    )

DATA_FOLDER = PROJECT_FOLDER / "data"

# Use raw folder if available, otherwise data folder
RAW_FOLDER = (
    DATA_FOLDER / "raw"
    if (DATA_FOLDER / "raw").is_dir()
    else DATA_FOLDER
)

REPORT_FOLDER = DATA_FOLDER / "reports"
REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

print("Project folder:", PROJECT_FOLDER)
print("Input folder:", RAW_FOLDER)
print("Report folder:", REPORT_FOLDER)


# =====================================
# 2. FIND INPUT FILES
# =====================================

SUPPORTED_FILES = [".csv", ".xlsx", ".xls", ".xlsm"]

input_files = [
    file for file in RAW_FOLDER.iterdir()
    if file.is_file()
    and file.suffix.lower() in SUPPORTED_FILES
]

print("\nTotal input files found:", len(input_files))


# =====================================
# 3. INITIALIZE REPORTS
# =====================================

summary = []
all_issues = []
file_errors = []


# =====================================
# 4. HELPER FUNCTIONS
# =====================================

def read_data_file(file_path):

    if file_path.suffix.lower() == ".csv":
        return pd.read_csv(file_path)

    return pd.read_excel(file_path)


def read_report(filename):

    path = REPORT_FOLDER / filename

    if not path.exists():
        print("Report not found:", filename)
        return pd.DataFrame()

    try:
        return pd.read_csv(path)

    except Exception as error:
        print("Error reading report:", filename, error)
        return pd.DataFrame()


def add_issues(df, issue_type):

    if df.empty:
        return

    for _, row in df.iterrows():

        source_file = row.get(
            "SOURCE_FILE",
            row.get("FILE_NAME", "UNKNOWN")
        )

        details = row.to_dict()

        all_issues.append({
            "SOURCE_FILE": source_file,
            "ISSUE_TYPE": issue_type,
            "DETAILS": str(details)
        })


# =====================================
# 5. READ VALIDATION REPORTS
# =====================================

missing_df = read_report(
    "missing_values_report.csv"
)

date_df = read_report(
    "invalid_dates_report.csv"
)

numeric_df = read_report(
    "numeric_validation_report.csv"
)

test_df = read_report(
    "test_rows.csv"
)

other_df = read_report(
    "rejection_mobile_truck_report.csv"
)

column_df = read_report(
    "column_validation_report.csv"
)

category_df = read_report(
    "category_validation_report.csv"
)


# =====================================
# 6. COLLECT VALIDATION ISSUES
# =====================================

add_issues(missing_df, "MISSING_VALUES")

add_issues(date_df, "INVALID_DATES")

add_issues(numeric_df, "INVALID_NUMBERS")

add_issues(test_df, "POSSIBLE_TEST_ROWS")

add_issues(other_df, "REJECTION_MOBILE_TRUCK_REVIEW")


# Category review records
if not category_df.empty:

    if "STATUS" in category_df.columns:

        review_df = category_df[
            category_df["STATUS"] == "REVIEW"
        ]

        add_issues(review_df, "CATEGORY_REVIEW")


# Missing column issues
if not column_df.empty:

    if "STATUS" in column_df.columns:

        failed_columns = column_df[
            column_df["STATUS"] == "FAIL"
        ]

        for _, row in failed_columns.iterrows():

            all_issues.append({
                "SOURCE_FILE": row.get("FILE_NAME", ""),
                "ISSUE_TYPE": "MISSING_COLUMNS",
                "DETAILS": str(
                    row.get("MISSING_COLUMNS", "")
                )
            })


# =====================================
# 7. CHECK DUPLICATE REPORTS
# =====================================

duplicate_counts = {}

duplicate_files = list(
    REPORT_FOLDER.glob("*_duplicates.*")
)

for duplicate_file in duplicate_files:

    try:

        duplicate_df = read_data_file(duplicate_file)

        source_name = duplicate_file.stem.replace(
            "_duplicates", ""
        )

        duplicate_counts[source_name] = len(
            duplicate_df
        )

        for _, row in duplicate_df.iterrows():

            all_issues.append({
                "SOURCE_FILE": source_name,
                "ISSUE_TYPE": "EXACT_DUPLICATE",
                "DETAILS": str(row.to_dict())
            })

    except Exception as error:

        print("Duplicate report error:", error)


# =====================================
# 8. CREATE FILE-WISE SUMMARY
# =====================================

def count_records(df, filename):

    if df.empty or "SOURCE_FILE" not in df.columns:
        return 0

    return len(
        df[
            df["SOURCE_FILE"].astype(str)
            == filename
        ]
    )


def count_category(df, filename):

    if df.empty or "SOURCE_FILE" not in df.columns:
        return 0

    return count_records(df, filename)


for file_path in input_files:

    filename = file_path.name

    try:

        df = read_data_file(file_path)

        summary.append({

            "FILE_NAME": filename,

            "TOTAL_ROWS": len(df),

            "TOTAL_COLUMNS": len(df.columns),

            "DUPLICATES": (
                duplicate_counts.get(filename, 0)
            ),

            "TEST_ROWS": count_records(
                test_df, filename
            ),

            "MISSING_VALUE_RECORDS": count_records(
                missing_df, filename
            ),

            "INVALID_DATES": count_records(
                date_df, filename
            ),

            "INVALID_NUMBERS": count_records(
                numeric_df, filename
            ),

            "CATEGORY_REVIEWS": count_category(
                category_df, filename
            ),

            "REVIEW_RECORDS": count_records(
                other_df, filename
            )

        })

    except Exception as error:

        print("File processing error:", filename, error)

        file_errors.append({
            "FILE_NAME": filename,
            "ERROR": str(error)
        })


# =====================================
# 9. CREATE FINAL DATAFRAMES
# =====================================

summary_df = pd.DataFrame(summary)

issues_df = pd.DataFrame(
    all_issues,
    columns=[
        "SOURCE_FILE",
        "ISSUE_TYPE",
        "DETAILS"
    ]
)

errors_df = pd.DataFrame(
    file_errors,
    columns=[
        "FILE_NAME",
        "ERROR"
    ]
)


# =====================================
# 10. SAVE FINAL REPORTS
# =====================================

summary_file = (
    REPORT_FOLDER / "validation_summary.csv"
)

issues_file = (
    REPORT_FOLDER / "final_validation_issues.csv"
)

errors_file = (
    REPORT_FOLDER / "final_validation_errors.csv"
)

summary_df.to_csv(summary_file, index=False)

issues_df.to_csv(issues_file, index=False)

errors_df.to_csv(errors_file, index=False)


# =====================================
# 11. FINAL VALIDATION SUMMARY
# =====================================

print("\n======================================")
print("       FINAL VALIDATION SUMMARY")
print("======================================")

print("\nTotal input files:", len(input_files))

print("Files processed:", len(summary_df))

print("Files with reading errors:", len(errors_df))

print("Total issue records:", len(issues_df))

if not summary_df.empty:

    print("\nFILE-WISE VALIDATION SUMMARY")

    print(summary_df.to_string(index=False))


print("\n======================================")
print("          REPORTS GENERATED")
print("======================================")

print("\nSummary report:")
print(summary_file)

print("\nDetailed issues report:")
print(issues_file)

print("\nError report:")
print(errors_file)

print("\nFinal validation completed successfully!")