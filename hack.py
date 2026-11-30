workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

checked_in = set()


def display_name(name):
    """Return a lowercase name for consistent display."""
    return name.lower()


def get_valid_name(prompt):
    """Ask until the user enters a non-empty name, then return it lowercase."""
    while True:
        name = input(prompt).strip().lower()
        if name:
            return name
        print("error: please enter a name.")


def display_workshops(workshop_options):
    """Display all workshops with a starting-at-one number."""
    for number, workshop in enumerate(workshop_options, start=1):
        print(f"{number}. {workshop}")


def select_workshop(workshop_options):
    """Return a valid workshop name selected from the tuple."""
    display_workshops(workshop_options)
    while True:
        choice = input("enter workshop number: ").strip()
        try:
            number = int(choice)
            if 1 <= number <= len(workshop_options):
                return workshop_options[number - 1]
            print("invalid choice. please enter a valid workshop number.")
        except ValueError:
            print("invalid choice. please enter a valid workshop number.")


def look_up_registration(registrations):
    """Look up and display a student's workshop."""
    name = get_valid_name("enter student name: ")
    if name in registrations:
        print(f"workshop: {registrations[name]}")
    else:
        print("student not found.")


def check_in_student(registrations, checked_in):
    """Check in a registered student if they are not already checked in."""
    name = get_valid_name("enter student name: ")
    if name not in registrations:
        print("student not found.")
    elif name in checked_in:
        print("this student is already checked in.")
    else:
        checked_in.add(name)
        print(f"{display_name(name)} checked in.")


def get_missing_students(registrations, checked_in):
    """Return registered students who have not checked in."""
    registered_names = set(registrations.keys())
    return registered_names.difference(checked_in)


def view_attendance_report(registrations, checked_in, workshop_options):
    """Display registration, check-in, waiting, and workshop totals."""
    missing = get_missing_students(registrations, checked_in)

    print("\n========== attendance report ==========")
    print(f"registered students: {len(registrations)}")
    print(f"checked in: {len(checked_in)}")
    print(f"still waiting for: {len(missing)}")

    if missing:
        for name in sorted(missing):
            print(f"- {display_name(name)}")
    else:
        print("everyone is checked in!")

    print("\n========== attendance by workshop ==========")
    workshop_counts = {}
    for workshop in workshop_options:
        registered_for_workshop = {
            name for name, assigned in registrations.items()
            if assigned == workshop
        }
        checked_in_for_workshop = registered_for_workshop.intersection(checked_in)
        workshop_counts[workshop] = (
            len(registered_for_workshop),
            len(checked_in_for_workshop)
        )

    for workshop, counts in workshop_counts.items():
        print(f"{workshop} — {counts[0]} registered, {counts[1]} checked in")


def remove_check_in(checked_in):
    """Remove and report one arbitrary checked-in student."""
    if not checked_in:
        print("there are no check-ins to remove.")
    else:
        removed_name = checked_in.pop()
        print(f"check-in removed for {display_name(removed_name)}.")


def clear_check_ins(checked_in):
    """Ask for confirmation, then clear all checked-in students or cancel."""
    while True:
        answer = input("are you sure you want to clear all check-ins? (yes/no): ").strip().lower()
        if answer == "yes":
            checked_in.clear()
            print("all check-ins cleared.")
            return
        if answer == "no":
            print("reset canceled.")
            return
        print("error: please enter yes or no.")


def register_student(registrations, workshop_options):
    """Register a new student for a selected workshop."""
    name = get_valid_name("enter student name: ")
    if name in registrations:
        print("this student is already registered.")
        return

    workshop = select_workshop(workshop_options)
    registrations[name] = workshop
    print(f"{display_name(name)} is registered for {workshop}.")


def change_student_workshop(registrations, workshop_options):
    """Change a registered student's workshop without removing their check-in."""
    name = get_valid_name("enter student name: ")
    if name not in registrations:
        print("student not found.")
        return

    print(f"current workshop: {registrations[name]}")
    registrations[name] = select_workshop(workshop_options)
    print(f"{display_name(name)} is now registered for {registrations[name]}.")


def view_workshop_check_ins(registrations, checked_in, workshop_options):
    """Display checked-in students for one selected workshop."""
    workshop = select_workshop(workshop_options)
    registered_for_workshop = {
        name for name, assigned in registrations.items()
        if assigned == workshop
    }
    checked_in_for_workshop = registered_for_workshop.intersection(checked_in)

    print(f"\n========== {workshop} check-ins ==========")
    print(f"checked in: {len(checked_in_for_workshop)}")

    if checked_in_for_workshop:
        for name in sorted(checked_in_for_workshop):
            print(f"- {display_name(name)}")
    else:
        print("nobody has checked in for this workshop.")


def display_menu():
    """Display the main menu."""
    print("\n========== hackathon check-in ==========")
    print("\n1. view workshops")
    print("2. look up a registration")
    print("3. check in a student")
    print("4. view attendance report")
    print("5. remove one check-in")
    print("6. clear all check-ins")
    print("7. register a new student")
    print("8. change a student's workshop")
    print("9. view check-ins for one workshop")
    print("10. exit")


def main():
    """Run the interactive menu until the volunteer exits."""
    while True:
        display_menu()
        choice = input("\nenter your choice: ").strip()

        try:
            choice_number = int(choice)
        except ValueError:
            print("invalid choice. please enter a number from 1 to 10.")
            continue

        if choice_number == 1:
            display_workshops(workshops)
        elif choice_number == 2:
            look_up_registration(registrations)
        elif choice_number == 3:
            check_in_student(registrations, checked_in)
        elif choice_number == 4:
            view_attendance_report(registrations, checked_in, workshops)
        elif choice_number == 5:
            remove_check_in(checked_in)
        elif choice_number == 6:
            clear_check_ins(checked_in)
        elif choice_number == 7:
            register_student(registrations, workshops)
        elif choice_number == 8:
            change_student_workshop(registrations, workshops)
        elif choice_number == 9:
            view_workshop_check_ins(registrations, checked_in, workshops)
        elif choice_number == 10:
            print("goodbye! thank you for helping at the hackathon.")
            break
        else:
            print("invalid choice. please enter a number from 1 to 10.")


if __name__ == "__main__":
    main()


# Reflection Questions
# 1. A tuple stores fixed workshop names. A list is better if workshops may change.
# 2. The dictionary finds a student's workshop by using their name as the key.
# 3. add() adds a student to checked_in and does not add the same student twice.
# 4. set difference finds registered students who have not checked in.
# 5. pop() removes and returns one random checked-in student.
# 6. clear() removes every check-in, but registrations stay unchanged.
# 7. Registering a student adds a new key and workshop value to the dictionary.
# 8. Changing a workshop updates the value stored for an existing student key.
# 9. set intersection finds students who are both registered for and checked into a workshop.
# 10. The menu exits when choice 10 ends the while loop.
