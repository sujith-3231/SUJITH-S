
# Hospital Management System

patients = []

while True:
    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Search Patient")
    print("4. Book Appointment")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        patient_id = input("Enter Patient ID: ")
        name = input("Enter Patient Name: ")
        age = int(input("Enter Patient Age: "))
        disease = input("Enter Disease: ")

        patient = {
            "id": patient_id,
            "name": name,
            "age": age,
            "disease": disease,
            "appointment": "Not booked"
        }

        patients.append(patient)
        print("Patient added successfully!")

    elif choice == "2":
        print("\nPatient Details:")

        if not patients:
            print("No patient records found.")

        for p in patients:
            print("\nPatient ID:", p["id"])
            print("Name:", p["name"])
            print("Age:", p["age"])
            print("Disease:", p["disease"])
            print("Appointment:", p["appointment"])

    elif choice == "3":
        search_id = input("Enter Patient ID: ")
        found = False

        for p in patients:
            if p["id"] == search_id:
                print("Patient Found!")
                print("Name:", p["name"])
                print("Disease:", p["disease"])
                found = True

        if not found:
            print("Patient not found!")

    elif choice == "4":
        patient_id = input("Enter Patient ID: ")
        found = False

        for p in patients:
            if p["id"] == patient_id:
                date = input("Enter Appointment Date: ")
                p["appointment"] = date
                print("Appointment booked successfully!")
                found = True

        if not found:
            print("Patient not found!")

    elif choice == "5":
        print("Thank you for using Hospital Management System!")
        break

    else:
        print("Invalid choice! Try again.")
