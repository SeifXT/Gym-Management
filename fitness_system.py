
import tkinter as tk
from tkinter import messagebox, ttk
import datetime


# esm el app w el size beta3o

WINDOW_TITLE = "ProFit Management System"
WINDOW_SIZE = "1200x850"

# alwan el UI
COLORS = {
    "BACKGROUND": "#2b2b2b",        # el background
    "PANEL_BG": "#3c3f41",          # el panels
    "HIGHLIGHT_BLUE": "#2196F3",    # el highlights
    "TEXT_WHITE": "#ffffff",        # text 3ady
    "BUTTON_GREEN": "#4CAF50",      # lma yekoon successful
    "BUTTON_RED": "#F44336"         
}

FONTS = {
    "HEADER": ("Segoe UI", 20, "bold"),
    "LABEL": ("Segoe UI", 12, "bold"),
    "NORMAL_TEXT": ("Segoe UI", 10)
}

MEMBERSHIP_PRICES = {"Basic": 30, "Premium": 50, "VIP": 100}

# 2. el classes kolaha 
class GymMember:
    def __init__(self, item_id, full_name, age, gender, email, membership_plan):
        self.id = item_id
        self.name = full_name
        self.age = age
        self.gender = gender
        self.email = email
        self.plan = membership_plan

    def get_table_row(self):
        return (self.id, self.name, self.age, self.gender, self.plan, self.email)

class GymTrainer:
    def __init__(self, item_id, full_name, specialty):
        self.id = item_id
        self.name = full_name
        self.specialty = specialty

    def get_table_row(self):
        return (self.id, self.name, self.specialty)

class FitnessClass:
    def __init__(self, item_id, class_name, assigned_trainer, time_slot, max_capacity):
        self.id = item_id
        self.name = class_name
        self.trainer = assigned_trainer # object le GymTrainer
        self.time = time_slot
        self.capacity = int(max_capacity)
        self.current_bookings = 0

    def get_table_row(self):
        occupancy = f"{self.current_bookings}/{self.capacity}"
        return (self.id, self.name, self.trainer.name, self.time, occupancy)

class ClassBooking:
    def __init__(self, item_id, member, fitness_class):
        self.id = item_id
        self.member = member            # object le gym member
        self.fitness_class = fitness_class # object le fitnessclass

    def get_table_row(self):
        return (self.id, self.member.name, self.fitness_class.name, self.fitness_class.time)

class GymEquipment:
    def __init__(self, item_id, item_name, quantity, condition):
        self.id = item_id
        self.name = item_name
        self.quantity = quantity
        self.condition = condition

    def get_table_row(self):
        return (self.id, self.name, self.quantity, self.condition)

class FinancialTransaction:
    def __init__(self, item_id, person_name, dollar_amount, description):
        self.id = item_id
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        self.person = person_name
        self.amount = float(dollar_amount)
        self.reason = description

    def get_table_row(self):
        formatted_money = f"${self.amount:.2f}"
        return (self.id, self.timestamp, self.person, formatted_money, self.reason)

# 3. Logic el gym nafso ba2

class GymSystemLogic:
    """bey control el data w adding/removing"""
    def __init__(self):
        # el 7agat el mawgooda fel gym
        self.list_of_trainers = []
        self.list_of_classes = []
        self.list_of_members = []
        self.list_of_bookings = []
        self.list_of_equipment = []
        self.list_of_transactions = []
        
        # counter beyedi unique ID le kol 7aga
        self.id_counters = {
            "trainer": 1, "class": 1, "member": 1, 
            "booking": 1, "equipment": 1, "transaction": 1
        }

    # logic el trainer
    def create_new_trainer(self, name, specialty):
        if not name or not specialty: return "Error: Missing Fields"
        
        new_trainer = GymTrainer(self.id_counters["trainer"], name, specialty)
        self.list_of_trainers.append(new_trainer)
        self.id_counters["trainer"] += 1
        return "Success: Trainer Added"

    def delete_trainer(self, index_in_list):
        if 0 <= index_in_list < len(self.list_of_trainers):
            del self.list_of_trainers[index_in_list]
            return "Trainer Removed"
        return "Error: Invalid Selection"

    # logic el classes
    def schedule_new_class(self, class_name, trainer_index, time, capacity):
        if not class_name or not time or not capacity: return "Error: Missing Fields"
        if trainer_index < 0: return "Error: Select a Trainer"
        
        trainer_obj = self.list_of_trainers[trainer_index]
        new_class = FitnessClass(self.id_counters["class"], class_name, trainer_obj, time, capacity)
        self.list_of_classes.append(new_class)
        self.id_counters["class"] += 1
        return "Success: Class Scheduled"

    def delete_class(self, index_in_list):
        if 0 <= index_in_list < len(self.list_of_classes):
            del self.list_of_classes[index_in_list]
            return "Class Removed"
        return "Error: Invalid Selection"

    # logic el members
    def register_new_member(self, name, age, gender, email, plan):
        if not name: return "Error: Name Required"
        
        new_member = GymMember(self.id_counters["member"], name, age, gender, email, plan)
        self.list_of_members.append(new_member)
        self.id_counters["member"] += 1
        
        # feloos el registration/el membership
        price = MEMBERSHIP_PRICES.get(plan, 0)
        self.log_transaction(name, price, f"Membership: {plan}")
        return "Success: Member Registered"

    def delete_member(self, index_in_list):
        if 0 <= index_in_list < len(self.list_of_members):
            del self.list_of_members[index_in_list]
            return "Member Removed"
        return "Error: Invalid Selection"

    # logic beta3 el booking
    def book_a_session(self, member_index, class_index):
        if member_index < 0 or class_index < 0: return "Error: Incomplete Selection"
        
        target_class = self.list_of_classes[class_index]
        if target_class.current_bookings >= target_class.capacity:
            return "Error: Class is Full"
        
        target_member = self.list_of_members[member_index]
        new_booking = ClassBooking(self.id_counters["booking"], target_member, target_class)
        self.list_of_bookings.append(new_booking)
        
        target_class.current_bookings += 1
        self.id_counters["booking"] += 1
        
        self.log_transaction(target_member.name, 10, f"Booking: {target_class.name}")
        return "Success: Booking Confirmed"

    def cancel_booking(self, index_in_list):
        if 0 <= index_in_list < len(self.list_of_bookings):
            # lma te3mel delete le booking
            self.list_of_bookings[index_in_list].fitness_class.current_bookings -= 1
            del self.list_of_bookings[index_in_list]
            return "Booking Cancelled"
        return "Error: Invalid Selection"

    # logic beta3 el equipment
    def add_new_equipment(self, name, quantity, condition):
        if not name: return "Error: Name Required"
        
        new_item = GymEquipment(self.id_counters["equipment"], name, quantity, condition)
        self.list_of_equipment.append(new_item)
        self.id_counters["equipment"] += 1
        return "Success: Equipment Added"

    def delete_equipment(self, index_in_list):
        if 0 <= index_in_list < len(self.list_of_equipment):
            del self.list_of_equipment[index_in_list]
            return "Item Removed"
        return "Error: Invalid Selection"

    # logic el finance/el feloos
    def log_transaction(self, name, amount, reason):
        new_trans = FinancialTransaction(self.id_counters["transaction"], name, amount, reason)
        self.list_of_transactions.append(new_trans)
        self.id_counters["transaction"] += 1


# 4. el UI

class FitnessManagementApp:
    def __init__(self, root_window):
        self.main_window = root_window
        self.system_logic = GymSystemLogic()
        
        self.configure_window()
        self.configure_visual_theme()
        self.build_all_tabs()

    def configure_window(self):
        self.main_window.title(WINDOW_TITLE)
        self.main_window.geometry(WINDOW_SIZE)
        self.main_window.configure(bg=COLORS["BACKGROUND"])

    def configure_visual_theme(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # configuration 3ashan el frames aw el labels
        style.configure("TFrame", background=COLORS["BACKGROUND"])
        style.configure("Panel.TFrame", background=COLORS["PANEL_BG"])
        style.configure("TLabel", background=COLORS["PANEL_BG"], foreground=COLORS["TEXT_WHITE"], font=FONTS["NORMAL_TEXT"])
        style.configure("Title.TLabel", background=COLORS["BACKGROUND"], foreground=COLORS["HIGHLIGHT_BLUE"], font=FONTS["LABEL"])
        
        # Configuration beta3t el zarayer
        style.configure("TButton", background=COLORS["HIGHLIGHT_BLUE"], foreground="white", borderwidth=0, font=FONTS["NORMAL_TEXT"])
        style.configure("Success.TButton", background=COLORS["BUTTON_GREEN"])
        style.configure("Danger.TButton", background=COLORS["BUTTON_RED"])
            
        
        style.configure("Treeview", 
                        background="#2b2b2b", 
                        foreground="white", 
                        fieldbackground="#2b2b2b", 
                        rowheight=30, 
                        font=FONTS["NORMAL_TEXT"])
        style.configure("Treeview.Heading", background="#454545", foreground="white", font=FONTS["LABEL"])
        
        # nafs el fekra
        style.configure("TLabelframe", background=COLORS["PANEL_BG"], foreground=COLORS["TEXT_WHITE"])
        style.configure("TLabelframe.Label", background=COLORS["PANEL_BG"], foreground=COLORS["HIGHLIGHT_BLUE"], font=FONTS["LABEL"])

    # deh function built in fe tkinter 3ashan mano3odsh nekteb el code
    def create_input_container(self, parent_widget, title_text):
        """bete3mel box 3ashan neda5al feeh code"""
        box = ttk.LabelFrame(parent_widget, text=title_text, padding=15)
        box.pack(fill="x", pady=(0, 20))
        return box

    def add_input_field(self, parent_container, label_text, grid_row, grid_col, width=20, dropdown_options=None):
        """nafs el fekra."""
        # bene3mel label
        ttk.Label(parent_container, text=label_text).grid(row=grid_row, column=grid_col, padx=10, sticky="e")
        
        # ye3mel input option
        if dropdown_options is not None:
            widget = ttk.Combobox(parent_container, values=dropdown_options, width=width, state="readonly")
            if len(dropdown_options) > 0: widget.current(0)
        else:
            widget = ttk.Entry(parent_container, width=width)
            
        widget.grid(row=grid_row, column=grid_col+1, padx=5, pady=5)
        return widget

    def add_action_button(self, parent_container, button_text, style_name, command_function, grid_row, grid_col):
        """beye3mel zorar yetdas 3aleh."""
        btn = ttk.Button(parent_container, text=button_text, style=style_name, command=command_function)
        btn.grid(row=grid_row, column=grid_col, padx=20, pady=5)

    def create_data_table(self, parent_widget, column_names):
        """beye3mel table"""
        tree = ttk.Treeview(parent_widget, columns=column_names, show='headings', selectmode='browse')
        for col in column_names: 
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(parent_widget, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side="left", expand=True, fill="both")
        scrollbar.pack(side="right", fill="y")
        return tree

    # el UI/interface nafso ba2
    def build_all_tabs(self):
        # header
        header_frame = tk.Frame(self.main_window, bg=COLORS["BACKGROUND"], pady=20)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text="PROFIT", bg=COLORS["BACKGROUND"], fg=COLORS["BUTTON_GREEN"], font=("Impact", 28)).pack(side="left", padx=(40, 0))
        tk.Label(header_frame, text="MANAGEMENT", bg=COLORS["BACKGROUND"], fg="white", font=("Segoe UI", 20)).pack(side="left", padx=10)

        # el cointainer
        self.tab_system = ttk.Notebook(self.main_window)
        self.tab_system.pack(expand=True, fill="both", padx=30, pady=20)
        
        # Initialization le kol el classes beta3etna
        self.setup_trainers_tab(self.create_new_tab("TRAINERS"))
        self.setup_classes_tab(self.create_new_tab("CLASSES"))
        self.setup_members_tab(self.create_new_tab("MEMBERS"))
        self.setup_bookings_tab(self.create_new_tab("BOOKINGS"))
        self.setup_equipment_tab(self.create_new_tab("EQUIPMENT"))
        self.setup_finance_tab(self.create_new_tab("FINANCE"))

    def create_new_tab(self, tab_title):
        """beye3mel blank page 3ashan el logic"""
        page_frame = ttk.Frame(self.tab_system)
        self.tab_system.add(page_frame, text=tab_title)
        
        inner_padding_frame = ttk.Frame(page_frame, padding=20)
        inner_padding_frame.pack(expand=True, fill="both")
        return inner_padding_frame

    # beye3mel setup lel tabs w el UI
    def setup_trainers_tab(self, frame):
        input_box = self.create_input_container(frame, "Add New Trainer")
        self.trainer_name_input = self.add_input_field(input_box, "Full Name:", 0, 0)
        self.trainer_specialty_input = self.add_input_field(input_box, "Specialty:", 0, 2)
        self.add_action_button(input_box, "ADD TRAINER", "Success.TButton", self.handle_add_trainer, 0, 4)

        self.trainers_table = self.create_data_table(frame, ("ID", "Name", "Specialty"))
        ttk.Button(frame, text="REMOVE SELECTED", style="Danger.TButton", command=self.handle_remove_trainer).pack(pady=10, anchor="e")

    def setup_classes_tab(self, frame):
        input_box = self.create_input_container(frame, "Schedule New Class")
        self.class_name_input = self.add_input_field(input_box, "Class Name:", 0, 0)
        self.class_trainer_dropdown = self.add_input_field(input_box, "Trainer:", 0, 2, dropdown_options=[])
        self.class_time_input = self.add_input_field(input_box, "Time:", 0, 4, width=10)
        self.class_capacity_input = self.add_input_field(input_box, "Max Capacity:", 0, 6, width=5)
        self.add_action_button(input_box, "CREATE CLASS", "Success.TButton", self.handle_add_class, 0, 8)

        self.classes_table = self.create_data_table(frame, ("ID", "Class Name", "Trainer", "Time", "Capacity"))
        ttk.Button(frame, text="REMOVE SELECTED", style="Danger.TButton", command=self.handle_remove_class).pack(pady=10, anchor="e")

    def setup_members_tab(self, frame):
        input_box = self.create_input_container(frame, "Register New Member")
        # Row 1
        self.member_name_input = self.add_input_field(input_box, "Full Name:", 0, 0)
        self.member_age_input = self.add_input_field(input_box, "Age:", 0, 2, width=5)
        self.member_gender_dropdown = self.add_input_field(input_box, "Gender:", 0, 4, width=8, dropdown_options=["Male", "Female"])
        # Row 2
        self.member_email_input = self.add_input_field(input_box, "Email:", 1, 0)
        self.member_plan_dropdown = self.add_input_field(input_box, "Plan:", 1, 2, dropdown_options=list(MEMBERSHIP_PRICES.keys()))
        self.add_action_button(input_box, "REGISTER MEMBER", "Success.TButton", self.handle_add_member, 1, 6)

        self.members_table = self.create_data_table(frame, ("ID", "Name", "Age", "Gender", "Plan", "Email"))
        ttk.Button(frame, text="REMOVE SELECTED", style="Danger.TButton", command=self.handle_remove_member).pack(pady=10, anchor="e")

    def setup_bookings_tab(self, frame):
        input_box = self.create_input_container(frame, "Book a Session")
        self.booking_member_dropdown = self.add_input_field(input_box, "Select Member:", 0, 0, width=25, dropdown_options=[])
        self.booking_class_dropdown = self.add_input_field(input_box, "Select Class:", 0, 2, width=25, dropdown_options=[])
        self.add_action_button(input_box, "CONFIRM BOOKING", "Success.TButton", self.handle_add_booking, 0, 4)

        self.bookings_table = self.create_data_table(frame, ("ID", "Member", "Class", "Time"))
        ttk.Button(frame, text="CANCEL BOOKING", style="Danger.TButton", command=self.handle_remove_booking).pack(pady=10, anchor="e")

    def setup_equipment_tab(self, frame):
        input_box = self.create_input_container(frame, "Add Gym Equipment")
        self.equip_name_input = self.add_input_field(input_box, "Item Name:", 0, 0)
        self.equip_qty_input = self.add_input_field(input_box, "Quantity:", 0, 2, width=8)
        self.equip_condition_dropdown = self.add_input_field(input_box, "Condition:", 0, 4, dropdown_options=["New", "Good", "Fair", "Poor"])
        self.add_action_button(input_box, "ADD ITEM", "Success.TButton", self.handle_add_equipment, 0, 6)

        self.equipment_table = self.create_data_table(frame, ("ID", "Name", "Qty", "Condition"))
        ttk.Button(frame, text="REMOVE SELECTED", style="Danger.TButton", command=self.handle_remove_equipment).pack(pady=10, anchor="e")

    def setup_finance_tab(self, frame):
        ttk.Button(frame, text="REFRESH LOGS", command=self.refresh_finance_logs).pack(anchor="w", pady=10)
        self.finance_table = self.create_data_table(frame, ("ID", "Date", "Name", "Amount", "Reason"))
        self.revenue_label = ttk.Label(frame, text="TOTAL REVENUE: $0.00", font=FONTS["HEADER"], foreground=COLORS["BUTTON_GREEN"])
        self.revenue_label.pack(pady=20)

    # connection el zarayer be logic el code
    def process_result_message(self, result_message, refresh_function):
        """lw fe error beyshow 3la el screen aw beye3mel refresh."""
        if "Error" in result_message: 
            messagebox.showerror("Operation Failed", result_message)
        else: 
            refresh_function()
            self.refresh_all_dropdowns()

    def refresh_all_dropdowns(self):
        """lma 7aga is added fe trainer masalan, el dropdown gets refreshed b what's added."""
        trainer_names = [t.name for t in self.system_logic.list_of_trainers]
        self.class_trainer_dropdown['values'] = trainer_names
        
        member_names = [m.name for m in self.system_logic.list_of_members]
        self.booking_member_dropdown['values'] = member_names
        
        class_names = [c.name for c in self.system_logic.list_of_classes]
        self.booking_class_dropdown['values'] = class_names

    # actions mo3ayana
    def handle_add_trainer(self):
        msg = self.system_logic.create_new_trainer(self.trainer_name_input.get(), self.trainer_specialty_input.get())
        self.process_result_message(msg, self.update_trainers_view)

    def handle_remove_trainer(self):
        self.delete_selected_item(self.trainers_table, self.system_logic.delete_trainer, self.update_trainers_view)

    def update_trainers_view(self):
        self.fill_table(self.trainers_table, self.system_logic.list_of_trainers)

    def handle_add_class(self):
        msg = self.system_logic.schedule_new_class(
            self.class_name_input.get(), 
            self.class_trainer_dropdown.current(), 
            self.class_time_input.get(), 
            self.class_capacity_input.get()
        )
        self.process_result_message(msg, self.update_classes_view)

    def handle_remove_class(self):
        self.delete_selected_item(self.classes_table, self.system_logic.delete_class, self.update_classes_view)
    
    def update_classes_view(self):
        self.fill_table(self.classes_table, self.system_logic.list_of_classes)

    def handle_add_member(self):
        msg = self.system_logic.register_new_member(
            self.member_name_input.get(), 
            self.member_age_input.get(), 
            self.member_gender_dropdown.get(), 
            self.member_email_input.get(), 
            self.member_plan_dropdown.get()
        )
        self.process_result_message(msg, self.update_members_view)

    def handle_remove_member(self):
        self.delete_selected_item(self.members_table, self.system_logic.delete_member, self.update_members_view)

    def update_members_view(self):
        self.fill_table(self.members_table, self.system_logic.list_of_members)
        self.refresh_finance_logs()

    def handle_add_booking(self):
        msg = self.system_logic.book_a_session(self.booking_member_dropdown.current(), self.booking_class_dropdown.current())
        self.process_result_message(msg, self.update_bookings_view)

    def handle_remove_booking(self):
        self.delete_selected_item(self.bookings_table, self.system_logic.cancel_booking, self.update_bookings_view)

    def update_bookings_view(self):
        self.fill_table(self.bookings_table, self.system_logic.list_of_bookings)
        self.update_classes_view() # lma yekoon feeh booking el 3adad beye3melo update
        self.refresh_finance_logs()

    def handle_add_equipment(self):
        msg = self.system_logic.add_new_equipment(self.equip_name_input.get(), self.equip_qty_input.get(), self.equip_condition_dropdown.get())
        self.process_result_message(msg, self.update_equipment_view)

    def handle_remove_equipment(self):
        self.delete_selected_item(self.equipment_table, self.system_logic.delete_equipment, self.update_equipment_view)

    def update_equipment_view(self):
        self.fill_table(self.equipment_table, self.system_logic.list_of_equipment)

    def refresh_finance_logs(self):
        self.fill_table(self.finance_table, self.system_logic.list_of_transactions)
        total = sum(t.amount for t in self.system_logic.list_of_transactions)
        self.revenue_label.config(text=f"TOTAL REVENUE: ${total:,.2f}")

    def fill_table(self, table_widget, data_list):
        for item in table_widget.get_children(): 
            table_widget.delete(item)
        for data_object in data_list: 
            table_widget.insert('', 'end', values=data_object.get_table_row())

    def delete_selected_item(self, table_widget, logic_delete_function, update_view_function):
        selected_rows = table_widget.selection()
        if selected_rows:
            index = table_widget.index(selected_rows[0])
            logic_delete_function(index)
            update_view_function()
            self.refresh_all_dropdowns()

if __name__ == "__main__":
    root_window = tk.Tk()
    app = FitnessManagementApp(root_window)
    root_window.mainloop()
