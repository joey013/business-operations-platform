
import customtkinter as ctk
from tkinter import messagebox

from customers import (
    add_customer,
    search_customer,
    get_customer,
    update_customer,
    delete_customer,
    reactivate_customer
)


COUNTRIES = {
    "Ghana (GH)": "GH",
    "United States (US)": "US",
    "United Kingdom (GB)": "GB",
    "Canada (CA)": "CA",
    "Nigeria (NG)": "NG",
    "South Africa (ZA)": "ZA",
    "Australia (AU)": "AU",
    "Germany (DE)": "DE",
    "France (FR)": "FR",
    "United Arab Emirates (AE)": "AE",
}


class CustomersPage(ctk.CTkFrame):

    def __init__(self, parent, on_change=None):
        super().__init__(parent, fg_color="transparent")

        self.on_change = on_change
        self.selected_customer = None
        self.customer_status = 1

        self.create_layout()
        self.load_customers()

    def create_layout(self):

        heading = ctk.CTkLabel(
            self,
            text="Customers",
            font=("Arial", 30, "bold"),
            text_color="#20242C"
        )
        heading.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            self,
            text="Manage your workshop customers",
            font=("Arial", 14),
            text_color="#777F8C"
        )
        subtitle.pack(anchor="w", pady=(5, 20))

        self.body = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.body.pack(fill="both", expand=True)

        self.body.grid_columnconfigure(0, weight=1)
        self.body.grid_columnconfigure(1, weight=1)
        self.body.grid_rowconfigure(0, weight=1)

        self.create_customer_list()
        self.create_customer_form()

    # -------------------------
    # CUSTOMER LIST
    # -------------------------

    def create_customer_list(self):

        left = ctk.CTkFrame(
            self.body,
            fg_color="#FFFFFF",
            corner_radius=12
        )
        left.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10)
        )

        ctk.CTkLabel(
            left,
            text="Customer Directory",
            font=("Arial", 18, "bold"),
            text_color="#20242C"
        ).pack(anchor="w", padx=18, pady=(18, 12))

        self.search_entry = ctk.CTkEntry(
            left,
            placeholder_text="Search by name or phone",
            height=40
        )
        self.search_entry.pack(fill="x", padx=18, pady=(0, 10))

        self.status_menu = ctk.CTkOptionMenu(
            left,
            values=["Active Customers", "Inactive Customers"],
            command=self.change_customer_view
        )
        self.status_menu.pack(fill="x", padx=18, pady=(0, 10))
        self.status_menu.set("Active Customers")

        search_button = ctk.CTkButton(
            left,
            text="Search",
            height=36,
            command=self.search_customers
        )
        search_button.pack(fill="x", padx=18, pady=(0, 8))

        clear_button = ctk.CTkButton(
            left,
            text="Clear Search",
            height=34,
            fg_color="#E9EDF3",
            text_color="#20242C",
            hover_color="#DCE2EA",
            command=self.clear_search
        )
        clear_button.pack(fill="x", padx=18, pady=(0, 12))

        self.customer_list = ctk.CTkScrollableFrame(
            left,
            fg_color="transparent"
        )
        self.customer_list.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )

    def display_customers(self, customers):

        for widget in self.customer_list.winfo_children():
            widget.destroy()

        if not customers:
            ctk.CTkLabel(
                self.customer_list,
                text="No customers found.",
                text_color="#777F8C"
            ).pack(pady=20)
            return

        for customer in customers:

            card = ctk.CTkButton(
                self.customer_list,
                text=(
                    f'{customer["name"]}\n'
                    f'{customer["phone"]}'
                ),
                anchor="w",
                height=65,
                fg_color="#F7F8FA",
                text_color="#20242C",
                hover_color="#E8EBF0",
                command=lambda cid=customer["id"]:
                    self.select_customer(cid)
            )

            card.pack(fill="x", padx=5, pady=5)

    def load_customers(self):
        self.display_customers([])

    def search_customers(self):

        term = self.search_entry.get().strip()

        if not term:
            self.display_customers([])
            return

        customers = search_customer(
            term,
            self.customer_status
        )

        self.display_customers(customers)

    def change_customer_view(self, selected_view):

        if selected_view == "Active Customers":
            self.customer_status = 1
        else:
            self.customer_status = 0

        self.clear_form()
        self.display_customers([])

    def refresh_search_results(self):

        term = self.search_entry.get().strip()

        if not term:
            self.display_customers([])
            return

        customers = search_customer(
            term,
            self.customer_status
        )

        self.display_customers(customers)

    def clear_search(self):

        self.search_entry.delete(0, "end")
        self.display_customers([])
        self.clear_form()

    # -------------------------
    # CUSTOMER FORM
    # -------------------------

    def create_customer_form(self):

        right = ctk.CTkFrame(
            self.body,
            fg_color="#FFFFFF",
            corner_radius=12
        )
        right.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(10, 0)
        )

        ctk.CTkLabel(
            right,
            text="Customer Details",
            font=("Arial", 18, "bold"),
            text_color="#20242C"
        ).pack(anchor="w", padx=20, pady=(18, 20))

        self.name_entry = ctk.CTkEntry(
            right,
            placeholder_text="Customer's full name",
            height=42
        )
        self.name_entry.pack(fill="x", padx=20, pady=8)

        self.phone_entry = ctk.CTkEntry(
            right,
            placeholder_text="Phone number",
            height=42
        )
        self.phone_entry.pack(fill="x", padx=20, pady=8)

        ctk.CTkLabel(
            right,
            text="Phone number country",
            text_color="#777F8C"
        ).pack(anchor="w", padx=20, pady=(12, 3))

        self.country_menu = ctk.CTkOptionMenu(
            right,
            values=list(COUNTRIES.keys()),
            height=40
        )
        self.country_menu.set("Ghana (GH)")
        self.country_menu.pack(fill="x", padx=20, pady=5)

        self.add_button = ctk.CTkButton(
            right,
            text="Register Customer",
            height=42,
            command=self.register_customer
        )
        self.add_button.pack(fill="x", padx=20, pady=(20, 8))

        self.update_button = ctk.CTkButton(
            right,
            text="Update Phone Number",
            height=42,
            fg_color="#394B64",
            hover_color="#28384E",
            command=self.change_phone
        )
        self.update_button.pack(fill="x", padx=20, pady=8)

        self.deactivate_button = ctk.CTkButton(
            right,
            text="Deactivate Customer",
            height=42,
            fg_color="#B42318",
            hover_color="#8F1D15",
            command=self.deactivate_customer
        )
        self.deactivate_button.pack(fill="x", padx=20, pady=8)

        self.reactivate_button = ctk.CTkButton(
            right,
            text="Reactivate Customer",
            height=42,
            fg_color="#16803C",
            hover_color="#11632F",
            command=self.reactivate_selected_customer
        )
        self.reactivate_button.pack(fill="x", padx=20, pady=8)

        self.clear_button = ctk.CTkButton(
            right,
            text="Clear Form",
            height=38,
            fg_color="#E9EDF3",
            text_color="#20242C",
            hover_color="#DCE2EA",
            command=self.clear_form
        )
        self.clear_button.pack(fill="x", padx=20, pady=(15, 8))

        self.selection_label = ctk.CTkLabel(
            right,
            text="No customer selected",
            text_color="#777F8C"
        )
        self.selection_label.pack(anchor="w", padx=20, pady=15)

        self.clear_form()

    def get_country_code(self):
        return COUNTRIES[self.country_menu.get()]

    # -------------------------
    # REGISTER CUSTOMER
    # -------------------------

    def register_customer(self):

        if self.customer_status == 0:
            messagebox.showwarning(
                "Inactive Customers",
                "Switch to Active Customers to register someone."
            )
            return

        try:
            customer_id = add_customer(
                self.name_entry.get(),
                self.phone_entry.get(),
                self.get_country_code()
            )

            messagebox.showinfo(
                "Success",
                f"Customer registered successfully.\nCustomer ID: {customer_id}"
            )

            self.clear_form()
            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Registration Error", str(error))

    # -------------------------
    # SELECT CUSTOMER
    # -------------------------

    def select_customer(self, customer_id):

        customer = get_customer(customer_id)

        if customer is None:
            messagebox.showerror(
                "Error",
                "Customer could not be found."
            )
            return

        self.selected_customer = customer

        self.name_entry.delete(0, "end")
        self.name_entry.insert(0, customer["name"])

        self.phone_entry.delete(0, "end")
        self.phone_entry.insert(0, customer["phone"])

        self.selection_label.configure(
            text=f'Selected: {customer["name"]}'
        )

        if customer["is_active"] == 1:
            self.update_button.configure(state="normal")
            self.deactivate_button.configure(state="normal")
            self.reactivate_button.configure(state="disabled")
        else:
            self.update_button.configure(state="disabled")
            self.deactivate_button.configure(state="disabled")
            self.reactivate_button.configure(state="normal")

    # -------------------------
    # UPDATE PHONE NUMBER
    # -------------------------

    def change_phone(self):

        if self.selected_customer is None:
            messagebox.showwarning(
                "No Selection",
                "Select a customer first."
            )
            return

        try:
            update_customer(
                self.selected_customer["id"],
                self.phone_entry.get(),
                self.get_country_code()
            )

            messagebox.showinfo(
                "Success",
                "Customer phone number updated."
            )

            self.select_customer(self.selected_customer["id"])
            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Update Error", str(error))

    # -------------------------
    # DEACTIVATE CUSTOMER
    # -------------------------

    def deactivate_customer(self):

        if self.selected_customer is None:
            messagebox.showwarning(
                "No Selection",
                "Select a customer first."
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Deactivation",
            "Are you sure you want to deactivate this customer?"
        )

        if not confirmed:
            return

        try:
            delete_customer(self.selected_customer["id"])

            messagebox.showinfo(
                "Success",
                "Customer deactivated successfully."
            )

            self.clear_form()
            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    # -------------------------
    # REACTIVATE CUSTOMER
    # -------------------------

    def reactivate_selected_customer(self):

        if self.selected_customer is None:
            messagebox.showwarning(
                "No Selection",
                "Select an inactive customer first."
            )
            return

        confirmed = messagebox.askyesno(
            "Confirm Reactivation",
            "Do you want to reactivate this customer?"
        )

        if not confirmed:
            return

        try:
            reactivate_customer(
                self.selected_customer["id"]
            )

            messagebox.showinfo(
                "Success",
                "Customer reactivated successfully."
            )

            self.clear_form()
            self.refresh_search_results()
            self.notify_change()

        except ValueError as error:
            messagebox.showerror("Error", str(error))

    # -------------------------
    # HELPERS
    # -------------------------

    def clear_form(self):

        self.selected_customer = None

        self.name_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")

        self.country_menu.set("Ghana (GH)")

        self.selection_label.configure(
            text="No customer selected"
        )

        self.update_button.configure(state="disabled")
        self.deactivate_button.configure(state="disabled")
        self.reactivate_button.configure(state="disabled")

    def notify_change(self):

        if self.on_change:
            self.on_change()
