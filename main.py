import tkinter as tk
from tkinter import ttk, messagebox

from database import (
    init_db,
    get_vehicles,
    add_vehicle,
    update_vehicle,
    delete_vehicle
)


class GarageApp:

    def __init__(self, root):
        self.root = root

        self.root.title("Home Garage Manager")
        self.root.geometry("950x600")
        self.root.minsize(800, 500)

        self.selected_id = None

        # Initialize database
        init_db()

        self.create_interface()
        self.refresh_vehicles()

    # =========================
    # CREATE INTERFACE
    # =========================

    def create_interface(self):

        # Header
        header = ttk.Frame(self.root, padding=18)
        header.pack(fill="x")

        title = ttk.Label(
            header,
            text="🚗 Home Garage Manager",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(side="left")

        self.total_var = tk.StringVar(
            value="Total Vehicles: 0"
        )

        total_label = ttk.Label(
            header,
            textvariable=self.total_var,
            font=("Segoe UI", 13, "bold")
        )

        total_label.pack(
            side="right",
            pady=8
        )

        # =========================
        # VEHICLE FORM
        # =========================

        form = ttk.LabelFrame(
            self.root,
            text="Vehicle Information",
            padding=15
        )

        form.pack(
            fill="x",
            padx=18,
            pady=(0, 12)
        )

        # Vehicle
        ttk.Label(
            form,
            text="Vehicle:"
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.vehicle_entry = ttk.Entry(
            form,
            width=30
        )

        self.vehicle_entry.grid(
            row=0,
            column=1,
            padx=5,
            pady=5
        )

        # Mileage
        ttk.Label(
            form,
            text="Mileage (km):"
        ).grid(
            row=0,
            column=2,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.mileage_entry = ttk.Entry(
            form,
            width=20
        )

        self.mileage_entry.grid(
            row=0,
            column=3,
            padx=5,
            pady=5
        )

        # Last Service
        ttk.Label(
            form,
            text="Last Service:"
        ).grid(
            row=1,
            column=0,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.last_service_entry = ttk.Entry(
            form,
            width=30
        )

        self.last_service_entry.grid(
            row=1,
            column=1,
            padx=5,
            pady=5
        )

        # Next Service
        ttk.Label(
            form,
            text="Next Service:"
        ).grid(
            row=1,
            column=2,
            padx=5,
            pady=5,
            sticky="w"
        )

        self.next_service_entry = ttk.Entry(
            form,
            width=20
        )

        self.next_service_entry.grid(
            row=1,
            column=3,
            padx=5,
            pady=5
        )

        # =========================
        # BUTTONS
        # =========================

        button_frame = ttk.Frame(form)

        button_frame.grid(
            row=2,
            column=0,
            columnspan=4,
            pady=12
        )

        ttk.Button(
            button_frame,
            text="Add Vehicle",
            command=self.add
        ).pack(
            side="left",
            padx=5
        )

        ttk.Button(
            button_frame,
            text="Update",
            command=self.update
        ).pack(
            side="left",
            padx=5
        )

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete
        ).pack(
            side="left",
            padx=5
        )

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form
        ).pack(
            side="left",
            padx=5
        )

        # =========================
        # TABLE
        # =========================

        table_frame = ttk.Frame(
            self.root,
            padding=(18, 0, 18, 18)
        )

        table_frame.pack(
            fill="both",
            expand=True
        )

        columns = (
            "id",
            "vehicle",
            "mileage",
            "last_service",
            "next_service"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.tree.heading(
            "id",
            text="ID"
        )

        self.tree.heading(
            "vehicle",
            text="Vehicle"
        )

        self.tree.heading(
            "mileage",
            text="Mileage (km)"
        )

        self.tree.heading(
            "last_service",
            text="Last Service"
        )

        self.tree.heading(
            "next_service",
            text="Next Service"
        )

        self.tree.column(
            "id",
            width=60,
            anchor="center"
        )

        self.tree.column(
            "vehicle",
            width=220,
            anchor="center"
        )

        self.tree.column(
            "mileage",
            width=150,
            anchor="center"
        )

        self.tree.column(
            "last_service",
            width=180,
            anchor="center"
        )

        self.tree.column(
            "next_service",
            width=180,
            anchor="center"
        )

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
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_vehicle
        )

    # =========================
    # REFRESH TABLE
    # =========================

    def refresh_vehicles(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        vehicles = get_vehicles()

        self.total_var.set(
            f"Total Vehicles: {len(vehicles)}"
        )

        for vehicle in vehicles:

            self.tree.insert(
                "",
                "end",
                values=vehicle
            )

    # =========================
    # VALIDATION
    # =========================

    def get_form_data(self):

        vehicle = self.vehicle_entry.get().strip()
        mileage = self.mileage_entry.get().strip()

        if not vehicle:
            messagebox.showwarning(
                "Missing Vehicle",
                "Please enter vehicle name/model."
            )
            return None

        if not mileage:
            messagebox.showwarning(
                "Missing Mileage",
                "Please enter mileage."
            )
            return None

        try:
            mileage = float(mileage)

            if mileage < 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Mileage",
                "Please enter a valid mileage."
            )

            return None

        last_service = (
            self.last_service_entry
            .get()
            .strip()
        )

        next_service = (
            self.next_service_entry
            .get()
            .strip()
        )

        return (
            vehicle,
            mileage,
            last_service,
            next_service
        )

    # =========================
    # ADD VEHICLE
    # =========================

    def add(self):

        data = self.get_form_data()

        if data is None:
            return

        add_vehicle(*data)

        messagebox.showinfo(
            "Success",
            "Vehicle added successfully."
        )

        self.clear_form()
        self.refresh_vehicles()

    # =========================
    # UPDATE VEHICLE
    # =========================

    def update(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "No Vehicle Selected",
                "Please select a vehicle first."
            )

            return

        data = self.get_form_data()

        if data is None:
            return

        update_vehicle(
            self.selected_id,
            *data
        )

        messagebox.showinfo(
            "Success",
            "Vehicle updated successfully."
        )

        self.clear_form()
        self.refresh_vehicles()

    # =========================
    # DELETE VEHICLE
    # =========================

    def delete(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "No Vehicle Selected",
                "Please select a vehicle first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this vehicle?"
        )

        if not confirm:
            return

        delete_vehicle(
            self.selected_id
        )

        messagebox.showinfo(
            "Deleted",
            "Vehicle deleted successfully."
        )

        self.clear_form()
        self.refresh_vehicles()

    # =========================
    # SELECT VEHICLE
    # =========================

    def select_vehicle(self, event=None):

        selection = self.tree.selection()

        if not selection:
            return

        values = self.tree.item(
            selection[0],
            "values"
        )

        self.selected_id = int(
            values[0]
        )

        self.vehicle_entry.delete(
            0,
            tk.END
        )

        self.vehicle_entry.insert(
            0,
            values[1]
        )

        self.mileage_entry.delete(
            0,
            tk.END
        )

        self.mileage_entry.insert(
            0,
            values[2]
        )

        self.last_service_entry.delete(
            0,
            tk.END
        )

        self.last_service_entry.insert(
            0,
            values[3]
        )

        self.next_service_entry.delete(
            0,
            tk.END
        )

        self.next_service_entry.insert(
            0,
            values[4]
        )

    # =========================
    # CLEAR FORM
    # =========================

    def clear_form(self):

        self.selected_id = None

        self.vehicle_entry.delete(
            0,
            tk.END
        )

        self.mileage_entry.delete(
            0,
            tk.END
        )

        self.last_service_entry.delete(
            0,
            tk.END
        )

        self.next_service_entry.delete(
            0,
            tk.END
        )

        for item in self.tree.selection():

            self.tree.selection_remove(
                item
            )


# =========================
# START APPLICATION
# =========================

if __name__ == "__main__":

    root = tk.Tk()

    app = GarageApp(root)

    root.mainloop()