from employees import (
    add_employee,
    list_employees,
    search_employee,
    employees_db
)

from customers import (
    add_customer,
    list_customers,
    search_customer,
    customers_db
)
from orders import (
    create_order, 
    add_dress, 
    assign_employee, 
    update_dress_status, 
    view_orders)

def pause():
    input("\nPress Enter to continue...")

def main_menu():
    while True:
        print("\n========== FASHION WORKSHOP MANAGEMENT ==========")
        print("1. Employee Management")
        print("2. Customer Management")
        print("3. Order Management")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            employee_menu()
        elif choice == "2":
            customer_menu()
        elif choice == "3":
            order_menu()
        elif choice == "4":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
            pause()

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

def customer_menu():
    while True:
        print("\n========== CUSTOMER MANAGEMENT ==========")
        print("1. Add Customer")
        print("2. List Customers")
        print("3. Search Customer")
        print("4. Return to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            phone = input("Enter customer phone number: ")

            try:
                customer_id = add_customer(name, phone)
                print(f"Customer added successfully. ID: {customer_id}")

            except ValueError as error:
                print(f"Error: {error}")

            pause()

        elif choice == "2":
            list_customers(customers_db)
            pause()

        elif choice == "3":
            search_term = input("Enter name or phone number: ")

            results = search_customer(customers_db, search_term)

            for customer in results:
                print(customer)
            pause()

        elif choice == "4":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please try again.")
            pause()

def order_menu():
    while True:
        print("\n========== ORDER MANAGEMENT ==========")
        print("1. Create Order")
        print("2. Add a dress to an existing order")
        print("3. Assign an employee to a dress")
        print("4. Update a dress's status")
        print("5. View all orders")
        print("6. Return to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            customer_id = int(input("Enter Customer ID: "))


            try:
                order_id = create_order(customer_id)
                print(f"Order created successfully. ID: {order_id}")

            except ValueError as error:
                print(f"Error: {error}")

            pause()

        elif choice == "2":
            order_id = int(input("Enter Order ID: "))
            description = input("Enter dress description: ")    
            deadline = input("Enter deadline: ")

            try:
                dress_id = add_dress(order_id, description, deadline)
            except ValueError as error:
                print(f"Error: {error}")
            else:
                print(f"Dress added successfully. ID: {dress_id}")
            pause()

        elif choice == "3":
            order_id = int(input("Enter Order ID: "))
            dress_id = int(input("Enter Dress ID: "))
            employee_id = int(input("Enter Employee ID: "))

            try:
                assign_employee(order_id, dress_id, employee_id)
            except ValueError as error:
                print(f"Error: {error}")
            else:
                print("Employee assigned successfully.")
            pause()
            
        elif choice == "4":
            order_id = int(input("Enter Order ID: "))
            dress_id = int(input("Enter Dress ID: "))
            status = input("Enter new status (pending, in progress, completed): ")

            try:
                update_dress_status(order_id, dress_id, status)
            except ValueError as error:
                print(f"Error: {error}")
            else:
                print("Dress status updated successfully.")
            pause()

        elif choice == "5":
            view_orders()
            pause()

        elif choice == "6":
            print("Returning to main menu...")
            break

        else:
            print("Invalid choice. Please try again.")
            pause()


if __name__ == "__main__":
    main_menu()