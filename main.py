# ==========================================================
# CAMPUS EVENT REGISTRATION SYSTEM
# ==========================================================

EMAIL_DOMAIN = "putra.unisza.edu.my"

# Event information
events = [
    {
        "name": "Python Programming Workshop",
        "date": "15 December 2026",
        "time": "9:00 AM - 12:00 PM",
        "venue": "Computer Laboratory",
        "capacity": 30
    },
    {
        "name": "Basic First Aid Training",
        "date": "17 December 2026",
        "time": "9:00 AM - 1:00 PM",
        "venue": "Seminar Room",
        "capacity": 25
    },
    {
        "name": "Career Preparation Workshop",
        "date": "19 December 2026",
        "time": "10:00 AM - 12:00 PM",
        "venue": "University Hall",
        "capacity": 50
    },
    {
        "name": "University Hiking & Outdoor Adventure",
        "date": "21 December 2026",
        "time": "7:00 AM - 12:00 PM",
        "venue": "Outdoor Activity Centre",
        "capacity": 30
    },
    {
        "name": "Student Leadership Training Programme",
        "date": "23 December 2026",
        "time": "8:00 AM - 5:00 PM",
        "venue": "Training Room",
        "capacity": 40
    }
]

# Store registration records
registrations = []


# ==========================================================
# 1. DISPLAY MAIN MENU
# ==========================================================

def display_menu():
    print("\n========================================")
    print(" CAMPUS EVENT REGISTRATION SYSTEM")
    print("========================================")
    print("1. View Available Events")
    print("2. Register for an Event")
    print("3. View Registration Report")
    print("4. Exit")
    print("========================================")


# ==========================================================
# 2. COUNT REGISTRATIONS FOR AN EVENT
# ==========================================================

def count_event_registrations(event_name):
    count = 0

    for registration in registrations:
        if registration["event_name"] == event_name:
            count += 1

    return count


# ==========================================================
# 3. DISPLAY AVAILABLE EVENTS
# ==========================================================

def display_events():
    print("\n========== AVAILABLE EVENTS ==========")

    for i in range(len(events)):
        event = events[i]

        registered = count_event_registrations(event["name"])
        available = event["capacity"] - registered

        print(f"\nEvent {i + 1}")
        print(f"Name: {event['name']}")
        print(f"Date: {event['date']}")
        print(f"Time: {event['time']}")
        print(f"Venue: {event['venue']}")
        print(f"Capacity: {event['capacity']} students")
        print(f"Registered: {registered} students")
        print(f"Available Slots: {available}")

        if available == 0:
            print("Status: FULL")
        else:
            print("Status: AVAILABLE")

    print("\n====================================")


# ==========================================================
# 4. VALIDATE STUDENT ID
# ==========================================================

def validate_student_id(student_id):
    if student_id.isdigit() and len(student_id) == 6:
        return True
    else:
        return False


# ==========================================================
# 5. VALIDATE STUDENT EMAIL
# ==========================================================

def validate_student_email(student_id, student_email):

    email_parts = student_email.split("@")

    if len(email_parts) != 2:
        return False

    email_student_id = email_parts[0]
    email_domain = email_parts[1].lower()

    if email_student_id != student_id:
        return False

    if email_domain != EMAIL_DOMAIN:
        return False

    return True


# ==========================================================
# 6. REGISTER FOR AN EVENT
# ==========================================================

def register_event():

    print("\n========== EVENT REGISTRATION ==========")

    # Get student name
    student_name = input("Enter student name: ").strip()

    if student_name == "":
        print("Error: Student name cannot be empty.")
        return

    # Get and validate student ID
    student_id = input("Enter student ID: ").strip()

    if not validate_student_id(student_id):
        print("Error: Invalid student ID.")
        print("Student ID must contain exactly 6 digits.")
        return

    # Get and validate student email
    student_email = input(
        "Enter student email: "
    ).strip()

    if not validate_student_email(student_id, student_email):
        print("Error: Incorrect student email.")
        print(f"Please use the format: xxxxxx@{EMAIL_DOMAIN}")
        return

    # Display available events
    display_events()

    # Select event
    event_choice = input(
        "Enter event number to register (1-5): "
    ).strip()

    if not event_choice.isdigit():
        print("Error: Please enter a valid event number.")
        return

    event_choice = int(event_choice)

    if event_choice < 1 or event_choice > len(events):
        print("Error: Invalid event selection.")
        return

    selected_event = events[event_choice - 1]

    # Check duplicate registration
    for registration in registrations:

        if (
            registration["student_id"] == student_id
            and registration["event_name"]
            == selected_event["name"]
        ):
            print(
                "Error: You have already registered "
                "for this event."
            )
            return

    # Check event capacity
    registered = count_event_registrations(
        selected_event["name"]
    )

    if registered >= selected_event["capacity"]:
        print("Sorry, this event is already full.")
        return

    # Generate registration ID
    registration_id = f"REG{len(registrations) + 1:03d}"

    # Create registration record
    new_registration = {
        "registration_id": registration_id,
        "student_name": student_name,
        "student_id": student_id,
        "student_email": student_email,
        "event_name": selected_event["name"],
        "registration_status": "Confirmed"
    }

    # Save registration
    registrations.append(new_registration)

    # Display registration confirmation
    print("\n========================================")
    print("       REGISTRATION SUCCESSFUL!")
    print("========================================")
    print(f"Registration ID: {registration_id}")
    print(f"Student Name: {student_name}")
    print(f"Student ID: {student_id}")
    print(f"Student Email: {student_email}")
    print(f"Event: {selected_event['name']}")
    print(f"Date: {selected_event['date']}")
    print(f"Time: {selected_event['time']}")
    print(f"Venue: {selected_event['venue']}")
    print("Registration Status: Confirmed")
    print("========================================")


# ==========================================================
# 7. DISPLAY ALL REGISTRATION RECORDS
# ==========================================================

def display_registrations():

    print("\n========== REGISTRATION RECORDS ==========")

    if len(registrations) == 0:
        print("No registration records found.")
        return

    for registration in registrations:

        print("\n----------------------------------------")
        print(
            f"Registration ID: "
            f"{registration['registration_id']}"
        )
        print(
            f"Student Name: "
            f"{registration['student_name']}"
        )
        print(
            f"Student ID: "
            f"{registration['student_id']}"
        )
        print(
            f"Student Email: "
            f"{registration['student_email']}"
        )
        print(
            f"Event: "
            f"{registration['event_name']}"
        )
        print(
            f"Status: "
            f"{registration['registration_status']}"
        )

    print("\n----------------------------------------")
    print(f"Total Registrations: {len(registrations)}")
    print("========================================")


# ==========================================================
# 8. DISPLAY EVENT REGISTRATION SUMMARY
# ==========================================================

def display_event_summary():

    print("\n========== EVENT SUMMARY ==========")

    for event in events:

        registered = count_event_registrations(
            event["name"]
        )

        available = event["capacity"] - registered

        print(f"\nEvent: {event['name']}")
        print(f"Capacity: {event['capacity']}")
        print(f"Registered: {registered}")
        print(f"Available Slots: {available}")

        if available == 0:
            print("Status: FULL")
        else:
            print("Status: AVAILABLE")

    print("\n=================================")


# ==========================================================
# 9. DISPLAY REGISTRATION REPORT
# ==========================================================

def display_registration_report():

    print("\n========== REGISTRATION REPORT ==========")

    display_registrations()

    display_event_summary()


# ==========================================================
# 10. MAIN PROGRAM
# ==========================================================

while True:

    display_menu()

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":

        display_events()

    elif choice == "2":

        register_event()

    elif choice == "3":

        display_registration_report()

    elif choice == "4":

        print("\nThank you for using the Campus Event")
        print("Registration System!")
        print("Program terminated.")

        break

    else:

        print("Invalid choice.")
        print("Please enter a number between 1 and 4.")
