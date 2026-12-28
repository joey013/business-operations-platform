from database import get_connection
from customers import search_customer

connection = get_connection()

customers = connection.execute("""
    SELECT id, name, phone, is_active
    FROM customers
""").fetchall()

print("ALL CUSTOMERS:")

for customer in customers:
    print(dict(customer))

connection.close()

print("\nINACTIVE SEARCH:")

results = search_customer("Joel", 0)

for customer in results:
    print(customer)