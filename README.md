# Retail Demand Forecasting & Inventory Replenishment Planner

## 1. Project Overview & North Star
**The Problem:** Retail operations face a constant battle between "Dead Capital" (overstock) and "Revenue Leakage" (stockouts). Static replenishment models fail to account for the volatility of modern consumer behavior and holiday seasonality, leading to significant financial inefficiency.

**The North Star Metric:** **Lost Sales Avoided (₹)**
* **Justification:** This metric serves as the ultimate validator of the project’s success, quantifying the financial recovery achieved by aligning supply with predicted demand. It directly reflects the bottom-line impact of the replenishment strategy.

**Supporting KPIs:**
* **Forecast Accuracy (WAPE/MAPE):** Measuring the reliability of demand predictions.
* **Safety Stock & Reorder Point (ROP):** Strategic buffer levels to ensure 95% serviceability.
* **Inventory Turns & Days of Inventory on Hand (DOH):** Metrics for capital efficiency and movement.

---

## 2. Forecasting Methods Used
We moved beyond simple moving averages to a robust statistical and machine learning approach implemented in Python:
* **Baseline Statistical Modeling:** Time-series decomposition to capture underlying trends and seasonality.
* **Feature Engineering:** Integration of **Holiday Flags** and **Promotion Cycles** to account for demand spikes (observed spikes up to 180% in specific categories).
* **Ensemble ML Approach:** Leveraging Python-based regression and time-series libraries to minimize **Forecast Bias**.
* **Safety Stock Logic:** A dynamic formula accounting for Lead Time variability and Demand Standard Deviation to protect against uncertainty.

---

## 3. How to Run ETL End-to-End
The project utilizes a structured Python-based ETL pipeline to transform raw data into a "Dashboard-Ready" format.

**Step 1: Data Ingestion & Cleaning**
* Ingest raw transaction logs, inventory snapshots, and product metadata.
* Handle nulls and outliers in unit sales to prevent forecast skewing.

**Step 2: Transformation & Feature Engineering**
* **Aggregation:** Resample data to a daily SKU-Store granularity.
* **Financial Layer:** Calculate **Potential Lost Revenue** by multiplying stockout-duration demand by the unit cost.
* **Logic Layer:** Apply Python functions to calculate `ROP` and `Final_Order_Qty` based on the defined replenishment policy, including Minimum Order Quantities (MOQ) and Lead Times.

**Step 3: Loading (The Pipeline Output)**
* The script exports a processed `.csv` or `.hyper` file, serving as the "Single Source of Truth" for the visualization layer.

---

## 4. Curated Outputs Generated
The analytics suite is divided into four strategic views, taking the user from high-level risk to SKU-level action:

1. **View 1: Executive Summary:** Tracking the North Star metric (Lost Sales Avoided) and overall financial health.
2. **View 2: Forecast Explorer:** A deep dive into actual vs. predicted sales with holiday overlays to validate model performance.
3. **View 3: Inventory Risk Monitor:** An "Actionable Insight" view identifying the Top 10 SKU-Store pairs contributing to revenue leakage.
4. **View 4: Replenishment Planner:** A functional PO generator (Purchase Order List) showing exactly which SKUs need ordering and the associated investment cost (₹).

---

## 5. Dashboard Tool & How to Open
* **Tool Used:** Tableau Desktop / Tableau Public.
* **File:** `_Capstone_RetailForecastReplenishment.twbx`
* **Instructions:**
    1. Ensure you have **Tableau Desktop** or the free **Tableau Reader** installed.
    2. Open the `.twbx` file to view the interactive dashboards.
    3. **Navigation:** Use the integrated "Next" and "Back" buttons within the dashboard to flow through the business logic flow.
    4. **Interactivity:** The dashboard utilizes **Context Filters** and **Action Filters**. Clicking a category in the "PO Summary" will automatically filter the granular "SKU Planner" below it.