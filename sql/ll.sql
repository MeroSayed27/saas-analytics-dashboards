INSERT INTO users (name, email, country, signed_date)
VALUES ('Amir', 'amirrdfff@gmail.com', 'Egypt', '2026-02-26');

SELECT user_id, name  FROM users;

INSERT INTO subscriptions (user_id, plan, monthly_price, start_date, end_date)
VALUES (1, 'Basic', 10.00, '2026-02-26', '2026-03-26');

SELECT * FROM subscriptions;

INSERT INTO payments (user_id, amount, payment_date)
VALUES (1, 10.00, '2026-02-26');

SELECT * FROM payments;

-- join the tables to see all infi together

SELECT 
	u.user_id,
    u.name,
    u.email,
    u.country,
    s.plan,
    s.monthly_price,
    s.start_date,
    s.end_date,
    p.amount AS payment_amout,
    p.payment_date
FROM users u
LEFT JOIN subscriptions s ON u.user_id = s.user_id
LEFT JOIN payments p ON u.user_id = p.user_id
WHERE u.user_id = 4;

INSERT INTO users (name, email, country, signed_date) VALUES
('Alice Johnson', 'alice.johnson@example.com', 'UK', '2026-02-20'),
('Bob Smith', 'bob.smith@example.com', 'Germany', '2026-02-21'),
('Charlie Lee', 'charlie.lee@example.com', 'France', '2026-02-22');
