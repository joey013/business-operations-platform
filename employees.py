employees_db = []
next_employee_id = 1


def add_employee(name, phone, role):
    global next_employee_id

    name = name.strip()
    phone = phone.strip()
    role = role.strip()

    if not name or not phone or not role:
        raise ValueError("Please provide name, phone number, and role.")

    for employee in employees_db:
        if employee['phone'] == phone:
            raise ValueError("An employee with this phone number already exists.")

    employee = {
        'id': next_employee_id,
        'name': name,
        'phone': phone,
        'role': role
    }

    employees_db.append(employee)
    employee_id = next_employee_id
    next_employee_id += 1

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

    print("\n========== EMPLOYEE LIST ==========")

    for employee in employees_db:
        print(f"ID: {employee['id']}")
        print(f"Name: {employee['name']}")
        print(f"Phone: {employee['phone']}")
        print(f"Role: {employee['role']}")
        print("----------------------------------")


def search_employee(employees_db, search_term):
    results = []
    search_term = search_term.strip().lower()

    for employee in employees_db:
        if (
            search_term in employee['name'].lower()
            or search_term in employee['phone']
            or search_term in employee['role'].lower()
        ):
            results.append(employee)

    if not results:
        print("No matching employees found.")

    return results


if __name__ == "__main__":
    add_employee("Kwame", "0241234567", "Tailor")
    add_employee("Ama", "0201234567", "Chief Tailor")
    list_employees(employees_db)