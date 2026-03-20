import sqlite3
import pandas as pd

DB_NAME = "realistic_chatbot_test.db"

query = """
SELECT c.customer_id, c.first_name, c.last_name, o.order_date, COUNT(o.order_id) AS orders_count
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, o.order_date
HAVING COUNT(o.order_id) > 1 LIMIT 50
"""

conn = sqlite3.connect(DB_NAME)

df = pd.read_sql_query(query, conn)

print(df)

conn.close()
