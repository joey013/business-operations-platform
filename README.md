Workshop Management System

A desktop business operations application built with Python to help manage the daily activities of a fashion and sewing workshop.

The system is designed to simplify customer management, employee records, order creation, dress tracking, and deadline monitoring.

Tech Stack

- Python – Application logic
- SQLite – Database management
- CustomTkinter – Desktop user interface
- phonenumbers – International phone number validation

Features

1. Customer Management

- Register new customers.
- Search customers by name.
- Search using phone numbers.
- Validate international phone numbers.
- Update customer phone numbers.
- Deactivate and reactivate customer records.
- Preserve customer records for historical reference.

2. Employee Management

- Register employees.
- Search employees.
- Update employee phone numbers and roles.
- Deactivate and reactivate employee records.
- Preserve historical employee records.

3. Dashboard

- Display customer and employee statistics.
- Monitor active orders and pending dresses.
- Automatically refresh dashboard statistics.
- Highlight upcoming dress deadlines.

4. Order Management

- Create orders for registered customers.
- Add multiple dresses to a single order.
- Assign individual deadlines to each dress.
- Track dress statuses.
- Support employee assignments at the database level.

5. Deadline Monitoring

- Identify dresses approaching their deadlines.
- Monitor overdue dresses.
- Display dresses due within the next seven days.
- Track deadlines individually rather than assigning one deadline to an entire order.

Project Structure

business_operations/
│
├── main.py
├── database.py
├── customers.py
├── employees.py
├── orders.py
├── phone_validation.py
│
└── interface/
    ├── __init__.py
    ├── dashboard.py
    ├── customers_page.py
    ├── employees_page.py
    └── orders_page.py

Getting Started

1. Clone the repository

git clone YOUR_REPOSITORY_URL

2. Navigate into the project

cd business_operations

3. Install dependencies

pip install customtkinter phonenumbers

4. Run the application

py main.py

Development Status

The project is under active development.

Implemented:

- Database structure and SQLite integration.
- Customer management.
- Employee management.
- Dashboard.
- Order creation with multiple dresses and individual deadlines.
- Deadline monitoring.

Planned:

- Customer order history and full order viewing.
- Detailed order management interface.
- Employee assignment interface.
- Dress status management interface.
- Additional workflow improvements.

Project Goal

The goal is to develop a practical, reliable business operations platform that reduces manual administrative work, improves order tracking, and helps small businesses manage their operations more efficiently.

This project is also an ongoing learning experience in Python, database design, software architecture, and desktop application development.