import tkinter as tk
from tkinter import messagebox
import os

class KerugoyaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kerugoya Hospital - Patient Management")
        self.root.geometry("450x550")
        self.filename = "patients.txt"
        
        # Data Structure: The Queue
        self.queue = []
        self.load_from_file() # Load existing data on startup

        # --- UI ELEMENTS ---
        tk.Label(root, text="KERUGOYA HOSPITAL SYSTEM", font=("Arial", 14, "bold"), fg="red").pack(pady=10)
        
        tk.Label(root, text="Patient Name:").pack()
        self.name_entry = tk.Entry(root, width=35)
        self.name_entry.pack(pady=5)

        tk.Label(root, text="Patient ID:").pack()
        self.id_entry = tk.Entry(root, width=35)
        self.id_entry.pack(pady=5)

        self.priority_var = tk.StringVar(value="Normal")
        tk.Radiobutton(root, text="Normal Case", variable=self.priority_var, value="Normal").pack()
        tk.Radiobutton(root, text="Emergency Case", variable=self.priority_var, value="Emergency").pack()

        # Buttons
        tk.Button(root, text="Register & Save", command=self.add_patient, bg="#2ecc71", fg="white", width=20).pack(pady=10)
        tk.Button(root, text="Serve Next (Remove)", command=self.serve_patient, bg="#e74c3c", fg="white", width=20).pack(pady=5)

        # The Display Queue
        tk.Label(root, text="Live Waiting Queue:", font=("Arial", 10, "italic")).pack(pady=10)
        self.queue_listbox = tk.Listbox(root, width=60, height=12)
        self.queue_listbox.pack(padx=20, pady=5)
        
        self.update_display()

    def save_to_file(self):
        """Writes the current queue state to patients.txt"""
        with open(self.filename, "w") as f:
            for p in self.queue:
                f.write(f"{p}\n")

    def load_from_file(self):
        """Reads patients.txt and fills the queue list"""
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                self.queue = [line.strip() for line in f if line.strip()]

    def add_patient(self):
        name = self.name_entry.get().strip()
        pid = self.id_entry.get().strip()
        priority = self.priority_var.get()

        if not name or not pid:
            messagebox.showwarning("Missing Data", "Please enter both Name and ID.")
            return

        entry = f"[{priority}] ID:{pid} - {name}"
        
        if priority == "Emergency":
            self.queue.insert(0, entry) # Jump to front
        else:
            self.queue.append(entry) # Go to end

        self.save_to_file()
        self.update_display()
        
        # Clear inputs
        self.name_entry.delete(0, tk.END)
        self.id_entry.delete(0, tk.END)

    def serve_patient(self):
        if self.queue:
            served = self.queue.pop(0)
            messagebox.showinfo("Service", f"Calling: {served}")
            self.save_to_file()
            self.update_display()
        else:
            messagebox.showinfo("Queue Empty", "No patients currently waiting.")

    def update_display(self):
        self.queue_listbox.delete(0, tk.END)
        for item in self.queue:
            self.queue_listbox.insert(tk.END, item)

if __name__ == "__main__":
    root = tk.Tk()
    app = KerugoyaApp(root)
    root.mainloop()
    