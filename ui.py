import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime

import expenses


class ExpenseTrackerApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Expense Tracker")
        self.geometry("1100x700")
        self.minsize(900, 600)

        self.configure(fg_color="#141824")

        self.selected_expense_id = None

        self.setup_styles()
        self.create_layout()
        self.refresh_data()

    # =====================================
    # TABLE STYLE
    # =====================================

    def setup_styles(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#20283A",
            foreground="white",
            fieldbackground="#20283A",
            rowheight=35,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#303B52",
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            borderwidth=0
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "white")]
        )

    # =====================================
    # MAIN LAYOUT
    # =====================================

    def create_layout(self):

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()

        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="#141824",
            corner_radius=0
        )

        self.main_frame.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=20,
            pady=20
        )

        self.main_frame.grid_columnconfigure(0, weight=1)

        self.create_header()
        self.create_dashboard_cards()
        self.create_input_section()
        self.create_search_section()
        self.create_expense_table()
        self.create_footer()

    # =====================================
    # SIDEBAR
    # =====================================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=210,
            corner_radius=0,
            fg_color="#1C2435"
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="EXPENSE\nTRACKER",
            font=("Segoe UI", 23, "bold"),
            text_color="#60A5FA",
            justify="left"
        ).pack(
            padx=20,
            pady=(35, 40),
            anchor="w"
        )

        menu_items = [
            ("Dashboard", self.show_dashboard),
            ("Add Expense", self.focus_title),
            ("Reports", self.show_reports),
            ("Refresh", self.refresh_data)
        ]

        for text, command in menu_items:

            ctk.CTkButton(
                self.sidebar,
                text=text,
                height=42,
                corner_radius=8,
                fg_color="transparent",
                hover_color="#303B52",
                anchor="w",
                font=("Segoe UI", 13),
                command=command
            ).pack(
                fill="x",
                padx=12,
                pady=5
            )

        ctk.CTkLabel(
            self.sidebar,
            text="Personal Finance Manager",
            text_color="#8492A8",
            font=("Segoe UI", 10)
        ).pack(
            side="bottom",
            pady=20
        )

    # =====================================
    # HEADER
    # =====================================

    def create_header(self):

        header = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        header.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header,
            text="Dashboard",
            font=("Segoe UI", 28, "bold"),
            text_color="white"
        ).grid(
            row=0,
            column=0,
            sticky="w"
        )

        ctk.CTkLabel(
            header,
            text=datetime.now().strftime("%B %d, %Y"),
            font=("Segoe UI", 12),
            text_color="#94A3B8"
        ).grid(
            row=0,
            column=1,
            padx=10
        )

    # =====================================
    # DASHBOARD CARDS
    # =====================================

    def create_dashboard_cards(self):

        cards_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        cards_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            pady=(0, 20)
        )

        cards_frame.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        self.total_card = self.create_card(
            cards_frame,
            "Total Expenses",
            "0.00"
        )

        self.total_card.grid(
            row=0,
            column=0,
            padx=(0, 10),
            sticky="ew"
        )

        self.count_card = self.create_card(
            cards_frame,
            "Number of Expenses",
            "0"
        )

        self.count_card.grid(
            row=0,
            column=1,
            padx=10,
            sticky="ew"
        )

        self.month_card = self.create_card(
            cards_frame,
            "This Month",
            "0.00"
        )

        self.month_card.grid(
            row=0,
            column=2,
            padx=(10, 0),
            sticky="ew"
        )

    def create_card(self, parent, title, value):

        card = ctk.CTkFrame(
            parent,
            fg_color="#202B40",
            corner_radius=12,
            height=110
        )

        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 12),
            text_color="#A8B5C9"
        ).pack(
            anchor="w",
            padx=18,
            pady=(18, 5)
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 23, "bold"),
            text_color="#60A5FA"
        )

        value_label.pack(
            anchor="w",
            padx=18
        )

        card.value_label = value_label

        return card

    # =====================================
    # INPUT SECTION
    # =====================================

    def create_input_section(self):

        self.input_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="#1C2435",
            corner_radius=12
        )

        self.input_frame.grid(
            row=2,
            column=0,
            sticky="ew",
            pady=(0, 15)
        )

        self.input_frame.grid_columnconfigure(
            (0, 1, 2),
            weight=1
        )

        ctk.CTkLabel(
            self.input_frame,
            text="Expense Details",
            font=("Segoe UI", 17, "bold"),
            text_color="white"
        ).grid(
            row=0,
            column=0,
            columnspan=3,
            padx=15,
            pady=(15, 10),
            sticky="w"
        )

        self.title_entry = self.create_entry(
            self.input_frame,
            "Expense Title"
        )

        self.title_entry.grid(
            row=1,
            column=0,
            padx=10,
            pady=7,
            sticky="ew"
        )

        self.amount_entry = self.create_entry(
            self.input_frame,
            "Amount"
        )

        self.amount_entry.grid(
            row=1,
            column=1,
            padx=10,
            pady=7,
            sticky="ew"
        )

        self.category_menu = ctk.CTkOptionMenu(
            self.input_frame,
            values=expenses.CATEGORIES,
            fg_color="#303B52",
            button_color="#2563EB",
            button_hover_color="#1D4ED8",
            height=38
        )

        self.category_menu.grid(
            row=1,
            column=2,
            padx=10,
            pady=7,
            sticky="ew"
        )

        self.date_entry = self.create_entry(
            self.input_frame,
            "Date (YYYY-MM-DD)"
        )

        self.date_entry.insert(
            0,
            datetime.now().strftime("%Y-%m-%d")
        )

        self.date_entry.grid(
            row=2,
            column=0,
            padx=10,
            pady=7,
            sticky="ew"
        )

        self.description_entry = self.create_entry(
            self.input_frame,
            "Description (Optional)"
        )

        self.description_entry.grid(
            row=2,
            column=1,
            columnspan=2,
            padx=10,
            pady=7,
            sticky="ew"
        )

        buttons_frame = ctk.CTkFrame(
            self.input_frame,
            fg_color="transparent"
        )

        buttons_frame.grid(
            row=3,
            column=0,
            columnspan=3,
            padx=10,
            pady=(8, 15),
            sticky="ew"
        )

        self.create_action_button(
            buttons_frame,
            "Add Expense",
            self.add_expense,
            "#2563EB"
        ).pack(
            side="left",
            padx=5
        )

        self.create_action_button(
            buttons_frame,
            "Update",
            self.update_expense,
            "#0D9488"
        ).pack(
            side="left",
            padx=5
        )

        self.create_action_button(
            buttons_frame,
            "Delete",
            self.delete_expense,
            "#DC2626"
        ).pack(
            side="left",
            padx=5
        )

        self.create_action_button(
            buttons_frame,
            "Clear",
            self.clear_fields,
            "#475569"
        ).pack(
            side="left",
            padx=5
        )

    def create_entry(self, parent, placeholder):

        return ctk.CTkEntry(
            parent,
            placeholder_text=placeholder,
            height=38,
            corner_radius=7,
            fg_color="#303B52",
            border_color="#3E4C65",
            text_color="white"
        )

    def create_action_button(
        self,
        parent,
        text,
        command,
        color
    ):

        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            height=35,
            width=115,
            corner_radius=7,
            fg_color=color,
            hover_color=color
        )

    # =====================================
    # SEARCH SECTION
    # =====================================

    def create_search_section(self):

        search_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        search_frame.grid(
            row=3,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        search_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Search expenses...",
            height=38,
            fg_color="#202B40",
            border_color="#3E4C65"
        )

        self.search_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0, 10)
        )

        self.search_entry.bind(
            "<Return>",
            lambda event: self.search_expenses()
        )

        ctk.CTkButton(
            search_frame,
            text="Search",
            width=100,
            height=38,
            command=self.search_expenses
        ).grid(
            row=0,
            column=1
        )

        ctk.CTkButton(
            search_frame,
            text="Show All",
            width=100,
            height=38,
            fg_color="#475569",
            command=self.refresh_data
        ).grid(
            row=0,
            column=2,
            padx=(10, 0)
        )

    # =====================================
    # EXPENSE TABLE
    # =====================================

    def create_expense_table(self):

        table_frame = ctk.CTkFrame(
            self.main_frame,
            fg_color="#1C2435",
            corner_radius=12
        )

        table_frame.grid(
            row=4,
            column=0,
            sticky="nsew"
        )

        self.main_frame.grid_rowconfigure(
            4,
            weight=1
        )

        columns = (
            "No.",
            "Title",
            "Amount",
            "Category",
            "Date",
            "Description"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.tree.heading(
                column,
                text=column
            )

        self.tree.column("No.", width=55, anchor="center")
        self.tree.column("Title", width=140)
        self.tree.column("Amount", width=100, anchor="center")
        self.tree.column("Category", width=120, anchor="center")
        self.tree.column("Date", width=110, anchor="center")
        self.tree.column("Description", width=180)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        scrollbar.pack(
            side="right",
            fill="y",
            pady=10
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_expense
        )

    # =====================================
    # FOOTER
    # =====================================

    def create_footer(self):

        ctk.CTkLabel(
            self.main_frame,
            text="Expense Tracker | Personal Finance Management",
            font=("Segoe UI", 10),
            text_color="#8492A8"
        ).grid(
            row=5,
            column=0,
            pady=(12, 0)
        )

    # =====================================
    # ADD EXPENSE
    # =====================================

    def add_expense(self):

        try:

            expenses.create_expense(
                self.title_entry.get(),
                self.amount_entry.get(),
                self.category_menu.get(),
                self.date_entry.get(),
                self.description_entry.get()
            )

            messagebox.showinfo(
                "Success",
                "Expense added successfully!"
            )

            self.clear_fields()
            self.refresh_data()

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # =====================================
    # UPDATE EXPENSE
    # =====================================

    def update_expense(self):

        if self.selected_expense_id is None:

            messagebox.showwarning(
                "Selection Required",
                "Please select an expense first."
            )

            return

        try:

            expenses.edit_expense(
                self.selected_expense_id,
                self.title_entry.get(),
                self.amount_entry.get(),
                self.category_menu.get(),
                self.date_entry.get(),
                self.description_entry.get()
            )

            messagebox.showinfo(
                "Success",
                "Expense updated successfully!"
            )

            self.clear_fields()
            self.refresh_data()

        except ValueError as error:

            messagebox.showerror(
                "Invalid Input",
                str(error)
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # =====================================
    # DELETE EXPENSE
    # =====================================

    def delete_expense(self):

        if self.selected_expense_id is None:

            messagebox.showwarning(
                "Selection Required",
                "Please select an expense first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this expense?"
        )

        if not confirm:
            return

        try:

            expenses.remove_expense(
                self.selected_expense_id
            )

            messagebox.showinfo(
                "Success",
                "Expense deleted successfully!"
            )

            self.clear_fields()
            self.refresh_data()

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # =====================================
    # SELECT EXPENSE
    # =====================================

    def select_expense(self, event):

        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(
            selected[0],
            "values"
        )

        # Get the real database ID from the hidden Treeview item ID
        self.selected_expense_id = int(selected[0])

        self.title_entry.delete(0, "end")
        self.title_entry.insert(0, values[1])

        self.amount_entry.delete(0, "end")
        self.amount_entry.insert(0, values[2])

        self.category_menu.set(values[3])

        self.date_entry.delete(0, "end")
        self.date_entry.insert(0, values[4])

        self.description_entry.delete(0, "end")
        self.description_entry.insert(0, values[5])

    # =====================================
    # CLEAR FIELDS
    # =====================================

    def clear_fields(self):

        self.selected_expense_id = None

        self.title_entry.delete(0, "end")
        self.amount_entry.delete(0, "end")

        self.category_menu.set(
            expenses.CATEGORIES[0]
        )

        self.date_entry.delete(0, "end")

        self.date_entry.insert(
            0,
            datetime.now().strftime("%Y-%m-%d")
        )

        self.description_entry.delete(0, "end")

        for selected in self.tree.selection():

            self.tree.selection_remove(selected)

    # =====================================
    # REFRESH DATA
    # =====================================

    def refresh_data(self):

        self.load_expenses()
        self.update_dashboard()

    def load_expenses(self):

        for item in self.tree.get_children():

            self.tree.delete(item)

        all_expenses = expenses.get_expenses()

        for row_number, expense in enumerate(all_expenses, start=1):

            self.tree.insert(
                "",
                "end",
                iid=str(expense["id"]),
                values=(
                    row_number,
                    expense["title"],
                    f"{expense['amount']:,.2f}",
                    expense["category"],
                    expense["expense_date"],
                    expense["description"]
                )
            )

    # =====================================
    # UPDATE DASHBOARD
    # =====================================

    def update_dashboard(self):

        all_expenses = expenses.get_expenses()

        total = expenses.calculate_total()

        now = datetime.now()

        monthly_total = expenses.monthly_report(
            now.year,
            now.month
        )

        self.total_card.value_label.configure(
            text=f"{total:,.2f}"
        )

        self.count_card.value_label.configure(
            text=str(len(all_expenses))
        )

        self.month_card.value_label.configure(
            text=f"{monthly_total:,.2f}"
        )

    # =====================================
    # SEARCH EXPENSES
    # =====================================

    def search_expenses(self):

        keyword = self.search_entry.get()

        results = expenses.search_expenses(keyword)

        for item in self.tree.get_children():

            self.tree.delete(item)

        for row_number, expense in enumerate(results, start=1):

            self.tree.insert(
                "",
                "end",
                iid=str(expense["id"]),
                values=(
                    row_number,
                    expense["title"],
                    f"{expense['amount']:,.2f}",
                    expense["category"],
                    expense["expense_date"],
                    expense["description"]
                )
            )

    # =====================================
    # SHOW DASHBOARD
    # =====================================

    def show_dashboard(self):

        self.search_entry.delete(0, "end")

        self.refresh_data()

    # =====================================
    # FOCUS TITLE
    # =====================================

    def focus_title(self):

        self.title_entry.focus()

    # =====================================
    # REPORTS
    # =====================================

    def show_reports(self):

        report_window = ctk.CTkToplevel(self)

        report_window.title("Expense Reports")

        report_window.geometry("450x500")

        report_window.configure(
            fg_color="#141824"
        )

        report_window.transient(self)

        ctk.CTkLabel(
            report_window,
            text="Expense Reports",
            font=("Segoe UI", 24, "bold"),
            text_color="#60A5FA"
        ).pack(
            pady=25
        )

        total = expenses.calculate_total()

        ctk.CTkLabel(
            report_window,
            text=f"Total Expenses: {total:,.2f}",
            font=("Segoe UI", 17, "bold")
        ).pack(
            pady=15
        )

        now = datetime.now()

        monthly_total = expenses.monthly_report(
            now.year,
            now.month
        )

        ctk.CTkLabel(
            report_window,
            text=f"This Month: {monthly_total:,.2f}",
            font=("Segoe UI", 16)
        ).pack(
            pady=10
        )

        ctk.CTkLabel(
            report_window,
            text="Expenses by Category",
            font=("Segoe UI", 18, "bold"),
            text_color="#60A5FA"
        ).pack(
            pady=(25, 10)
        )

        category_results = expenses.category_report()

        for item in category_results:

            ctk.CTkLabel(
                report_window,
                text=f"{item['category']}: {item['total']:,.2f}",
                font=("Segoe UI", 14)
            ).pack(
                pady=5
            )

        ctk.CTkButton(
            report_window,
            text="Close",
            command=report_window.destroy
        ).pack(
            pady=25
        )