employees_db = []
next_employee_id = 1

def add_employee(name, phone, role):
    global next_employee_id

    if name.strip() == '' or phone.strip() == '' or role.strip() == '':
            raise ValueError("Please provide name, phone number, and role.")

    name =name.strip()
    phone = phone.strip()
    role = role.strip()

    for employee in employees_db:
            if employee['phone'] == phone:
                raise ValueError("employee with this phone number already exists.")

    employee_id = next_employee_id

    employee= {
        'id': employee_id,
        'name': name,
        'phone': phone,
        'role': role
    }
    next_employee_id += 1


    employees_db.append(employee)
    print("Employee added successfully.")
    
    return employee_id


def get_employee(employees_db, employee_id):
    for employee in employees_db:
        if employee['id'] == employee_id:
            return employee
    return None

def list_employees(employees_db):
    if not employees_db:
        print("No employees found.")
        return

    print("employee List:")
    for employee in employees_db:
        print(f"ID: {employee['id']}, Name: {employee['name']}, Phone: {employee['phone']}, Role: {employee['role']}")

def search_employee(employees_db, search_term):
    results = []

    search_term = search_term.strip().lower()
    
    for employee in employees_db:
        if (search_term in employee['name'].lower() or search_term in employee['phone'] or search_term in employee['role'].lower()):
            results.append(employee)
    if not results:
        print("No matching employees found.")
    return results
if __name__ == "__main__":
   add_employee("Kwame", "0241234567", "Tailor")
   add_employee("Ama", "0201234567", "Chief Tailor")

print(get_employee(employees_db, 1))

list_employees(employees_db)

print(search_employee(employees_db, "Ama"))