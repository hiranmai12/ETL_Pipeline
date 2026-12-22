import tkinter as tk

from tkinter import (
    ttk,
    filedialog,
    messagebox,
    simpledialog
)

import pandas as pd
import os

from data_cleaning import clean_data
from missing_values import handle_missing_values

from quality_report import (
    generate_quality_report,
    export_quality_report
)

from database import (
    connect_database,
    load_to_database
)


class DataCleaningApp:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Automated Data Cleaning & ETL Tool"
        )

        self.root.geometry("850x800")

        self.root.minsize(750, 650)

        self.input_path = tk.StringVar()
        self.output_path = tk.StringVar()

        self.selected_column = tk.StringVar()
        self.missing_method = tk.StringVar(
            value="None"
        )

        self.remove_duplicates = tk.BooleanVar()
        self.remove_blank = tk.BooleanVar()
        self.trim_spaces = tk.BooleanVar()
        self.title_case = tk.BooleanVar()

        self.original_df = None
        self.cleaned_df = None
        self.report = None

        self.engine = None

        self.create_widgets()


    # ---------------- GUI ----------------

    def create_widgets(self):

        main = ttk.Frame(
            self.root,
            padding=15
        )

        main.pack(
            fill="both",
            expand=True
        )

        ttk.Label(
            main,
            text="Automated Data Cleaning Tool",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        # Input file section

        file_frame = ttk.LabelFrame(
            main,
            text="1. Select Raw Excel File",
            padding=10
        )

        file_frame.pack(
            fill="x",
            pady=8
        )

        ttk.Entry(
            file_frame,
            textvariable=self.input_path
        ).pack(
            side="left",
            fill="x",
            expand=True
        )

        ttk.Button(
            file_frame,
            text="Browse",
            command=self.browse_file
        ).pack(side="right", padx=5)


        # Cleaning options

        clean_frame = ttk.LabelFrame(
            main,
            text="2. Cleaning Options",
            padding=10
        )

        clean_frame.pack(
            fill="x",
            pady=8
        )

        options = [
            ("Remove Duplicate Rows",
             self.remove_duplicates),

            ("Remove Blank Rows",
             self.remove_blank),

            ("Trim Leading and Trailing Spaces",
             self.trim_spaces),

            ("Convert Text to Title Case",
             self.title_case)
        ]

        for label, variable in options:

            ttk.Checkbutton(
                clean_frame,
                text=label,
                variable=variable
            ).pack(anchor="w")


        # Missing value section

        missing_frame = ttk.LabelFrame(
            main,
            text="3. Missing Value Handling",
            padding=10
        )

        missing_frame.pack(
            fill="x",
            pady=8
        )

        ttk.Label(
            missing_frame,
            text="Select Column"
        ).grid(row=0, column=0, padx=5)

        self.column_dropdown = ttk.Combobox(
            missing_frame,
            textvariable=self.selected_column,
            state="readonly",
            width=25
        )

        self.column_dropdown.grid(
            row=0,
            column=1,
            padx=5,
            pady=5
        )

        ttk.Label(
            missing_frame,
            text="Method"
        ).grid(row=1, column=0, padx=5)

        methods = [
            "None",
            "Mean",
            "Median",
            "Mode",
            "Zero",
            "Custom",
            "Remove Rows",
            "Forward Fill",
            "Backward Fill"
        ]

        ttk.Combobox(
            missing_frame,
            textvariable=self.missing_method,
            values=methods,
            state="readonly",
            width=25
        ).grid(
            row=1,
            column=1,
            padx=5,
            pady=5
        )


        # Output folder

        output_frame = ttk.LabelFrame(
            main,
            text="4. Select Output Folder",
            padding=10
        )

        output_frame.pack(
            fill="x",
            pady=8
        )

        ttk.Entry(
            output_frame,
            textvariable=self.output_path
        ).pack(
            side="left",
            fill="x",
            expand=True
        )

        ttk.Button(
            output_frame,
            text="Browse",
            command=self.browse_output
        ).pack(side="right", padx=5)


        # Action buttons

        button_frame = ttk.Frame(main)

        button_frame.pack(pady=15)

        ttk.Button(
            button_frame,
            text="Clean Data",
            command=self.process_data
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            button_frame,
            text="Quality Report",
            command=self.show_report
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            button_frame,
            text="Load to PostgreSQL",
            command=self.database_window
        ).grid(row=1, column=0, padx=5, pady=8)

        ttk.Button(
            button_frame,
            text="Reset",
            command=self.reset
        ).grid(row=1, column=1, padx=5, pady=8)


    # ---------------- FILE SELECTION ----------------

    def browse_file(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("Excel Files", "*.xlsx")
            ]
        )

        if not path:
            return

        try:

            df = pd.read_excel(path)

            self.input_path.set(path)

            self.original_df = df
            self.cleaned_df = None
            self.report = None

            self.column_dropdown["values"] = [
                str(col) for col in df.columns
            ]

            # Normalize column names for GUI selection
            self.original_df.columns = (
                self.original_df.columns.astype(str)
            )

            self.selected_column.set("")
            self.missing_method.set("None")

            messagebox.showinfo(
                "File Loaded",
                f"Rows: {len(df)}\n"
                f"Columns: {len(df.columns)}"
            )

        except Exception as e:

            messagebox.showerror(
                "File Error",
                str(e)
            )


    def browse_output(self):

        path = filedialog.askdirectory()

        if path:
            self.output_path.set(path)


    # ---------------- CLEAN DATA ----------------

    def process_data(self):

        if self.original_df is None:

            messagebox.showwarning(
                "Warning",
                "Select an Excel file first."
            )

            return

        if not self.output_path.get():

            messagebox.showwarning(
                "Warning",
                "Select an output folder."
            )

            return

        try:

            self.cleaned_df = None
            self.report = None

            original_df = self.original_df.copy()

            options = {

                "remove_duplicates":
                    self.remove_duplicates.get(),

                "remove_blank":
                    self.remove_blank.get(),

                "trim_spaces":
                    self.trim_spaces.get(),

                "title_case":
                    self.title_case.get()
            }

            # Basic cleaning

            df, stats = clean_data(
                original_df,
                options
            )

            # Missing value handling

            method = self.missing_method.get()
            column = self.selected_column.get()

            if method != "None":

                if not column:

                    raise ValueError(
                        "Select a column for missing value handling."
                    )

                custom_value = None

                if method == "Custom":

                    custom_value = simpledialog.askstring(
                        "Custom Value",
                        "Enter the replacement value:"
                    )

                df, missing_stats = handle_missing_values(
                    df,
                    column,
                    method,
                    custom_value
                )

                stats.update(missing_stats)

            # Generate report

            report = generate_quality_report(
                original_df,
                df,
                stats
            )

            # Save cleaned Excel

            filename = os.path.splitext(
                os.path.basename(
                    self.input_path.get()
                )
            )[0]

            cleaned_path = os.path.join(
                self.output_path.get(),
                filename + "_cleaned.xlsx"
            )

            report_path = os.path.join(
                self.output_path.get(),
                filename + "_quality_report.xlsx"
            )

            if (
                os.path.exists(cleaned_path)
                or os.path.exists(report_path)
            ):

                if not messagebox.askyesno(
                    "Confirm",
                    "Output files already exist. Overwrite them?"
                ):
                    return

            df.to_excel(
                cleaned_path,
                index=False
            )

            export_quality_report(
                report,
                original_df,
                df,
                report_path
            )

            self.cleaned_df = df
            self.report = report

            messagebox.showinfo(
                "Cleaning Successful",

                f"Original Rows: {len(original_df)}\n"
                f"Cleaned Rows: {len(df)}\n"
                f"Rows Removed: {len(original_df) - len(df)}\n\n"

                f"Cleaned File:\n{cleaned_path}\n\n"

                f"Quality Report:\n{report_path}"
            )

        except Exception as e:

            messagebox.showerror(
                "Cleaning Error",
                str(e)
            )


    # ---------------- QUALITY REPORT ----------------

    def show_report(self):

        if self.report is None:

            messagebox.showwarning(
                "Warning",
                "Clean the data first."
            )

            return

        window = tk.Toplevel(self.root)

        window.title("Data Quality Report")
        window.geometry("600x450")

        ttk.Label(
            window,
            text="Data Quality Report",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        tree = ttk.Treeview(
            window,
            columns=("Metric", "Value"),
            show="headings",
            height=15
        )

        tree.heading("Metric", text="Metric")
        tree.heading("Value", text="Value")

        tree.column("Metric", width=300)
        tree.column("Value", width=180)

        for metric, value in self.report.items():

            tree.insert(
                "",
                "end",
                values=(metric, value)
            )

        tree.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        ttk.Button(
            window,
            text="Close",
            command=window.destroy
        ).pack(pady=10)


    # ---------------- DATABASE ----------------

    def database_window(self):

        if self.cleaned_df is None:

            messagebox.showwarning(
                "Warning",
                "Clean the data first."
            )

            return

        window = tk.Toplevel(self.root)

        window.title("PostgreSQL Data Loading")
        window.geometry("450x500")

        frame = ttk.Frame(
            window,
            padding=20
        )

        frame.pack(fill="both", expand=True)

        fields = {}

        defaults = {
            "Host": "localhost",
            "Port": "5432",
            "Database": "data_cleaning_db",
            "Username": "postgres",
            "Password": "",
            "Table Name": "cleaned_data"
        }

        for name, default in defaults.items():

            ttk.Label(
                frame,
                text=name
            ).pack(anchor="w")

            variable = tk.StringVar(value=default)

            entry = ttk.Entry(
                frame,
                textvariable=variable,
                show="*" if name == "Password" else ""
            )

            entry.pack(fill="x", pady=3)

            fields[name] = variable

        ttk.Label(
            frame,
            text="Loading Method"
        ).pack(anchor="w")

        method = tk.StringVar(value="fail")

        ttk.Combobox(
            frame,
            textvariable=method,
            values=["fail", "append", "replace"],
            state="readonly"
        ).pack(fill="x", pady=5)


        def load_data():

            try:

                if method.get() == "replace":

                    if not messagebox.askyesno(
                        "Warning",
                        "Replace the existing table and its data?"
                    ):
                        return

                engine = connect_database(

                    fields["Host"].get(),
                    fields["Port"].get(),
                    fields["Database"].get(),
                    fields["Username"].get(),
                    fields["Password"].get()
                )

                try:

                    count = load_to_database(

                        self.cleaned_df,
                        engine,
                        fields["Table Name"].get(),
                        method.get()
                    )

                finally:
                    engine.dispose()

                messagebox.showinfo(
                    "Success",
                    f"{count} rows loaded successfully."
                )

                window.destroy()

            except Exception as e:

                messagebox.showerror(
                    "Database Error",
                    str(e)
                )

        ttk.Button(
            frame,
            text="Load Data",
            command=load_data
        ).pack(pady=15)


    # ---------------- RESET ----------------

    def reset(self):

        self.input_path.set("")
        self.output_path.set("")

        self.selected_column.set("")
        self.missing_method.set("None")

        self.remove_duplicates.set(False)
        self.remove_blank.set(False)
        self.trim_spaces.set(False)
        self.title_case.set(False)

        self.column_dropdown["values"] = []

        self.original_df = None
        self.cleaned_df = None
        self.report = None

        messagebox.showinfo(
            "Reset",
            "Application reset successfully."
        )