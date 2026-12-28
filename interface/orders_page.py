
import customtkinter as ctk
from tkinter import messagebox

from customers import search_customer
from orders import create_order_with_dresses



class OrdersPage(ctk.CTkFrame):

    def __init__(self, parent, on_change=None):
        super().__init__(parent, fg_color="transparent")

        self.on_change = on_change
        self.selected_customer = None
        self.dress_rows = []

        self.create_layout()
        self.add_dress_row()

    def create_layout(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Page heading
        heading = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        heading.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=25,
            pady=(20, 15)
        )

        ctk.CTkLabel(
            heading,
            text="Orders",
            font=("Arial", 26, "bold"),
            text_color="#111111"
        ).pack(anchor="w")

        ctk.CTkLabel(
            heading,
            text="Create and manage customer orders.",
            font=("Arial", 13),
            text_color="#777777"
        ).pack(anchor="w", pady=(4, 0))

        # Main content
        content = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        content.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=25,
            pady=(0, 20)
        )

        content.grid_columnconfigure(0, weight=1)
        content.grid_columnconfigure(1, weight=2)
        content.grid_rowconfigure(0, weight=1)

        self.create_customer_section(content)
        self.create_order_section(content)

    def create_customer_section(self, parent):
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
            text="Select Customer",
            font=("Arial", 17, "bold"),
            text_color="#111111"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=18,
            pady=(18, 12)
        )

        self.customer_search_entry = ctk.CTkEntry(
            panel,
            placeholder_text="Search name or phone...",
            height=38
        )
        self.customer_search_entry.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=18,
            pady=(0, 8)
        )

        self.customer_search_entry.bind(
            "<Return>",
            lambda event: self.search_customers()
        )

        ctk.CTkButton(
            panel,
            text="Search Customers",
            height=36,
            fg_color="#111111",
            hover_color="#333333",
            command=self.search_customers
        ).grid(
            row=2,
            column=0,
            sticky="ew",
            padx=18,
            pady=(0, 12)
        )

        self.customer_results = ctk.CTkScrollableFrame(
            panel,
            fg_color="transparent"
        )
        self.customer_results.grid(
            row=3,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(0, 10)
        )

        self.customer_results.grid_columnconfigure(0, weight=1)

        # Selected customer display
        self.selected_customer_label = ctk.CTkLabel(
            panel,
            text="No customer selected",
            font=("Arial", 12),
            text_color="#888888",
            wraplength=220
        )
        self.selected_customer_label.grid(
            row=4,
            column=0,
            sticky="ew",
            padx=18,
            pady=(5, 18)
        )

    def create_order_section(self, parent):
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
        panel.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(
            panel,
            text="New Order",
            font=("Arial", 17, "bold"),
            text_color="#111111"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=20,
            pady=(18, 5)
        )

        ctk.CTkLabel(
            panel,
            text="Add each dress and its individual collection date.",
            font=("Arial", 12),
            text_color="#777777"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=20,
            pady=(0, 12)
        )

        self.dresses_container = ctk.CTkScrollableFrame(
            panel,
            fg_color="transparent"
        )
        self.dresses_container.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=12,
            pady=(0, 10)
        )

        self.dresses_container.grid_columnconfigure(0, weight=1)

        bottom_frame = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )
        bottom_frame.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=20,
            pady=(5, 18)
        )

        bottom_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkButton(
            bottom_frame,
            text="+ Add Another Dress",
            height=38,
            fg_color="#EEEEEE",
            hover_color="#DDDDDD",
            text_color="#222222",
            command=self.add_dress_row
        ).grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        ctk.CTkButton(
            bottom_frame,
            text="Save Order",
            height=43,
            fg_color="#111111",
            hover_color="#333333",
            command=self.save_order
        ).grid(
            row=1,
            column=0,
            sticky="ew"
        )

    def search_customers(self):
        search_term = self.customer_search_entry.get().strip()

        if not search_term:
            messagebox.showwarning(
                "Search Required",
                "Enter a customer name or phone number."
            )
            return

        try:
            customers = search_customer(search_term, 1)
            self.display_customers(customers)

        except Exception as error:
            messagebox.showerror(
                "Search Error",
                str(error)
            )

    def display_customers(self, customers):
        for widget in self.customer_results.winfo_children():
            widget.destroy()

        if not customers:
            ctk.CTkLabel(
                self.customer_results,
                text="No active customers found.",
                text_color="#888888"
            ).pack(pady=20)
            return

        for customer in customers:
            card = ctk.CTkFrame(
                self.customer_results,
                fg_color="#F7F7F7",
                corner_radius=8
            )
            card.pack(
                fill="x",
                padx=5,
                pady=5
            )

            ctk.CTkLabel(
                card,
                text=customer["name"],
                font=("Arial", 13, "bold"),
                text_color="#111111"
            ).pack(
                anchor="w",
                padx=10,
                pady=(9, 2)
            )

            ctk.CTkLabel(
                card,
                text=customer["phone"],
                font=("Arial", 11),
                text_color="#777777"
            ).pack(
                anchor="w",
                padx=10,
                pady=(0, 7)
            )

            ctk.CTkButton(
                card,
                text="Select",
                width=65,
                height=28,
                fg_color="#222222",
                hover_color="#444444",
                command=lambda c=customer: self.select_customer(c)
            ).pack(
                anchor="e",
                padx=10,
                pady=(0, 9)
            )

    def select_customer(self, customer):
        self.selected_customer = customer

        self.selected_customer_label.configure(
            text=(
                f'Selected: {customer["name"]}\n'
                f'{customer["phone"]}'
            ),
            text_color="#287A45"
        )

    def add_dress_row(self):
        row_number = len(self.dress_rows) + 1

        card = ctk.CTkFrame(
            self.dresses_container,
            fg_color="#F7F7F7",
            corner_radius=9
        )
        card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        card.grid_columnconfigure(0, weight=1)

        title = ctk.CTkLabel(
            card,
            text=f"Dress {row_number}",
            font=("Arial", 13, "bold"),
            text_color="#222222"
        )
        title.grid(
            row=0,
            column=0,
            sticky="w",
            padx=12,
            pady=(10, 6)
        )

        description_entry = ctk.CTkEntry(
            card,
            placeholder_text="Dress description",
            height=36
        )
        description_entry.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=12,
            pady=(0, 8)
        )

        deadline_entry = ctk.CTkEntry(
            card,
            placeholder_text="Collection date (YYYY-MM-DD)",
            height=36
        )
        deadline_entry.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=12,
            pady=(0, 8)
        )

        row_data = {
            "frame": card,
            "title": title,
            "description": description_entry,
            "deadline": deadline_entry
        }

        self.dress_rows.append(row_data)

        remove_button = ctk.CTkButton(
            card,
            text="Remove Dress",
            width=110,
            height=28,
            fg_color="#FCE8E6",
            hover_color="#F5D0CC",
            text_color="#B3261E",
            command=lambda r=row_data: self.remove_dress_row(r)
        )
        remove_button.grid(
            row=3,
            column=0,
            sticky="e",
            padx=12,
            pady=(0, 10)
        )

        self.update_dress_numbers()

    def remove_dress_row(self, row_data):
        if len(self.dress_rows) <= 1:
            messagebox.showwarning(
                "Cannot Remove",
                "An order must contain at least one dress."
            )
            return

        row_data["frame"].destroy()
        self.dress_rows.remove(row_data)

        self.update_dress_numbers()

    def update_dress_numbers(self):
        for index, row in enumerate(self.dress_rows, start=1):
            row["title"].configure(
                text=f"Dress {index}"
            )

    def save_order(self):
        if self.selected_customer is None:
            messagebox.showwarning(
                "Customer Required",
                "Please search for and select a customer first."
            )
            return

        dresses = []

        for index, row in enumerate(self.dress_rows, start=1):
            description = row["description"].get().strip()
            deadline = row["deadline"].get().strip()

            if not description or not deadline:
                messagebox.showwarning(
                    "Incomplete Dress",
                    f"Please complete the description and collection "
                    f"date for Dress {index}."
                )
                return

            dresses.append({
                "description": description,
                "deadline": deadline
            })

        try:
            order_id = create_order_with_dresses(
                self.selected_customer["id"],
                dresses
            )

            messagebox.showinfo(
                "Order Created",
                f"Order #{order_id} was created successfully!"
            )

            self.clear_order_form()

            if self.on_change:
                self.on_change()

        except ValueError as error:
            messagebox.showerror(
                "Order Error",
                str(error)
            )

        except Exception as error:
            messagebox.showerror(
                "Unexpected Error",
                str(error)
            )

    def clear_order_form(self):
        self.selected_customer = None

        self.selected_customer_label.configure(
            text="No customer selected",
            text_color="#888888"
        )

        self.customer_search_entry.delete(0, "end")

        for widget in self.customer_results.winfo_children():
            widget.destroy()

        for row in self.dress_rows:
            row["frame"].destroy()

        self.dress_rows.clear()
        self.add_dress_row()
