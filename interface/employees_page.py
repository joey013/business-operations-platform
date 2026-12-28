
import customtkinter as ctk
from tkinter import messagebox

from employees import (
    add_employee,
    list_employees,
    search_employee,
    get_employee,
    update_employee,
    deactivate_employee,
    reactivate_employee
)


class EmployeesPage(ctk.CTkFrame):

    def __init__(self, parent, on_change=None):
        super().__init__(parent, fg_color="transparent")

        self.on_change = on_change
        self.selected_employee = None
        self.employee_status = 1

        self.create_layout()
        self.load_employees()

    def create_layout(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        heading = ctk.CTkFrame(self, fg_color="transparent")
        heading.grid(row=0, column=0, sticky="ew", padx=25, pady=(20, 15))

        ctk.CTkLabel(
            heading,
            text="Employees",
            font=("Arial", 26, "bold"),
            text_color="#111111"
        ).pack(anchor="w")

        ctk.CTkLabel(
            heading,
            text="Manage your workshop team.",
            font=("Arial", 13),
            text_color="#777777"
        ).pack(anchor="w", pady=(4, 0))

        content = ctk.CTkFrame(self, fg_color="transparent")
        content.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=25,
            pady=(0, 20)
        )

        content.grid_columnconfigure(0, weight=3)
        content.grid_columnconfigure(1, weight=2)
        content.grid_rowconfigure(0, weight=1)

        self.create_employee_list(content)
        self.create_employee_form(content)

    def create_employee_list(self, parent):
        panel = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#EAEAEA"
        )
        panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10)
        )

        panel.grid_columnconfigure(0, weight=1)
        panel.grid_rowconfigure(3, weight=1)

        ctk.CTkLabel(
            panel,
            text="Employee Directory",
            font=("Arial", 17, "bold"),
            text_color="#111111"
        ).grid(row=0, column=0, sticky="w", padx=18, pady=(18, 12))

        search_frame = ctk.CTkFrame(panel, fg_color="transparent")
        search_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=18,
            pady=(0, 10)
        )

        search_frame.grid_columnconfigure(0, weight=1)

        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Search name, phone or role...",
            height=38
        )
        self.search_entry.grid(row=0, column=0, sticky="ew", padx=(0, 8))
        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_employees()
        )

        ctk.CTkButton(
            search_frame,
            text="Search",
            width=75,
            height=38,
            fg_color="#111111",
            hover_color="#333333",
            command=self.search_employees
        ).grid(row=0, column=1)

        filter_frame = ctk.CTkFrame(panel, fg_color="transparent")
        filter_frame.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=18,
            pady=(0, 12)
        )

        self.status_menu = ctk.CTkOptionMenu(
            filter_frame,
            values=["Active Employees", "Inactive Employees"],
            command=self.change_employee_view,
            width=170,
            height=32,
            fg_color="#F0F0F0",
            button_color="#E0E0E0",
            button_hover_color="#D0D0D0",
            text_color="#111111"
        )
        self.status_menu.pack(side="left")

        ctk.CTkButton(
            filter_frame,
            text="Clear Search",
            width=100,
            height=32,
            fg_color="transparent",
            hover_color="#F0F0F0",
            text_color="#555555",
            border_width=1,
            border_color="#DDDDDD",
            command=self.clear_search
        ).pack(side="right")

        self.employee_list_frame = ctk.CTkScrollableFrame(
            panel,
            fg_color="transparent"
        )
        self.employee_list_frame.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=12,
            pady=(0, 12)
        )

        self.employee_list_frame.grid_columnconfigure(0, weight=1)

    def create_employee_form(self, parent):
        panel = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            corner_radius=12,
            border_width=1,
            border_color="#EAEAEA"
        )
        panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(10, 0)
        )

        panel.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            panel,
            text="Employee Details",
            font=("Arial", 17, "bold"),
            text_color="#111111"
        ).grid(row=0, column=0, sticky="w", padx=20, pady=(20, 5))

        self.employee_id_label = ctk.CTkLabel(
            panel,
            text="No employee selected",
            font=("Arial", 11),
            text_color="#888888"
        )
        self.employee_id_label.grid(
            row=1,
            column=0,
            sticky="w",
            padx=20,
            pady=(0, 20)
        )

        ctk.CTkLabel(
            panel,
            text="Full Name",
            font=("Arial", 12, "bold"),
            text_color="#333333"
        ).grid(row=2, column=0, sticky="w", padx=20, pady=(0, 6))

        self.name_entry = ctk.CTkEntry(
            panel,
            placeholder_text="Employee name",
            height=38
        )
        self.name_entry.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 15)
        )

        ctk.CTkLabel(
            panel,
            text="Phone Number",
            font=("Arial", 12, "bold"),
            text_color="#333333"
        ).grid(row=4, column=0, sticky="w", padx=20, pady=(0, 6))

        self.phone_entry = ctk.CTkEntry(
            panel,
            placeholder_text="Phone number",
            height=38
        )
        self.phone_entry.grid(
            row=5,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 15)
        )

        ctk.CTkLabel(
            panel,
            text="Role",
            font=("Arial", 12, "bold"),
            text_color="#333333"
        ).grid(row=6, column=0, sticky="w", padx=20, pady=(0, 6))

        self.role_entry = ctk.CTkEntry(
            panel,
            placeholder_text="e.g. Tailor, Beader, Designer",
            height=38
        )
        self.role_entry.grid(
            row=7,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 20)
        )

        self.register_button = ctk.CTkButton(
            panel,
            text="Register Employee",
            height=40,
            fg_color="#111111",
            hover_color="#333333",
            command=self.register_employee
        )
        self.register_button.grid(
            row=8,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 10)
        )

        self.update_button = ctk.CTkButton(
            panel,
            text="Update Details",
            height=38,
            fg_color="#444444",
            hover_color="#333333",
            command=self.update_selected_employee,
            state="disabled"
        )
        self.update_button.grid(
            row=9,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 10)
        )

        self.deactivate_button = ctk.CTkButton(
            panel,
            text="Deactivate Employee",
            height=38,
            fg_color="#B3261E",
            hover_color="#8F1D17",
            command=self.deactivate_selected_employee,
            state="disabled"
        )
        self.deactivate_button.grid(
            row=10,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 10)
        )

        self.reactivate_button = ctk.CTkButton(
            panel,
            text="Reactivate Employee",
            height=38,
            fg_color="#287A45",
            hover_color="#1E6036",
            command=self.reactivate_selected_employee,
            state="disabled"
        )
        self.reactivate_button.grid(
            row=11,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 10)
        )

        ctk.CTkButton(
            panel,
            text="Clear Form",
            height=35,
            fg_color="transparent",
            hover_color="#F0F0F0",
            text_color="#555555",
            border_width=1,
            border_color="#DDDDDD",
            command=self.clear_form
        ).grid(
            row=12,
            column=0,
            sticky="ew",
            padx=20,
            pady=(0, 20)
        )

    def load_employees(self):
        self.display_employees([])

    def display_employees(self, employees):
        for widget in self.employee_list_frame.winfo_children():
            widget.destroy()

        if not employees:
            ctk.CTkLabel(
                self.employee_list_frame,
                text="No employees found. Search to get started.",
                text_color="#888888",
                font=("Arial", 13)
            ).pack(pady=30)
            return

        for employee in employees:
            card = ctk.CTkFrame(
                self.employee_list_frame,
                fg_color="#F8F8F8",
                corner_radius=8
            )
            card.pack(fill="x", padx=5, pady=5)

            ctk.CTkLabel(
                card,
                text=employee["name"],
                font=("Arial", 14, "bold"),
                text_color="#111111"
            ).pack(anchor="w", padx=12, pady=(10, 2))

            ctk.CTkLabel(
                card,
                text=f'{employee["role"]}  •  {employee["phone"]}',
                font=("Arial", 11),
                text_color="#777777"
            ).pack(anchor="w", padx=12, pady=(0, 10))

            ctk.CTkButton(
                card,
                text="Select",
                width=65,
                height=27,
                fg_color="#222222",
                hover_color="#444444",
                command=lambda eid=employee["id"]: self.select_employee(eid)
            ).pack(anchor="e", padx=10, pady=(0, 8))

    def search_employees(self):
        term = self.search_entry.get().strip()

        if not term:
            self.display_employees([])
            return

        employees = search_employee(term, self.employee_status)
        self.display_employees(employees)

    def change_employee_view(self, choice):
        self.employee_status = (
            1 if choice == "Active Employees" else 0
        )

        self.clear_form()
        self.display_employees([])

    def clear_search(self):
        self.search_entry.delete(0, "end")
        self.display_employees([])
        self.clear_form()

    def select_employee(self, employee_id):
        employee = get_employee(employee_id)

        if employee is None:
            messagebox.showerror("Error", "Employee not found.")
            return

        self.selected_employee = employee_id

        self.name_entry.delete(0, "end")
        self.name_entry.insert(0, employee["name"])

        self.phone_entry.delete(0, "end")
        self.phone_entry.insert(0, employee["phone"])

        self.role_entry.delete(0, "end")
        self.role_entry.insert(0, employee["role"])

        self.employee_id_label.configure(
            text=f'Employee ID: {employee["id"]}'
        )

        self.register_button.configure(state="disabled")
        self.update_button.configure(state="normal")

        if employee["is_active"] == 1:
            self.deactivate_button.configure(state="normal")
            self.reactivate_button.configure(state="disabled")
        else:
            self.deactivate_button.configure(state="disabled")
            self.reactivate_button.configure(state="normal")

        self.name_entry.configure(state="disabled")

    def register_employee(self):
        if self.employee_status == 0:
            messagebox.showwarning(
                "Inactive Employees",
                "Switch to Active Employees to register a new employee."
            )
            return

        name = self.name_entry.get()
        phone = self.phone_entry.get()
        role = self.role_entry.get()

        try:
            employee_id = add_employee(name, phone, role)

            messagebox.showinfo(
                "Success",
                f"Employee registered successfully. ID: {employee_id}"
            )

            self.clear_form()
            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Registration Error", str(error))

    def update_selected_employee(self):
        if self.selected_employee is None:
            return

        try:
            update_employee(
                self.selected_employee,
                self.phone_entry.get(),
                self.role_entry.get()
            )

            messagebox.showinfo(
                "Success",
                "Employee details updated successfully."
            )

            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Update Error", str(error))

    def deactivate_selected_employee(self):
        if self.selected_employee is None:
            return

        confirm = messagebox.askyesno(
            "Confirm Deactivation",
            "Are you sure you want to deactivate this employee?"
        )

        if not confirm:
            return

        try:
            deactivate_employee(self.selected_employee)

            messagebox.showinfo(
                "Success",
                "Employee deactivated successfully."
            )

            self.clear_form()
            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def reactivate_selected_employee(self):
        if self.selected_employee is None:
            return

        try:
            reactivate_employee(self.selected_employee)

            messagebox.showinfo(
                "Success",
                "Employee reactivated successfully."
            )

            self.clear_form()
            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def refresh_search_results(self):
        term = self.search_entry.get().strip()

        if not term:
            self.display_employees([])
            return

        employees = search_employee(term, self.employee_status)
        self.display_employees(employees)

    def clear_form(self):
        self.selected_employee = None

        self.name_entry.configure(state="normal")

        self.name_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")
        self.role_entry.delete(0, "end")

        self.employee_id_label.configure(
            text="No employee selected"
        )

        self.register_button.configure(state="normal")
        self.update_button.configure(state="disabled")
        self.deactivate_button.configure(state="disabled")
        self.reactivate_button.configure(state="disabled")

    def notify_change(self):
        if self.on_change:
            self.on_change()
