
-- 1. Top 5 funds by AUM
SELECT fund_id, SUM(aum) as total_aum FROM fact_aum GROUP BY fund_id ORDER BY total_aum DESC LIMIT 5;
-- 2. Average NAV per month
SELECT strftime('%Y-%m', date_id) as month, AVG(nav) as avg_nav FROM fact_nav GROUP BY month ORDER BY month;
-- 3. SIP YoY growth
SELECT strftime('%Y', date_id) as year, SUM(amount) as sip_total FROM fact_transactions WHERE type='SIP' GROUP BY year ORDER BY year;
-- 4. Transactions by type
SELECT type, COUNT(*) as cnt, SUM(amount) as total FROM fact_transactions GROUP BY type;
-- 5. Funds with expense_ratio < 1%
SELECT fund_id, expense_ratio FROM fact_performance WHERE expense_ratio < 1 ORDER BY expense_ratio;
-- 6. Top 5 funds by 1Y return
SELECT fund_id, return_1y FROM fact_performance ORDER BY return_1y DESC LIMIT 5;
-- 7. Total Redemption vs SIP
SELECT type, SUM(amount) as total FROM fact_transactions GROUP BY type;
-- 8. Monthly transaction count
SELECT strftime('%Y-%m', date_id) as month, COUNT(*) as txn_count FROM fact_transactions GROUP BY month ORDER BY month;
-- 9. Average expense ratio
SELECT AVG(expense_ratio) as avg_expense FROM fact_performance;
-- 10. NAV trend for fund 1
SELECT date_id, nav FROM fact_nav WHERE fund_id=1 ORDER BY date_id;
