from employees import (
    add_employee,
    list_employees,
    search_employee,
    employees_db
)

def pause():
    input("\nPress Enter to continue...")

def employee_menu():
    while True:
        print("\n========== EMPLOYEE MANAGEMENT ==========")
        print("1. Add Employee")
        print("2. List Employees")
        print("3. Search Employee")
        print("4. Return to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter employee name: ")
            phone = input("Enter employee phone number: ")
            role = input("Enter employee role: ")

            try:
                employee_id = add_employee(name, phone, role)
                print(f"Employee added successfully. ID: {employee_id}")

            except ValueError as error:
                print(f"Error: {error}")

            pause()

        elif choice == "2":
            list_employees(employees_db)
            pause()

        elif choice == "3":
            search_term = input("Enter name, phone number, or role: ")

            results = search_employee(employees_db, search_term)

            for employee in results:
                print(employee)
            pause()

        elif choice == "4":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please try again.")
            pause()

if __name__ == "__main__":
    employee_menu()