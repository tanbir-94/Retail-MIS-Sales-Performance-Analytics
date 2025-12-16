-- Test Connection & Data
SELECT COUNT(*) FROM sales_transactions;
SELECT COUNT(*) FROM customer_master;
SELECT COUNT(*) FROM inventory_data;



-- Retail MIS - Business Intelligence 
--  Customer Value Analysis
SELECT 
    c.customer_name,
    COUNT(s.transaction_id) as total_orders,
    SUM(s.sales_amount) as lifetime_value
FROM sales_transactions s
JOIN customer_master c ON s.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY lifetime_value DESC
LIMIT 10;

--  Daily Sales Performance  
SELECT 
    date,
    SUM(sales_amount) as daily_revenue,
    SUM(profit) as daily_profit,
    COUNT(*) as transaction_count
FROM sales_transactions
GROUP BY date
ORDER BY date DESC
LIMIT 15;

--  Low Stock Inventory Alert
SELECT 
    p.product_name,
    p.category,
    i.warehouse_id,
    i.current_stock,
    i.reorder_level,
    (i.reorder_level - i.current_stock) as shortage
FROM inventory_data i
JOIN product_master p ON i.product_id = p.product_id
WHERE i.current_stock < i.reorder_level
ORDER BY shortage DESC;