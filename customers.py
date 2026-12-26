customers_db = []
next_customer_id = 1

def add_customer(name, phone):
    global next_customer_id

    if name.strip() == '' or phone.strip() == '':
            raise ValueError("Please provide both name and phone number.")

    for customer in customers_db:
            if customer['phone'] == phone:
                raise ValueError("Customer with this phone number already exists.")

    customer_id = next_customer_id

    customer= {
        'id': customer_id,
        'name': name,
        'phone': phone.strip(),
    }
    next_customer_id += 1

    customers_db.append(customer)

    return customer_id

def get_customer(customers_db, customer_id):
    for customer in customers_db:
        if customer['id'] == customer_id:
            return customer
    return None

def list_customers(customers_db):
    if not customers_db:
        print("No customers found.")
        return

    print("\n========== CUSTOMER LIST ==========")

    for customer in customers_db:
        print(f"ID: {customer['id']}")
        print(f"Name: {customer['name']}")
        print(f"Phone: {customer['phone']}")
        print("----------------------------------")

def search_customer(customers_db, search_term):
    results = []

    search_term = search_term.lower()

    for customer in customers_db:
        if (search_term in customer['name'].lower() or search_term in customer['phone']):
            results.append(customer)
    if not results:
        print("No matching customers found.")
    return results

if __name__ == "__main__": 
    add_customer("Kwame", "0241234567")
    add_customer("Ama", "0201234567")

print(get_customer(customers_db, 1))

list_customers(customers_db)

print(search_customer(customers_db, "Ama"))