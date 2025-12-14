import tkinter as tk
from tkinter import simpledialog, messagebox

class MyBank:
    def __init__(self):
        self.name = ""
        self.pin = 0
        self.balance = 0

        self.root = tk.Tk()
        self.root.title("MyBank - Classic Banking System")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        self.create_menu()
        self.create_widgets()
        self.create_status_bar()

        self.root.mainloop()

    # ---------------- MENU BAR ----------------
    def create_menu(self):
        menubar = tk.Menu(self.root)

        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Exit", command=self.exit_app)
        menubar.add_cascade(label="File", menu=file_menu)

        account_menu = tk.Menu(menubar, tearoff=0)
        account_menu.add_command(label="Withdraw", command=self.withdrawal)
        menubar.add_cascade(label="Account", menu=account_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.about)
        menubar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menubar)

    # ---------------- MAIN UI ----------------
    def create_widgets(self):
        frame = tk.Frame(self.root, padx=20, pady=20)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="MyBank", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(frame, text="Name:").grid(row=1, column=0, sticky="w")
        self.name_entry = tk.Entry(frame)
        self.name_entry.grid(row=1, column=1)

        tk.Label(frame, text="PIN:").grid(row=2, column=0, sticky="w")
        self.pin_entry = tk.Entry(frame, show="*")
        self.pin_entry.grid(row=2, column=1)

        tk.Label(frame, text="Balance:").grid(row=3, column=0, sticky="w")
        self.balance_entry = tk.Entry(frame)
        self.balance_entry.grid(row=3, column=1)

        tk.Button(frame, text="Set Name", width=15, command=self.set_name).grid(row=4, column=0, pady=5)
        tk.Button(frame, text="Set PIN", width=15, command=self.set_pin).grid(row=4, column=1)

        tk.Button(frame, text="Set Balance", width=15, command=self.set_balance).grid(row=5, column=0)
        tk.Button(frame, text="Withdraw", width=15, command=self.withdrawal).grid(row=5, column=1)

    # ---------------- STATUS BAR ----------------
    def create_status_bar(self):
        self.status = tk.Label(
            self.root,
            text="Welcome to MyBank",
            bd=1,
            relief=tk.SUNKEN,
            anchor="w"
        )
        self.status.pack(side=tk.BOTTOM, fill=tk.X)

    # ---------------- FUNCTIONS ----------------
    def set_name(self):
        self.name = self.name_entry.get()
        self.status.config(text=f"Name set: {self.name}")

    def set_pin(self):
        try:
            self.pin = int(self.pin_entry.get())
            self.status.config(text="PIN set successfully")
        except ValueError:
            messagebox.showerror("Error", "PIN must be numeric")

    def set_balance(self):
        try:
            self.balance = int(self.balance_entry.get())
            self.status.config(text=f"Balance set: {self.balance}")
        except ValueError:
            messagebox.showerror("Error", "Invalid balance")

    def withdrawal(self):
        attempt = 0
        while attempt < 3:
            pin = simpledialog.askinteger("PIN Verification", "Enter your PIN:", parent=self.root)
            if pin is None:
                return

            if pin == self.pin:
                amount = simpledialog.askinteger("Withdraw", "Enter amount:", parent=self.root)
                if amount is None:
                    return

                if amount <= self.balance:
                    self.balance -= amount
                    messagebox.showinfo("Success", f"Transaction Successful\nRemaining Balance: {self.balance}")
                    self.status.config(text="Withdrawal successful")
                    return
                else:
                    messagebox.showwarning("Warning", "Insufficient balance")
                    return
            else:
                attempt += 1
                messagebox.showwarning("Error", f"Wrong PIN\nAttempts left: {3 - attempt}")

        messagebox.showerror("Blocked", "Card blocked after 3 wrong attempts")

    def about(self):
        messagebox.showinfo("About", "MyBank\nClassic Banking GUI\nPython Tkinter")

    def exit_app(self):
        self.root.destroy()

c1 = MyBank()
