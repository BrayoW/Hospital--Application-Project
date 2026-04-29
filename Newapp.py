import tkinter as tk
from tkinter import messagebox

class KerugoyaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Kerugoya Hospital - Patient Management")
        self.root.geometry("400x500")
        
        # Data Structure: Simple List acting as a Queue
        self.queue = []

        # --- UI ELEMENTS ---
        tk.Label(root, text="Patient Name:", font=("Arial", 10, "bold")).pack(pady=5)
        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.pack()

        tk.Label(root, text="Patient ID:", font=("Arial", 10, "bold")).pack(pady=5)
        self.id_entry = tk.Entry(root, width=30)
        self.id_entry.pack()

        # Priority Selection
        self.priority_var = tk.StringVar(value="Normal")
        tk.Radiobutton(root, text="Normal", variable=self.priority_var, value="Normal").pack()
        tk.Radiobutton(root, text="Emergency", variable=self.priority_var, value="Emergency").pack()

        # Buttons
        tk.Button(root, text="Register Patient", command=self.add_patient, bg="green", fg="white").pack(pady=10)
        tk.Button(root, text="Serve Next Patient", command=self.serve_patient, bg="blue", fg="white").pack(pady=5)

        # Display Area (The Queue)
        tk.Label(root, text="Current Waiting List:", font=("Arial", 10, "underline")).pack(pady=10)
        self.queue_listbox = tk.Listbox(root, width=50, height=10)
        self.queue_listbox.pack(padx=20, pady=5)

    def add_patient(self):
        name = self.name_entry.get()
        pid = self.id_entry.get()
        priority = self.priority_var.get()

        if name == "" or pid == "":
            messagebox.showwarning("Input Error", "Please fill in all fields")
            return

        patient_str = f"[{priority}] {name} (ID: {pid})"
        
        # Logic: Emergencies jump to index 0, others go to the end
        if priority == "Emergency":
            self.queue.insert(0, patient_str)
        else:
            self.queue.append(patient_str)

        self.update_display()
        self.name_entry.delete(0, tk.END)
        self.id_entry.delete(0, tk.END)

    def serve_patient(self):
        if self.queue:
            next_p = self.queue.pop(0)
            messagebox.showinfo("Next Patient", f"Now treating: {next_p}")
            self.update_display()
        else:
            messagebox.showwarning("Empty", "No patients in queue")

    def update_display(self):
        """Refreshes the Listbox in the window"""
        self.queue_listbox.delete(0, tk.END)
        for p in self.queue:
            self.queue_listbox.insert(tk.END, p)

# Start the App
if __name__ == "__main__":
    root = tk.Tk()
    app = KerugoyaApp(root)
    root.mainloop()