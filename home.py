
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os


class DataCleaningApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Automated Data Cleaning Tool")
        self.root.geometry("750x650")
        self.root.configure(bg="#F4F6F9")
        self.root.resizable(True, True)

        self.input_file = ""
        self.output_folder = ""

        # Cleaning options
        self.remove_duplicates = tk.BooleanVar()
        self.remove_blank_rows = tk.BooleanVar()
        self.trim_spaces = tk.BooleanVar()
        self.title_case = tk.BooleanVar()

        self.create_gui()

    def create_gui(self):

        # Main heading
        heading = tk.Label(
            self.root,
            text="Automated Data Cleaning Tool",
            font=("Arial", 22, "bold"),
            bg="#F4F6F9",
            fg="#243B53"
        )
        heading.pack(pady=20)

        subtitle = tk.Label(
            self.root,
            text="Clean Excel datasets with automated operations",
            font=("Arial", 11),
            bg="#F4F6F9",
            fg="#627D98"
        )
        subtitle.pack(pady=5)

        # Input file section
        input_frame = tk.LabelFrame(
            self.root,
            text=" 1. Select Input Excel File ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=15,
            pady=15
        )
        input_frame.pack(fill="x", padx=30, pady=12)

        self.input_label = tk.Label(
            input_frame,
            text="No file selected",
            bg="white",
            fg="gray",
            anchor="w",
            wraplength=480
        )
        self.input_label.pack(side="left", fill="x", expand=True)

        ttk.Button(
            input_frame,
            text="Browse File",
            command=self.browse_file
        ).pack(side="right", padx=5)

        # Cleaning options
        cleaning_frame = tk.LabelFrame(
            self.root,
            text=" 2. Select Data Cleaning Operations ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=20,
            pady=15
        )
        cleaning_frame.pack(fill="x", padx=30, pady=12)

        options = [
            ("Remove duplicate rows", self.remove_duplicates),
            ("Remove completely blank rows", self.remove_blank_rows),
            ("Remove leading and trailing spaces", self.trim_spaces),
            ("Convert text to Title Case", self.title_case)
        ]

        for text, variable in options:
            tk.Checkbutton(
                cleaning_frame,
                text=text,
                variable=variable,
                font=("Arial", 11),
                bg="white",
                activebackground="white",
                anchor="w"
            ).pack(fill="x", pady=6)

        # Output folder section
        output_frame = tk.LabelFrame(
            self.root,
            text=" 3. Select Output Folder ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=15,
            pady=15
        )
        output_frame.pack(fill="x", padx=30, pady=12)

        self.output_label = tk.Label(
            output_frame,
            text="No output folder selected",
            bg="white",
            fg="gray",
            anchor="w",
            wraplength=480
        )
        self.output_label.pack(side="left", fill="x", expand=True)

        ttk.Button(
            output_frame,
            text="Browse Folder",
            command=self.browse_folder
        ).pack(side="right", padx=5)

        # Action buttons
        button_frame = tk.Frame(
            self.root,
            bg="#F4F6F9"
        )
        button_frame.pack(pady=25)

        ttk.Button(
            button_frame,
            text="Clean Data",
            command=self.clean_data
        ).grid(row=0, column=0, padx=10)

        ttk.Button(
            button_frame,
            text="Reset Paths",
            command=self.reset_paths
        ).grid(row=0, column=1, padx=10)

        ttk.Button(
            button_frame,
            text="Reset Checkboxes",
            command=self.reset_checkboxes
        ).grid(row=0, column=2, padx=10)

        # Status section
        self.status_label = tk.Label(
            self.root,
            text="Ready to clean your dataset",
            font=("Arial", 10),
            bg="#F4F6F9",
            fg="#243B53"
        )
        self.status_label.pack(pady=10)

    # Select input file
    def browse_file(self):

        file_path = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[
                ("Excel Files", "*.xlsx *.xls"),
                ("All Files", "*.*")
            ]
        )

        if file_path:
            self.input_file = file_path
            self.input_label.config(
                text=os.path.basename(file_path),
                fg="#243B53"
            )

    # Select output folder
    def browse_folder(self):

        folder_path = filedialog.askdirectory(
            title="Select Output Folder"
        )

        if folder_path:
            self.output_folder = folder_path
            self.output_label.config(
                text=folder_path,
                fg="#243B53"
            )

    # Clean selected dataset
    def clean_data(self):

        if not self.input_file:
            messagebox.showwarning(
                "Missing Input",
                "Please select an Excel file."
            )
            return

        if not self.output_folder:
            messagebox.showwarning(
                "Missing Output",
                "Please select an output folder."
            )
            return

        selected_options = [
            self.remove_duplicates.get(),
            self.remove_blank_rows.get(),
            self.trim_spaces.get(),
            self.title_case.get()
        ]

        if not any(selected_options):
            messagebox.showwarning(
                "No Operations Selected",
                "Please select at least one cleaning operation."
            )
            return

        try:
            self.status_label.config(text="Cleaning dataset...")
            self.root.update_idletasks()

            # Read Excel file
            df = pd.read_excel(self.input_file)

            original_rows = len(df)

            # 1. Remove duplicate rows
            if self.remove_duplicates.get():
                df = df.drop_duplicates()

            # 2. Remove completely blank rows
            if self.remove_blank_rows.get():
                df = df.dropna(how="all")

            # 3. Remove leading and trailing spaces
            if self.trim_spaces.get():
                text_columns = df.select_dtypes(
                    include=["object", "string"]
                ).columns

                for col in text_columns:
                    df[col] = df[col].apply(
                        lambda x: x.strip()
                        if isinstance(x, str) else x
                    )

            # 4. Convert text to Title Case
            if self.title_case.get():
                text_columns = df.select_dtypes(
                    include=["object", "string"]
                ).columns

                for col in text_columns:
                    df[col] = df[col].apply(
                        lambda x: x.title()
                        if isinstance(x, str) else x
                    )

            # Generate output filename
            original_name = os.path.splitext(
                os.path.basename(self.input_file)
            )[0]

            output_file = os.path.join(
                self.output_folder,
                original_name + "_cleaned.xlsx"
            )

            # Export cleaned dataset
            df.to_excel(output_file, index=False)

            cleaned_rows = len(df)
            removed_rows = original_rows - cleaned_rows

            self.status_label.config(
                text="Data cleaning completed successfully!",
                fg="green"
            )

            messagebox.showinfo(
                "Cleaning Completed",
                f"Your dataset has been cleaned successfully!\n\n"
                f"Original Rows: {original_rows}\n"
                f"Cleaned Rows: {cleaned_rows}\n"
                f"Rows Removed: {removed_rows}\n\n"
                f"Saved Location:\n{output_file}"
            )

        except Exception as e:

            self.status_label.config(
                text="Error occurred while cleaning data",
                fg="red"
            )

            messagebox.showerror(
                "Cleaning Error",
                f"An error occurred:\n{str(e)}"
            )

    # Reset selected file and folder
    def reset_paths(self):

        self.input_file = ""
        self.output_folder = ""

        self.input_label.config(
            text="No file selected",
            fg="gray"
        )

        self.output_label.config(
            text="No output folder selected",
            fg="gray"
        )

        self.status_label.config(
            text="Paths have been reset",
            fg="#243B53"
        )

    # Reset cleaning checkboxes
    def reset_checkboxes(self):

        self.remove_duplicates.set(False)
        self.remove_blank_rows.set(False)
        self.trim_spaces.set(False)
        self.title_case.set(False)

        self.status_label.config(
            text="Cleaning options have been reset",
            fg="#243B53"
        )


# Run application
if __name__ == "__main__":

    root = tk.Tk()

    app = DataCleaningApp(root)

    root.mainloop()
