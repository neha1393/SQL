import sqlite3
#iam creating a connection to  brownique database
connec=sqlite3.connect("Brownique.db")
cursor=connec.cursor()

cursor.executescript(""" 
                    CREATE TABLE IF NOT EXISTS customers(
                        customerid INTEGER PRIMARY KEY,name TEXT,city TEXT,phone TEXT);
                    CREATE TABLE IF NOT EXISTS menu_items(
                        item_id INTEGER PRIMARY KEY,item_name TEXT,category TEXT,price REAL);
                    CREATE TABLE IF NOT EXISTS orders(
                        order_id INTEGER PRIMARY KEY,customer_id INTEGER,order_date DATE,total_amount REAL);
                    CREATE TABLE IF NOT EXISTS order_items(
                        order_items_id INTEGER PRIMARY KEY,order_id INTEGER,item_id INTEGER,quantity INTEGER);
                    """)

connec.commit()
print("Tables are created successfully in Bwownique database")
connec.close()