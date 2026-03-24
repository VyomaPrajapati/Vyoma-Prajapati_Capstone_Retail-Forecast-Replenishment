# Retail Demand Forecasting & Inventory Replenishment Planner
## Part A: Project Framing Document

This document serves as the strategic blueprint for the Business Analytics Associate’s capstone project.It outlines the North Star metric, supporting KPIs, and the operational scope required to balance stock availability with cost efficiency.

---

## 1. Business Objective
The primary goal is to design a data-backed replenishment system that effectively mitigates two core retail challenges:
**Minimize Stockouts:** Prevent lost sales and maintain customer satisfaction.
**Optimize Inventory:** Reduce overstock to free up blocked cash and lower holding costs.

---

## 2. North Star Metric
**Lost Sales Avoided (Currency Value)**.
**Justification:** This metric directly quantifies the financial recovery achieved by the replenishment plan.It is calculated as the estimated demand during stockout periods multiplied by the product unit price.

---

## 3. Supporting KPIs
To ensure a holistic view of the supply chain, the following metrics will be tracked:

| Category | KPI | Definition |
| :--- | :--- | :--- |
| **Accuracy** | **Forecast Accuracy (WAPE/MAPE)** |Measures the reliability of demand predictions. |
| **Availability** | **Stockout Rate** | % of SKU-store combinations with zero on-hand inventory. |
| **Availability** | **Fill Rate** |% of customer demand satisfied by available stock. |
| **Efficiency** | **Inventory Turns** | Proxy for how many times inventory is sold and replace. |
| **Efficiency** | **Days of Inventory on Hand (DOH)** |How long current stock will last based on recent demand. |
| **Risk** | **Overstock Rate** |% of items where DOH exceeds defined thresholds. |
| **Financial** | **Holding Cost Proxy** | Estimated cost calculated as (Inventory Value × Holding Rate). |
| **Logistics** | **Lead Time Days** | Duration between placing a PO and receiving stock. |
| **Safety** | **Safety Stock** |Buffer inventory maintained to protect against demand volatility. |
| **Reorder** | **Reorder Point (ROP)** | The inventory level that triggers a new replenishment order. |

---

## 4. Scope & Granularity
**Forecasting Horizon:** 28 days (4 weeks).
**Granularity:** SKU-Store / SKU-Warehouse level.
**Technical Constraints:** The plan must incorporate Minimum Order Quantities (MOQ) and shelf-life limitations.

---

## 5. Stakeholder Questions
The final solution must answer these critical business questions:
1.**Revenue Recovery:** Which top 10 SKU-store pairs contribute most to our lost sales proxy?.
2.**Imminent Risk:** Which products are projected to hit zero stock before the next replenishment arrives?.
3.**Capital Efficiency:** Where is our cash trapped in overstock that should be discounted or transferred?.
4.**Model Reliability:** Which forecasting approach (Baseline vs. ML) performs better by category?.
5.**Operational Action:** What is the specific recommended order quantity for the next cycle?.

---