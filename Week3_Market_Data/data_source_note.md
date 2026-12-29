# HarvestIQ -- Week 3: Market Data and Clean Tables

## 1. Source

-   **Dataset:** Variety-wise Daily Market Prices Data of Commodity
-   **Publisher:** Government of India -- data.gov.in
-   **Source URL:**
    https://www.data.gov.in/resource/variety-wise-daily-market-prices-data-commodity
-   **Original downloaded file:** `Data_gov.csv.csv`
-   **Working Excel file:** `Kolar_Chintamani_Tomato_Market_Prices.xlsx`
-   **Filtered records in working sheet:** 464

The downloaded public CSV was retained as the original source. Filtering
and date-availability analysis were performed in a separate Excel
working copy.

### Checksum (SHA-256)

-   **Initial checksum:**
    `77B8991B9E12B9BDC6E6F3CF277AA643A50EE5D226D57D0597CC0774397129BD`
-   **Final checksum:**
    `77B8991B9E12B9BDC6E6F3CF277AA643A50EE5D226D57D0597CC0774397129BD`
-   **Result:** MATCHED

The SHA-256 value calculated for the original downloaded CSV at the
initial check and the final check was identical. This supports that the
original source file remained unchanged during the work.

## 2. Download Date

-   **Download date:** 28 December 2026

## 3. Markets and Commodity

The following selection was applied to the public dataset:

-   **State:** Karnataka
-   **District:** Kolar
-   **Commodity:** Tomato
-   **Markets:** Kolar APMC and Chintamani APMC
-   **Date range checked:** 01 December 2025 to 30 November 2026 (365
    calendar dates)

## 4. Missing Days

Each calendar date in the date range was checked separately against the
records for each selected market. A date is classified as missing when
no matching record is present for that market in the downloaded dataset.

  Market              Available dates   Missing dates   Calendar dates checked
  ----------------- ----------------- --------------- ------------------------
  Chintamani APMC                 152             213                      365
  Kolar APMC                      311              54                      365

### 4.1 Chintamani APMC -- Missing Dates (213)

-   03-Dec-2025
-   06-Dec-2025
-   07-Dec-2025
-   13-Dec-2025
-   14-Dec-2025
-   18-Dec-2025
-   21-Dec-2025
-   25-Dec-2025
-   27-Dec-2025
-   28-Dec-2025
-   02-Jan-2026
-   03-Jan-2026
-   04-Jan-2026
-   06-Jan-2026
-   10-Jan-2026
-   11-Jan-2026
-   15-Jan-2026
-   18-Jan-2026
-   24-Jan-2026
-   25-Jan-2026
-   30-Jan-2026
-   14-Feb-2026
-   06-Apr-2026
-   24-Apr-2026
-   12-May-2026
-   22-May-2026
-   28-May-2026
-   29-May-2026
-   30-May-2026
-   31-May-2026
-   01-Jun-2026
-   02-Jun-2026
-   03-Jun-2026
-   04-Jun-2026
-   05-Jun-2026
-   06-Jun-2026
-   07-Jun-2026
-   08-Jun-2026
-   09-Jun-2026
-   10-Jun-2026
-   11-Jun-2026
-   12-Jun-2026
-   13-Jun-2026
-   14-Jun-2026
-   15-Jun-2026
-   16-Jun-2026
-   17-Jun-2026
-   18-Jun-2026
-   19-Jun-2026
-   20-Jun-2026
-   21-Jun-2026
-   22-Jun-2026
-   23-Jun-2026
-   24-Jun-2026
-   25-Jun-2026
-   26-Jun-2026
-   27-Jun-2026
-   28-Jun-2026
-   29-Jun-2026
-   30-Jun-2026
-   01-Jul-2026
-   02-Jul-2026
-   03-Jul-2026
-   04-Jul-2026
-   05-Jul-2026
-   06-Jul-2026
-   07-Jul-2026
-   08-Jul-2026
-   09-Jul-2026
-   10-Jul-2026
-   11-Jul-2026
-   12-Jul-2026
-   13-Jul-2026
-   14-Jul-2026
-   15-Jul-2026
-   16-Jul-2026
-   17-Jul-2026
-   18-Jul-2026
-   19-Jul-2026
-   20-Jul-2026
-   21-Jul-2026
-   22-Jul-2026
-   23-Jul-2026
-   24-Jul-2026
-   25-Jul-2026
-   26-Jul-2026
-   27-Jul-2026
-   28-Jul-2026
-   29-Jul-2026
-   30-Jul-2026
-   31-Jul-2026
-   01-Aug-2026
-   02-Aug-2026
-   03-Aug-2026
-   04-Aug-2026
-   05-Aug-2026
-   06-Aug-2026
-   07-Aug-2026
-   08-Aug-2026
-   09-Aug-2026
-   10-Aug-2026
-   11-Aug-2026
-   12-Aug-2026
-   13-Aug-2026
-   14-Aug-2026
-   15-Aug-2026
-   16-Aug-2026
-   17-Aug-2026
-   18-Aug-2026
-   19-Aug-2026
-   20-Aug-2026
-   21-Aug-2026
-   22-Aug-2026
-   23-Aug-2026
-   24-Aug-2026
-   25-Aug-2026
-   26-Aug-2026
-   27-Aug-2026
-   28-Aug-2026
-   29-Aug-2026
-   30-Aug-2026
-   31-Aug-2026
-   01-Sep-2026
-   02-Sep-2026
-   03-Sep-2026
-   04-Sep-2026
-   05-Sep-2026
-   06-Sep-2026
-   07-Sep-2026
-   08-Sep-2026
-   09-Sep-2026
-   10-Sep-2026
-   11-Sep-2026
-   12-Sep-2026
-   13-Sep-2026
-   14-Sep-2026
-   15-Sep-2026
-   16-Sep-2026
-   17-Sep-2026
-   18-Sep-2026
-   19-Sep-2026
-   20-Sep-2026
-   21-Sep-2026
-   22-Sep-2026
-   23-Sep-2026
-   24-Sep-2026
-   25-Sep-2026
-   26-Sep-2026
-   27-Sep-2026
-   28-Sep-2026
-   29-Sep-2026
-   30-Sep-2026
-   01-Oct-2026
-   02-Oct-2026
-   03-Oct-2026
-   04-Oct-2026
-   05-Oct-2026
-   06-Oct-2026
-   07-Oct-2026
-   08-Oct-2026
-   09-Oct-2026
-   10-Oct-2026
-   11-Oct-2026
-   12-Oct-2026
-   13-Oct-2026
-   14-Oct-2026
-   15-Oct-2026
-   16-Oct-2026
-   17-Oct-2026
-   18-Oct-2026
-   19-Oct-2026
-   20-Oct-2026
-   21-Oct-2026
-   22-Oct-2026
-   23-Oct-2026
-   24-Oct-2026
-   25-Oct-2026
-   26-Oct-2026
-   27-Oct-2026
-   28-Oct-2026
-   29-Oct-2026
-   30-Oct-2026
-   31-Oct-2026
-   01-Nov-2026
-   02-Nov-2026
-   03-Nov-2026
-   04-Nov-2026
-   05-Nov-2026
-   06-Nov-2026
-   07-Nov-2026
-   08-Nov-2026
-   09-Nov-2026
-   10-Nov-2026
-   11-Nov-2026
-   12-Nov-2026
-   13-Nov-2026
-   14-Nov-2026
-   15-Nov-2026
-   16-Nov-2026
-   17-Nov-2026
-   18-Nov-2026
-   19-Nov-2026
-   20-Nov-2026
-   21-Nov-2026
-   22-Nov-2026
-   23-Nov-2026
-   24-Nov-2026
-   25-Nov-2026
-   26-Nov-2026
-   27-Nov-2026
-   28-Nov-2026
-   29-Nov-2026
-   30-Nov-2026

### 4.2 Kolar APMC -- Missing Dates (54)

-   01-Dec-2025
-   02-Dec-2025
-   03-Dec-2025
-   04-Dec-2025
-   05-Dec-2025
-   07-Dec-2025
-   08-Dec-2025
-   09-Dec-2025
-   10-Dec-2025
-   11-Dec-2025
-   12-Dec-2025
-   13-Dec-2025
-   14-Dec-2025
-   15-Dec-2025
-   16-Dec-2025
-   19-Dec-2025
-   21-Dec-2025
-   23-Dec-2025
-   24-Dec-2025
-   25-Dec-2025
-   26-Dec-2025
-   27-Dec-2025
-   28-Dec-2025
-   29-Dec-2025
-   30-Dec-2025
-   31-Dec-2025
-   01-Jan-2026
-   04-Jan-2026
-   05-Jan-2026
-   06-Jan-2026
-   07-Jan-2026
-   08-Jan-2026
-   09-Jan-2026
-   11-Jan-2026
-   12-Jan-2026
-   15-Jan-2026
-   16-Jan-2026
-   17-Jan-2026
-   18-Jan-2026
-   19-Jan-2026
-   20-Jan-2026
-   22-Jan-2026
-   23-Jan-2026
-   24-Jan-2026
-   25-Jan-2026
-   26-Jan-2026
-   28-Jan-2026
-   02-Feb-2026
-   08-Feb-2026
-   10-Feb-2026
-   13-Feb-2026
-   14-Feb-2026
-   16-Feb-2026
-   13-Oct-2026

**Interpretation:** A missing date means that no matching market-price
record was found for that market and date in the downloaded dataset. It
does not, by itself, establish that the market was closed.
