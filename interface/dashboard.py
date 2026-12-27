
import customtkinter as ctk

from database import get_dashboard_stats
from orders import get_upcoming_deadlines


class Dashboard:

    def __init__(self, root):
        self.root = root

        self.root.title("Workshop Management System")
        self.root.geometry("1200x750")
        self.root.minsize(900, 600)

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.root.configure(fg_color="#F7F8FA")

        self.create_sidebar()
        self.create_main_area()

        # Start automatic dashboard refresh
        self.root.after(30000, self.auto_refresh)

    # -------------------------
    # SIDEBAR
    # -------------------------

    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(
            self.root,
            width=220,
            corner_radius=0,
            fg_color="#FFFFFF"
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        title = ctk.CTkLabel(
            self.sidebar,
            text="WORKSHOP",
            font=("Arial", 22, "bold"),
            text_color="#20242C"
        )

        title.pack(pady=(35, 40))

        pages = [
            "Dashboard",
            "Customers",
            "Employees",
            "Orders"
        ]

        for page in pages:
            button = ctk.CTkButton(
                self.sidebar,
                text=page,
                height=42,
                corner_radius=8,
                fg_color=(
                    "#F0F2F5"
                    if page == "Dashboard"
                    else "transparent"
                ),
                text_color="#20242C",
                hover_color="#E8EBF0",
                anchor="w"
            )

            button.pack(
                fill="x",
                padx=15,
                pady=5
            )

    # -------------------------
    # MAIN DASHBOARD
    # -------------------------

    def create_main_area(self):
        self.main_area = ctk.CTkFrame(
            self.root,
            fg_color="transparent"
        )

        self.main_area.pack(
            side="left",
            fill="both",
            expand=True,
            padx=35,
            pady=30
        )

        heading = ctk.CTkLabel(
            self.main_area,
            text="Dashboard",
            font=("Arial", 30, "bold"),
            text_color="#20242C"
        )

        heading.pack(anchor="w")

        subtitle = ctk.CTkLabel(
            self.main_area,
            text="Overview of your workshop operations",
            font=("Arial", 14),
            text_color="#777F8C"
        )

        subtitle.pack(
            anchor="w",
            pady=(5, 25)
        )

        self.create_statistics()
        self.create_deadline_section()

    # -------------------------
    # STATISTICS CARDS
    # -------------------------

    def create_statistics(self):
        stats = get_dashboard_stats()

        self.stats_frame = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        self.stats_frame.pack(
            fill="x",
            pady=(15, 20)
        )

        for column in range(4):
            self.stats_frame.grid_columnconfigure(
                column,
                weight=1
            )

        self.stat_labels = {}

        cards = [
            ("Active Customers", "active_customers"),
            ("Employees", "total_employees"),
            ("Active Orders", "active_orders"),
            ("Pending Dresses", "pending_dresses")
        ]

        for column, (title, key) in enumerate(cards):

            card = ctk.CTkFrame(
                self.stats_frame,
                fg_color="#FFFFFF",
                corner_radius=12,
                border_width=1,
                border_color="#E8EAF0"
            )

            card.grid(
                row=0,
                column=column,
                padx=8,
                pady=8,
                sticky="nsew"
            )

            label = ctk.CTkLabel(
                card,
                text=title,
                font=("Arial", 13),
                text_color="#777F8C"
            )

            label.pack(
                anchor="w",
                padx=18,
                pady=(18, 8)
            )

            number = ctk.CTkLabel(
                card,
                text=str(stats[key]),
                font=("Arial", 28, "bold"),
                text_color="#20242C"
            )

            number.pack(
                anchor="w",
                padx=18,
                pady=(0, 18)
            )

            self.stat_labels[key] = number

    # -------------------------
    # DEADLINE COLOURS
    # -------------------------

    def get_deadline_color(self, days_left):

        if days_left < 0:
            return "#7F1D1D"

        elif days_left == 0:
            return "#B42318"

        elif days_left == 1:
            return "#DC5555"

        elif days_left <= 3:
            return "#F29A9A"

        elif days_left <= 5:
            return "#F9CACA"

        else:
            return "#FDECEC"

    # -------------------------
    # DEADLINE SECTION
    # -------------------------

    def create_deadline_section(self):

        heading = ctk.CTkLabel(
            self.main_area,
            text="Upcoming Deadlines",
            font=("Arial", 21, "bold"),
            text_color="#20242C"
        )

        heading.pack(
            anchor="w",
            pady=(15, 12)
        )

        self.deadline_frame = ctk.CTkScrollableFrame(
            self.main_area,
            fg_color="#FFFFFF",
            corner_radius=12,
            height=350
        )

        self.deadline_frame.pack(
            fill="both",
            expand=True
        )

        self.refresh_deadlines()

    def refresh_deadlines(self):

        for widget in self.deadline_frame.winfo_children():
            widget.destroy()

        dresses = get_upcoming_deadlines()

        if not dresses:

            empty_label = ctk.CTkLabel(
                self.deadline_frame,
                text="No upcoming or overdue dresses.",
                text_color="#777F8C",
                font=("Arial", 14)
            )

            empty_label.pack(pady=30)

            return

        for dress in dresses:

            color = self.get_deadline_color(
                dress["days_left"]
            )

            card = ctk.CTkFrame(
                self.deadline_frame,
                fg_color="#F7F8FA",
                corner_radius=10
            )

            card.pack(
                fill="x",
                padx=10,
                pady=7
            )

            indicator = ctk.CTkFrame(
                card,
                width=7,
                fg_color=color,
                corner_radius=5
            )

            indicator.pack(
                side="left",
                fill="y",
                padx=(0, 12)
            )

            details = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            details.pack(
                side="left",
                fill="both",
                expand=True,
                padx=8,
                pady=12
            )

            customer = ctk.CTkLabel(
                details,
                text=dress["customer_name"],
                font=("Arial", 15, "bold"),
                text_color="#20242C"
            )

            customer.pack(anchor="w")

            description = ctk.CTkLabel(
                details,
                text=dress["description"],
                font=("Arial", 13),
                text_color="#555D69"
            )

            description.pack(
                anchor="w",
                pady=(3, 0)
            )

            deadline = ctk.CTkLabel(
                card,
                text=dress["deadline_label"],
                font=("Arial", 12, "bold"),
                text_color=color
            )

            deadline.pack(
                side="right",
                padx=15
            )

    # -------------------------
    # AUTOMATIC REFRESH
    # -------------------------

    def refresh_dashboard(self):

        stats = get_dashboard_stats()

        for key, label in self.stat_labels.items():
            label.configure(
                text=str(stats[key])
            )

        self.refresh_deadlines()

    def auto_refresh(self):

        self.refresh_dashboard()

        self.root.after(
            30000,
            self.auto_refresh
        )


def run_dashboard():

    root = ctk.CTk()

    Dashboard(root)

    root.mainloop()
