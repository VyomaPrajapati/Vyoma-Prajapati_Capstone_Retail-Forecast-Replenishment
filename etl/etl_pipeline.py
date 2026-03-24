import pandas as pd
import json
import os
# 1. FIX: This finds the "Grandparent" directory (the main Project folder)
# os.path.abspath(__file__) is the script location
# dirname(...) of that is the /etl/ folder
# dirname(...) of THAT is the /Capstone Project/ folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(BASE_DIR)

print(f"Current Working Directory set to: {os.getcwd()}")



if not os.path.exists('data'):
    os.makedirs('data')

def standardize_columns(df):
    """Renames common column variations found in retail datasets."""
    mapping = {
        # Product/Store IDs
        'sku_id': 'product_id', 'sku': 'product_id', 'item_id': 'product_id',
        'st_id': 'store_id', 'store': 'store_id',
        # Inventory levels
        'quantity': 'on_hand_stock', 'stock': 'on_hand_stock', 
        'inventory': 'on_hand_stock', 'stock_level': 'on_hand_stock',
        # Sales
        'units': 'units_sold', 'qty_sold': 'units_sold'
    }
    return df.rename(columns=mapping)

def load_and_clean():
    print("Step 1: Loading raw data...")
    
    with open('raw_data/products.json', 'r') as f:
        products_df = standardize_columns(pd.DataFrame(json.load(f)))
    
    if 'category' in products_df.columns:
        products_df['category'] = products_df['category'].str.lower().str.strip()
    
    stores_df = pd.read_csv('raw_data/stores.csv')
    calendar_df = pd.read_csv('raw_data/calendar.csv')
    
    # Standardize names across all CSVs
    sales_df = standardize_columns(pd.read_csv('raw_data/sales_daily.csv')).drop_duplicates()
    inv_df = standardize_columns(pd.read_csv('raw_data/inventory_daily.csv'))
    po_df = standardize_columns(pd.read_csv('raw_data/purchase_orders.csv'))
    
    return products_df, stores_df, sales_df, calendar_df, inv_df, po_df

# --- MAIN EXECUTION ---
try:
    products, stores, sales, calendar, inventory, pos = load_and_clean()

    # --- OUTPUT 1: FACT SALES ---
    print("Step 2: Generating Fact Sales...")
    sales['date'] = pd.to_datetime(sales['date'])
    calendar['date'] = pd.to_datetime(calendar['date'])
    fact_sales = sales.merge(calendar, on='date', how='left')
    fact_sales = fact_sales.merge(products[['product_id', 'price', 'cost']], on='product_id', how='left')
    fact_sales['revenue'] = fact_sales['units_sold'] * fact_sales['price']
    fact_sales.to_csv('data/fact_sales_store_sku_daily.csv', index=False)

    # --- OUTPUT 2: FACT INVENTORY ---
    print("Step 3: Generating Fact Inventory...")
    inventory['date'] = pd.to_datetime(inventory['date'])
    
    # Logic fix: Ensure we have the column name we expect
    if 'on_hand_stock' not in inventory.columns:
        # If it's still missing, we'll assume the first numeric column after IDs is stock
        cols = inventory.select_dtypes(include=['number']).columns
        if len(cols) > 0:
            inventory = inventory.rename(columns={cols[0]: 'on_hand_stock'})

    inventory['out_of_stock_flag'] = (inventory['on_hand_stock'] == 0).astype(int)
    inventory['day_of_week'] = inventory['date'].dt.day_name()
    inventory.to_csv('data/fact_inventory_store_sku_daily.csv', index=False)

    # --- OUTPUT 3: REPLENISHMENT INPUTS ---
    print("Step 4: Generating Replenishment Inputs...")
    lead_time = pos.groupby('product_id')['lead_time_days'].mean().reset_index()
    sales_stats = sales.groupby(['store_id', 'product_id'])['units_sold'].agg(['mean', 'std']).reset_index()
    sales_stats.columns = ['store_id', 'product_id', 'avg_daily_sales', 'sales_std_dev']
    
    replenishment = sales_stats.merge(lead_time, on='product_id', how='left')
    # 1. Fill missing lead times and sales stats at the source
    replenishment['lead_time_days'] = replenishment['lead_time_days'].fillna(replenishment['lead_time_days'].median())
    # 2. Fill everything else (like std dev for single-sale items) with 0
    replenishment = replenishment.fillna(0)

    replenishment.to_csv('data/replenishment_inputs_store_sku.csv', index=False)

    print("\n" + "="*30)
    print("✅ SUCCESS: Data processing finished!")
    print("Check the 'data' folder in your project sidebar.")
    print("="*30)

except Exception as e:
    print(f"\n❌ ERROR: {e}")