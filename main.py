import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import mysql.connector
from datetime import datetime
# ------------------ CONFIGURATION ------------------
# Rates for different room types and facilities
FACILITY_RATES = {
    "standard": 3000,
    "deluxe": 4500,
    "suite": 7000,
    "gym": 800,
    "swimming_pool": 1500,
    "spa": 1200
}
# MySQL database credentials
DATABASE = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "hoteldb"
}
# Function for database connection
def connect_db():
    return mysql.connector.connect(**DATABASE)
# ------------------ MAIN APPLICATION CLASS ------------------
class HotelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hotel Management System")
        self.root.geometry("1000x650")
        self.show_login()  # First screen: Admin Login
 # ------------------ ADMIN LOGIN / REGISTER ------------------
    def show_login(self):
        """Displays the login and register screen"""
        for widget in self.root.winfo_children():
            widget.destroy()
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(expand=True)
        ttk.Label(frame, text="Admin Login", font=("Arial", 18, "bold")).pack(pady=10)
        ttk.Label(frame, text="Admin Name:").pack()
        self.admin_entry = ttk.Entry(frame)
        self.admin_entry.pack(pady=5)
        ttk.Button(frame, text="Login", command=self.login_admin).pack(pady=5)
        ttk.Button(frame, text="Register", command=self.register_admin).pack()
    def login_admin(self):
        """Verify if admin exists in database"""
        name = self.admin_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Enter a name!")
            return
        conn = connect_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM admins WHERE name=%s", (name,))
        result = cur.fetchone()
        conn.close()
        if result:
            messagebox.showinfo("Welcome", f"Logged in as: {name}")
            self.build_ui()
        else:
            messagebox.showerror("Error", "Admin not registered!")
    def register_admin(self):
        """Register new admin in database"""
        name = self.admin_entry.get().strip()
        if not name:
            return
        conn = connect_db()
        cur = conn.cursor()
        cur.execute("INSERT IGNORE INTO admins(name) VALUES(%s)", (name,))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Admin Registered!")
# ------------------ MAIN TAB UI ------------------
    def build_ui(self):
        """Shows the tabs after login"""
        for w in self.root.winfo_children():
            w.destroy()
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True)
        booking_tab = ttk.Frame(notebook)
        billing_tab = ttk.Frame(notebook)
        cancelled_tab = ttk.Frame(notebook)
        notebook.add(booking_tab, text="Room Booking")
        notebook.add(billing_tab, text="Billing")
        notebook.add(cancelled_tab, text="Cancelled Bookings")
        self.setup_booking_tab(booking_tab)
        self.setup_billing_tab(billing_tab)
        self.setup_cancelled_tab(cancelled_tab)
    # ------------------ BOOKING TAB ------------------
    def setup_booking_tab(self, tab):
        """Room booking interface"""
        ttk.Label(tab, text="Customer Name:").grid(row=0, column=0)
        self.cust_name = ttk.Entry(tab)
        self.cust_name.grid(row=0, column=1, pady=5)
        ttk.Label(tab, text="Room Type:").grid(row=1, column=0)
        self.room_type = tk.StringVar(value="standard")
        room_options = ["standard","deluxe","suite"]
        for i, r in enumerate(room_options):
            ttk.Radiobutton(tab, text=r.title(), variable=self.room_type,
                            value=r).grid(row=1, column=i+1)
        ttk.Label(tab, text="Check-in (YYYY-MM-DD):").grid(row=2, column=0)
        self.checkin = ttk.Entry(tab)
        self.checkin.grid(row=2, column=1)
        ttk.Label(tab, text="Check-out:").grid(row=3, column=0)
        self.checkout = ttk.Entry(tab)
        self.checkout.grid(row=3, column=1)
        ttk.Button(tab, text="Book Room", command=self.book_room).grid(row=4, column=0, pady=10)
        ttk.Button(tab, text="Cancel Booking", command=self.cancel_booking).grid(row=4, column=1)
    def book_room(self):
        """Stores booking details in database"""
        name = self.cust_name.get().strip()
        ci = self.checkin.get().strip()
        co = self.checkout.get().strip()
        r = self.room_type.get()
        if not name:
            messagebox.showerror("Error", "Enter customer name")
            return
        try:
            d1 = datetime.strptime(ci,"%Y-%m-%d").date()
            d2 = datetime.strptime(co,"%Y-%m-%d").date()
            days = (d2 - d1).days
            if days <= 0: raise ValueError
        except:
            messagebox.showerror("Error", "Invalid Dates")
            return
        rate = FACILITY_RATES[r]
        total_cost = rate * days
        conn = connect_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO bookings(customer_name, room_type, room_rate,
            check_in, check_out, days_stayed, total_room_cost, status)
            VALUES (%s,%s,%s,%s,%s,%s,%s,'booked')
        """, (name, r, rate, ci, co, days, total_cost))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", f"Room booked for {days} days!")
    def cancel_booking(self):
        """Update booking status to cancelled"""
        bid = simpledialog.askstring("Cancel Booking", "Enter Booking ID:")
        if not bid:
            return
        conn = connect_db()
        cur = conn.cursor()
        cur.execute("UPDATE bookings SET status='cancelled' WHERE id=%s", (bid,))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Booking Cancelled!")
   # ------------------ BILLING TAB ------------------
    def setup_billing_tab(self, tab):
        """UI to calculate and display bill"""
        ttk.Label(tab,text="Enter Booking ID:").grid(row=0,column=0)
        self.b_id = ttk.Entry(tab)
        self.b_id.grid(row=0, column=1)
        ttk.Button(tab,text="Load Booking",command=self.load_booking_data).grid(row=0,column=2)
        self.fac_frame = ttk.Frame(tab, padding=10)
        self.fac_frame.grid(row=1,column=0,columnspan=3)
        self.bill_display = tk.Text(tab,width=100,height=18)
        self.bill_display.grid(row=2,column=0,columnspan=3,pady=10)
        ttk.Button(tab,text="Generate Bill",command=self.generate_bill).grid(row=3,column=1)
    def load_booking_data(self):
        """Load booking record"""
        bid = self.b_id.get()
        conn = connect_db()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM bookings WHERE id=%s", (bid,))
        data = cur.fetchone()
        conn.close()
        if not data:
            messagebox.showerror("Error","Booking Not Found")
            return
        self.booking = data
        self.create_facility_inputs()
    def create_facility_inputs(self):
        """Inputs for facility usage"""
        for w in self.fac_frame.winfo_children(): w.destroy()
        days = self.booking['days_stayed']
        self.gym_entries = []
        self.pool_entries = []
        self.spa_entries = []
        facilities = [
            ("Gym", self.gym_entries),
            ("Swimming Pool", self.pool_entries),
            ("Spa", self.spa_entries)
        ]
        for i,(label, entries) in enumerate(facilities):
            ttk.Label(self.fac_frame,text=label).grid(row=i,column=0)
            for d in range(days):
                e = ttk.Entry(self.fac_frame,width=5)
                e.grid(row=i,column=d+1)
                entries.append(e)
    def generate_bill(self):
        """Save bill & show bill details"""
        total = self.booking['total_room_cost']
        gym_hours = [float(e.get() or 0) for e in self.gym_entries]
        pool_hours = [float(e.get() or 0) for e in self.pool_entries]
        spa_hours = [float(e.get() or 0) for e in self.spa_entries]
        gym_cost = sum(gym_hours) * FACILITY_RATES['gym']
        pool_cost = sum(pool_hours) * FACILITY_RATES['swimming_pool']
        spa_cost = sum(spa_hours) * FACILITY_RATES['spa']
        total += gym_cost + pool_cost + spa_cost
        conn = connect_db()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO hotel_bills(customer_name,booking_id,days_stayed,
            room_charge,gym_charge,swimming_pool_charge,spa_charge,total_amount)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """,(self.booking['customer_name'], self.booking['id'],
            self.booking['days_stayed'], self.booking['total_room_cost'],
            gym_cost, pool_cost, spa_cost, total))
        conn.commit()
        conn.close()
        self.bill_display.delete("1.0", tk.END)
        self.bill_display.insert(
            tk.END,
            f"Customer Name: {self.booking['customer_name']}\n"
            f"Room Charges: ₹{self.booking['total_room_cost']}\n"
            f"Gym Charges: ₹{gym_cost}\nSwimming: ₹{pool_cost}\nSpa: ₹{spa_cost}\n"
            f"\nTotal Amount: ₹{total}\n"
        )
        messagebox.showinfo("Success","Bill Generated Successfully!")
 # ------------------ CANCELLED BOOKINGS TAB ------------------
    def setup_cancelled_tab(self, tab):
        ttk.Button(tab,text="Refresh",command=self.load_cancelled_data).pack(pady=5)
        self.cancel_tree = ttk.Treeview(tab,
            columns=("A","B","C","D","E","F"), show="headings")
        for i,title in enumerate(["ID","Customer","Room","Check-In","Check-Out","Days"]):
            self.cancel_tree.heading(i,text=title)
        self.cancel_tree.pack(fill="both", expand=True)
        self.load_cancelled_data()
    def load_cancelled_data(self):
        """Display cancelled bookings"""
        for i in self.cancel_tree.get_children():
            self.cancel_tree.delete(i)
        conn = connect_db()
        cur = conn.cursor()
        cur.execute("SELECT id,customer_name,room_type,check_in,check_out,days_stayed FROM bookings WHERE status='cancelled'")
        rows = cur.fetchall()
        conn.close()
        for r in rows:
            self.cancel_tree.insert("", tk.END, values=r)
# ------------------ MAIN PROGRAM ------------------
root = tk.Tk()
HotelApp(root)
root.mainloop()
