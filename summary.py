import pandas as pd

print("📊 DATASET SUMMARY")
print("="*50)

# 1. Product Master
products = pd.read_csv('data/product_master.csv')
print(f"1. Products: {len(products)} items")
print(f"   Categories: {products['category'].unique()}")
print(f"   Price Range: ₹{products['cost_price'].min():.2f} to ₹{products['mrp'].max():.2f}")

# 2.Sales Transactions
sales = pd.read_csv('data/sales_transactions.csv')
print(f"\n2. Sales: {len(sales)} transactions")
print(f"   Date Range: {sales['date'].min()} to {sales['date'].max()}")
print(f"   Total Revenue: ₹{sales['sales_amount'].sum():,.2f}")
print(f"   Total Profit: ₹{sales['profit'].sum():,.2f}")

# 3.Customers
customers = pd.read_csv('data/customer_master.csv')
print(f"\n3. Customers: {len(customers)}")
print(f"   Regions: {customers['region'].unique()}")

# 4. Inventory
inventory = pd.read_csv('data/inventory_data.csv')
print(f"\n4. Inventory: {len(inventory)} records")
print(f"   Warehouses: {inventory['warehouse_id'].unique()}")
print(f"   Low Stock Items: {(inventory['current_stock'] < inventory['reorder_level']).sum()}")
