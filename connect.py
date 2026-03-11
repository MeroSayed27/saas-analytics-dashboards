import mysql.connector
import pandas as pd

# 1️⃣ Connect to MySQL (without specifying database)
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cursor = conn.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS saas_analytics_db")
conn.commit()
conn.close()

# Now connect to the database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="saas_analytics_db"
)

print("Connect successfully!")

# Assuming conn is your active connection
cursor = conn.cursor()

# Create Users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    country VARCHAR(50),
    signup_date DATE
);
""")


# Create Subscriptions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS subscriptions (
    subscription_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    plan VARCHAR(50),
    start_date DATE,
    end_date DATE,
    amount_paid DECIMAL(10,2),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
""")

# Add column if not exists (in case table exists without it)
try:
    cursor.execute("ALTER TABLE subscriptions ADD COLUMN amount_paid DECIMAL(10,2)")
except:
    pass

# Create Payments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    amount_paid DECIMAL(10,2),
    payment_date DATE,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);
""")

conn.commit()
print("Tables created successfully!")

# Insert sample users
cursor.execute("""
INSERT INTO users (name, email, country, signup_date)
VALUES
('John Smith', 'john@example.com', 'USA', '2023-01-10'),
('Maria Lopez', 'maria@example.com', 'Spain', '2023-02-15'),
('Li Wei', 'liwei@example.com', 'China', '2023-03-20'),
('Ahmed Hassan', 'ahmed@example.com', 'Egypt', '2023-04-05');
""")

conn.commit()

print("Users inserted successfully")


# Insert subscriptions
cursor.execute("""
INSERT INTO subscriptions (user_id, plan, start_date, end_date, amount_paid)
VALUES
(1, 'Basic', '2023-01-10', '2023-07-10', 60),
(2, 'Pro', '2023-02-15', '2023-08-15', 120),
(3, 'Enterprise', '2023-03-20', '2024-03-20', 500),
(4, 'Pro', '2023-04-05', '2023-10-05', 120);
""")

conn.commit()

print("Subscriptions inserted successfully")

# Query total revenue
cursor.execute("""
SELECT SUM(amount_paid) FROM subscriptions
""")

result = cursor.fetchone()

print("Total Revenue:", result[0])

# Find most popular plan
cursor.execute("""
SELECT plan, COUNT(*) AS total
FROM subscriptions
GROUP BY plan
ORDER BY total DESC
""")

results = cursor.fetchall()

print("Plan popularity:")
for row in results:
    print(row)



# Calculate Monthly Recurring Revenue (MRR)

cursor.execute("""
SELECT SUM(amount_paid)
FROM subscriptions
""")

mrr = cursor.fetchone()[0]

print("Monthly Recurring Revenue:", mrr)

# For demo, let's add it manually to subscriptions
try:
    cursor.execute("""
    ALTER TABLE subscriptions
    ADD COLUMN is_active TINYINT DEFAULT 1
    """)
    conn.commit()
except:
    pass

# Churn Rate = (Number of canceled customers / Total customers) * 100
cursor.execute("""
SELECT 
    SUM(CASE WHEN is_active = 0 THEN 1 ELSE 0 END) AS churned_customers,
    COUNT(user_id) AS total_customers
FROM subscriptions
""")

churned, total = cursor.fetchone()
churn_rate = (churned / total) * 100 if total > 0 else 0

print("Churn Rate (%):", churn_rate)


# Count how many users are on each plan
cursor.execute("""
SELECT plan, COUNT(user_id) AS total_users
FROM subscriptions
GROUP BY plan
""")
plan_counts = cursor.fetchall()

for plan, total in plan_counts:
    print(f"Plan: {plan}, Users: {total}")


# Revenue per plan
cursor.execute("""
SELECT plan, SUM(amount_paid) AS revenue
FROM subscriptions
GROUP BY plan
""")
plan_revenue = cursor.fetchall()

for plan, revenue in plan_revenue:
    print(f"Plan: {plan}, Revenue: ${revenue}")


import matplotlib.pyplot as plt

plans = [row[0] for row in plan_revenue]
revenue = [row[1] for row in plan_revenue]

plt.bar(plans, revenue, color='skyblue')
plt.title("Revenue by Plan")
plt.xlabel("Plan")
plt.ylabel("Revenue ($)")
plt.show()

# Total revenue per month
cursor.execute("""
SELECT DATE_FORMAT(signed_up, '%Y-%m') AS month, SUM(amount_paid) AS mrr
FROM subscriptions
GROUP BY month
ORDER BY month
""")
mrr_data = cursor.fetchall()

for month, mrr in mrr_data:
    print(f"Month: {month}, MRR: ${mrr}")



# Count users who signed up each month
cursor.execute("""
SELECT DATE_FORMAT(signed_up, '%Y-%m') AS signup_month, COUNT(user_id) AS total_users
FROM subscriptions
GROUP BY signup_month
ORDER BY signup_month
""")
cohort_data = cursor.fetchall()

for month, users in cohort_data:
    print(f"Signup Month: {month}, Users: {users}")



months = [row[0] for row in mrr_data]
mrr = [row[1] for row in mrr_data]

plt.plot(months, mrr, marker='o', color='green')
plt.title("Monthly Recurring Revenue (MRR)")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.show()