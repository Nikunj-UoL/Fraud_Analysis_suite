-- Project: Finding Suspicious Transactions
-- 1. Setup: Creating a table to mimic the company's database
CREATE TABLE transactions (
    trans_id INT PRIMARY KEY,
    user_id INT,
    amount DECIMAL(10, 2),
    t_date TIMESTAMP,
    country VARCHAR(3)
);

-- 2. Mock Data: I inserted some fake rows to test my queries.
-- User 101 is acting weird (jumping countries).
INSERT INTO transactions VALUES 
(1, 101, 50.00, '2023-10-25 10:00:00', 'IND'),
(2, 101, 100.00, '2023-10-25 10:05:00', 'IND'),
(3, 101, 25000.00, '2023-10-25 10:10:00', 'USA'), -- Suspicious!
(4, 102, 120.00, '2023-10-25 11:00:00', 'IND');

-- QUERY 1: The "Velocity Check"
-- Problem: If a user swipes their card too many times in a short period, it's risky.
-- My Solution: I count transactions per user in the last hour.
-- If count > 10, I flag them.

SELECT 
    user_id, 
    COUNT(*) as trans_count
FROM transactions
WHERE t_date > NOW() - INTERVAL 1 HOUR
GROUP BY user_id
HAVING count(*) > 10; -- I chose 10 as the threshold because normal people don't buy 10 things in an hour.


-- QUERY 2: High Value Anomalies ("Whales")
-- Problem: If someone usually spends $50 but suddenly spends $5000, that's weird.
-- My Solution: Compare current transaction to the user's average.

SELECT 
    t.user_id,
    t.amount,
    (SELECT AVG(amount) FROM transactions WHERE user_id = t.user_id) as avg_spend
FROM transactions t
WHERE t.amount > (
    (SELECT AVG(amount) FROM transactions WHERE user_id = t.user_id) * 5
);
-- I am flagging anything 5 times bigger than their average.


-- QUERY 3: Impossible Travel
-- Problem: You can't be in India and USA at the same time.
-- My Solution: Find transactions from the same user on the same day in different countries.

SELECT 
    a.user_id, 
    a.country as location_1, 
    b.country as location_2
FROM transactions a
JOIN transactions b 
    ON a.user_id = b.user_id
WHERE a.country <> b.country
AND DATE(a.t_date) = DATE(b.t_date);