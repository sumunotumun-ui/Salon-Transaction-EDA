
-- name: top_grossing_services
-- 1. Top-grossing salon services
SELECT
    service,
    SUM(price * quantity) AS total_revenue
FROM transactions
GROUP BY service
ORDER BY total_revenue DESC;

-- name: average_prices
-- 2. Average price per service
SELECT
    service,
    ROUND(AVG(price), 2) AS average_price
FROM transactions
GROUP BY service
ORDER BY average_price DESC;

-- name: monthly_revenue
-- 3. Monthly revenue
SELECT
    strftime('%Y-%m', date) AS month,
    SUM(price * quantity) AS monthly_revenue
FROM transactions
GROUP BY month
ORDER BY month;

-- name: pricing_proxy
-- 4. Simple price-elasticity proxy
SELECT
    service,
    ROUND(AVG(price), 2) AS average_price,
    ROUND(AVG(quantity), 2) AS average_quantity
FROM transactions
GROUP BY service
ORDER BY average_price DESC;