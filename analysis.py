import sqlite3

# connect to the existing Brownique database
connec = sqlite3.connect("Brownique.db")
cursor = connec.cursor()

print(" BROWNIQUE DATABASE ANALYSIS \n")

# 1️⃣ Show all menu items
print("1️⃣ All Menu Items:\n")
for row in cursor.execute("SELECT item_name, category, price FROM menu_items ORDER BY category;"):
    print(row)
print("\n" + "-"*50 + "\n")

# 2️⃣ Total number of customers
cursor.execute("SELECT COUNT(*) FROM customers;")
print("2️⃣ Total Customers:", cursor.fetchone()[0])
print("\n" + "-"*50 + "\n")

# 3️⃣ Total number of orders
cursor.execute("SELECT COUNT(*) FROM orders;")
print("3️⃣ Total Orders:", cursor.fetchone()[0])
print("\n" + "-"*50 + "\n")

# 4️⃣ Total revenue
cursor.execute("SELECT SUM(total_amount) FROM orders;")
print("4️⃣ Total Revenue: ₹", cursor.fetchone()[0])
print("\n" + "-"*50 + "\n")

# 5️⃣ Most frequently ordered items
print("5️⃣ Most Frequently Ordered Items:\n")
query5 = """
SELECT m.item_name, COUNT(o.item_id) AS times_ordered
FROM order_items o
JOIN menu_items m ON o.item_id = m.item_id
GROUP BY o.item_id
ORDER BY times_ordered DESC;
"""
for row in cursor.execute(query5):
    print(row)
print("\n" + "-"*50 + "\n")

# 6️⃣ Total amount spent by each customer
print("6️⃣ Total Amount Spent by Each Customer:\n")
query6 = """
SELECT c.name, SUM(o.total_amount) AS total_spent
FROM customers c
JOIN orders o ON c.customerid = o.customer_id
GROUP BY c.name
ORDER BY total_spent DESC;
"""
for row in cursor.execute(query6):
    print(row)
print("\n" + "-"*50 + "\n")

# 7️⃣ Orders and total sales per date
print("7️⃣ Total Orders and Sales per Date:\n")
query7 = """
SELECT order_date, COUNT(order_id) AS total_orders, SUM(total_amount) AS total_sales
FROM orders
GROUP BY order_date
ORDER BY order_date;
"""
for row in cursor.execute(query7):
    print(row)
print("\n" + "-"*50 + "\n")

# 8️⃣ Average order value
cursor.execute("SELECT ROUND(AVG(total_amount),2) FROM orders;")
print("8️⃣ Average Order Value: ₹", cursor.fetchone()[0])
print("\n" + "-"*50 + "\n")

# 9️⃣ Category-wise revenue
print("9️⃣ Total Revenue by Category:\n")
query9 = """
SELECT m.category, SUM(m.price * oi.quantity) AS total_revenue
FROM order_items oi
JOIN menu_items m ON oi.item_id = m.item_id
GROUP BY m.category
ORDER BY total_revenue DESC;
"""
for row in cursor.execute(query9):
    print(row)
print("\n" + "-"*50 + "\n")

# 🔟 Items ordered by a specific customer (Neha)
print("🔟 Items Ordered by Customer 'Neha':\n")
query10 = """
SELECT c.name, m.item_name, oi.quantity, o.order_date
FROM customers c
JOIN orders o ON c.customerid = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN menu_items m ON oi.item_id = m.item_id
WHERE c.name = 'Neha';
"""
for row in cursor.execute(query10):
    print(row)

print("\n✅ Analysis Complete!")

# close the connection
connec.close()
