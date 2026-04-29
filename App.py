import os

class KerugoyaHospital:
    def __init__(self, filename="patients.txt"):
        self.filename = filename
        self.queue = []
        self.load_data()  # Automatically load patients when app starts

    def load_data(self):
        """Read patients from the text file into the Queue."""
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                for line in file:
                    # Strip removes newline characters, split(",") breaks the string into a list
                    patient_data = line.strip().split(",")
                    if len(patient_data) == 3:
                        self.queue.append({
                            "id": patient_data[0],
                            "name": patient_data[1],
                            "priority": patient_data[2]
                        })
            print(f"--- System: Loaded {len(self.queue)} patients from storage ---")

    def save_data(self):
        """Write the current Queue into the text file."""
        with open(self.filename, "w") as file:
            for p in self.queue:
                file.write(f"{p['id']},{p['name']},{p['priority']}\n")
        print("--- System: Data saved to patients.txt ---")

    def register_patient(self):
        pid = input("Enter Patient ID: ")
        name = input("Enter Patient Name: ")
        pri = input("Priority ([1] Emergency [2] Normal): ")
        
        patient = {"id": pid, "name": name, "priority": pri}
        
        if pri == '1':
            self.queue.insert(0, patient)
        else:
            self.queue.append(patient)
            
        self.save_data() # Save immediately after adding
        print(f"Success: {name} is now in the system.")

    def view_queue(self):
        print("\n--- Current Waiting List ---")
        if not self.queue:
            print("No patients currently waiting.")
        for i, p in enumerate(self.queue):
            label = "!!! EMERGENCY !!!" if p['priority'] == '1' else "Normal"
            print(f"{i+1}. {label} | ID: {p['id']} | Name: {p['name']}")

# --- Execution ---
hospital = KerugoyaHospital()

while True:
    print("\n1. Register Patient\n2. View Queue\n3. Exit")
    choice = input("Select: ")

    if choice == '1':
        hospital.register_patient()
    elif choice == '2':
        hospital.view_queue()
    elif choice == '3':
        print("Closing System...")
        break
