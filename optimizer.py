import pandas as pd
import numpy as np
import os

# Set directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)

# 1. Load data
replenishment = pd.read_csv('data/replenishment_inputs_store_sku.csv')
products = pd.read_csv('data/fact_sales_store_sku_daily.csv')[['product_id', 'category']].drop_duplicates()

# Merge categories to identify perishables
replenishment = replenishment.merge(products, on='product_id', how='left')

# 2. SETTINGS & CONSTRAINTS
SERVICE_LEVEL_Z = 1.645  # 95% service level
TARGET_DAYS_COVER = 14   # We want to hold 2 weeks of stock
DEFAULT_MOQ = 10         # Minimum Order Quantity

# 3. COMPUTE SAFETY STOCK (Based on variability)
# Formula: Z * StdDev * sqrt(LeadTime)
replenishment['safety_stock'] = (
    SERVICE_LEVEL_Z * replenishment['sales_std_dev'] * np.sqrt(replenishment['lead_time_days'])
).fillna(0)

# 4. COMPUTE REORDER POINT (ROP)
replenishment['rop'] = (
    (replenishment['avg_daily_sales'] * replenishment['lead_time_days']) + 
    replenishment['safety_stock']
)

# 5. COMPUTE RECOMMENDED ORDER QUANTITY (Target Days Cover)
# "Order up to" level
replenishment['target_stock'] = replenishment['avg_daily_sales'] * TARGET_DAYS_COVER
replenishment['order_qty'] = replenishment['target_stock'] - replenishment['safety_stock']

# 6. APPLY CONSTRAINTS
# Constraint A: MOQ
replenishment['order_qty'] = replenishment['order_qty'].apply(lambda x: max(x, DEFAULT_MOQ))

# Constraint B: Shelf Life (Perishables shouldn't exceed 7 days of stock)
perishable_categories = ['dairy', 'produce', 'meat', 'bakery']
replenishment.loc[replenishment['category'].isin(perishable_categories), 'order_qty'] = \
    replenishment['avg_daily_sales'] * 7

# Final Cleanup
replenishment = replenishment.round(0)
replenishment.to_csv('data/final_replenishment_plan.csv', index=False)

print("--- ADVANCED REPLENISHMENT PLAN ---")
print(replenishment[['store_id', 'product_id', 'rop', 'order_qty', 'category']].head(15))