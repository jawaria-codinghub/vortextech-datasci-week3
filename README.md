# Sales Performance Dashboard

An interactive Streamlit dashboard for exploring a sample sales dataset by category, region, sales amount, and date.

## What it shows

The dashboard uses a synthetic sales dataset (`sales_data.csv`, 500 rows) with the following columns:

- `date` — transaction date (2024)
- `category` — product category (Electronics, Clothing, Home & Garden, Sports, Books)
- `region` — sales region (North, South, East, West)
- `sales` — sale amount in dollars
- `quantity` — units sold
- `profit_margin` — profit margin percentage
- `profit` — profit in dollars (sales × profit margin)

## Filters

- **Category** (multi-select dropdown) — choose one or more product categories
- **Region** (dropdown) — choose a single region or "All"
- **Sales Range** (slider) — filter transactions by dollar amount
- **Date Range** (date picker) — filter transactions by date
- **Sort** (radio) — sort the raw data table by date, sales, or profit

## Visualizations

1. **Bar chart** — total sales by category
2. **Donut chart** — sales share by region
3. **Area chart** — sales trend over time
4. **Scatter plot** — sales vs. profit margin, sized by quantity and colored by region
5. A **top 5 transactions** table and a **filtered raw data table**
6. KPI cards for total sales, total profit, average order value, and record count

All charts and tables update live as filters change. The dashboard is organized into three tabs: **Overview**, **Trends**, and **Raw Data**, and includes a button to download the currently filtered data as a CSV.

## Design

The dashboard uses a custom dark "data terminal" theme (deep navy background, gold and teal accents, Space Grotesk/Inter/JetBrains Mono type) defined in `.streamlit/config.toml` and inline CSS, with subtle hover and gradient animation touches.

## How to run it

1. Make sure you have Python 3.8+ installed.
2. Clone this repository and move into the folder:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```
3. (Optional but recommended) create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate      # on Windows: venv\Scripts\activate
   ```
4. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the dashboard:
   ```bash
   streamlit run dashboard.py
   ```
6. Streamlit will automatically open the dashboard in your browser (usually at `http://localhost:8501`). If it doesn't, open that URL manually.

## Project structure

```
.
├── dashboard.py       # main Streamlit app
├── sales_data.csv     # sample dataset
├── requirements.txt   # Python dependencies
└── README.md          # this file
```

## Using your own dataset

To use your own data instead of the sample dataset, replace `sales_data.csv` with your file and update the column names referenced in `dashboard.py` (`category`, `region`, `sales`, `quantity`, `profit_margin`, `date`) to match your own columns.
