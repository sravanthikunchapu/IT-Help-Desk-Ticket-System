tickets = []

def create_ticket():
    print("\n--- Create New Ticket ---")

    name = input("Enter employee name: ")
    issue = input("Describe the problem: ")

    print("1. High Priority")
    print("2. Medium Priority")
    print("3. Low Priority")

    choice = input("Select priority: ")

    priorities = {
        "1": "High",
        "2": "Medium",
        "3": "Low"
    }

    priority = priorities.get(choice, "Medium")

    ticket = {
        "ID": len(tickets) + 1,
        "Name": name,
        "Issue": issue,
        "Priority": priority,
        "Status": "Open"
    }

    tickets.append(ticket)

    print("\nTicket created successfully!")


def view_tickets():
    print("\n--- All Support Tickets ---")

    if not tickets:
        print("No tickets available.")
        return

    for ticket in tickets:
        print("\nTicket ID:", ticket["ID"])
        print("Employee:", ticket["Name"])
        print("Issue:", ticket["Issue"])
        print("Priority:", ticket["Priority"])
        print("Status:", ticket["Status"])


def update_ticket():
    ticket_id = int(input("Enter Ticket ID: "))

    for ticket in tickets:
        if ticket["ID"] == ticket_id:
            ticket["Status"] = "Resolved"
            print("Ticket resolved successfully!")
            return

    print("Ticket not found.")


while True:

    print("\n===== IT HELP DESK SYSTEM =====")
    print("1. Create Ticket")
    print("2. View Tickets")
    print("3. Resolve Ticket")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_ticket()

    elif choice == "2":
        view_tickets()

    elif choice == "3":
        update_ticket()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")