
# Data Engineering Intern – Hiring Assignment

## 📌 Problem Overview

Financial datasets are usually ingested at a high frequency (daily), but analysts and traders often need a **macro / long-term view** of the data.  
This assignment focuses on building a **data engineering pipeline** that transforms **daily stock price data into monthly summaries**, along with commonly used **technical indicators**.

The goal is to demonstrate:
- Correct time-series aggregation logic
- Accurate implementation of financial indicators
- Clean, modular, production-style Python code using Pandas

---

## 📂 Input Dataset

- **Format:** Single CSV file  
- **Time period:** 2 years of daily data  
- **Stocks (tickers):**  
```

AAPL, AMD, AMZN, AVGO, CSCO,
MSFT, NFLX, PEP, TMUS, TSLA

```

### Input Columns
```

date, volume, open, high, low, close, adjclose, ticker

```

Each row represents **one trading day for one stock**.

---

## 📤 Output Requirements

- **10 separate CSV files** (one per stock)
- **Exactly 24 rows per file** (2 years × 12 months)
- **File naming convention:**
```

result_<TICKER>.csv

```

### Output Columns
```

Date
Open
High
Low
Close
SMA_10
SMA_20
EMA_10
EMA_20

```

---

## 📊 Monthly Aggregation Logic (OHLC)

Daily prices are aggregated into monthly prices using **standard financial OHLC rules**:

| Field | Logic |
|------|------|
| Open | Price on the **first trading day** of the month |
| Close | Price on the **last trading day** of the month |
| High | **Maximum** price during the month |
| Low | **Minimum** price during the month |

⚠️ Open and Close are **not averages** — they are specific points in time.

---

## 📈 Technical Indicators

All technical indicators are calculated using **monthly closing prices**.

### Simple Moving Average (SMA)
- Rolling mean of closing prices
- Calculated per stock independently
- Indicators implemented:
  - **SMA 10**
  - **SMA 20**

### Exponential Moving Average (EMA)
- Gives higher weight to recent prices
- Implemented **manually** using the standard EMA formula:
  
```

Multiplier = 2 / (N + 1)
EMA = (Current Close − Previous EMA) × Multiplier + Previous EMA

```

- First EMA value is seeded using the corresponding SMA, as specified in the assignment
- Indicators implemented:
- **EMA 10**
- **EMA 20**

---

## 🧱 Project Structure

```

tt-intern-assignment/
│
├── data/
│   └── input.csv
│
├── output/
│   └── result_<TICKER>.csv
│
├── src/
│   └── main.py
│
├── README.md
└── requirements.txt

````

---

## ▶️ How to Run the Project

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
````

### 2️⃣ Run the pipeline

From the project root directory:

```bash
python src/main.py
```

### 3️⃣ Output

Processed monthly CSV files will be generated inside the `output/` directory.

---

## ✅ Validations & Checks

* Data is sorted by `ticker` and `date` before aggregation
* Monthly aggregation produces exactly **24 rows per stock**
* SMA and EMA are computed **independently per ticker**
* Output files are validated before writing

---

## 🔍 Assumptions

* Input data is already cleaned and contains valid trading days
* Market holidays and non-trading days are implicitly handled by aggregation
* Each ticker has complete 2-year data (24 months)
* EMA initialization follows SMA-seeded logic as per assignment reference
* Only **Python and Pandas** are used (no third-party TA libraries)

---

## 🛠️ Technologies Used

* **Python 3**
* **Pandas**

---

