"""Record fictional service tickets as UTF-8 text and summarize them."""
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
FILE = BASE / "output" / "tickets.txt"

def normalize(text):
    return " ".join(text.strip().split())

def add_ticket(ticket_id, customer, issue):
    ticket_id = normalize(ticket_id).upper()
    customer = normalize(customer)
    issue = normalize(issue)
    if not all((ticket_id, customer, issue)):
        raise ValueError("Every field is required")
    if "|" in ticket_id + customer + issue:
        raise ValueError("The | character is reserved")
    FILE.parent.mkdir(exist_ok=True)
    with FILE.open("a", encoding="utf-8") as file:
        file.write(f"{ticket_id}|{customer}|{issue}\n")

def load_tickets():
    if not FILE.exists():
        return []
    tickets = []
    for line in FILE.read_text(encoding="utf-8").splitlines():
        parts = line.split("|", maxsplit=2)
        if len(parts) == 3:
            tickets.append(tuple(parts))
    return tickets

def show_tickets():
    tickets = load_tickets()
    print(f"Tickets stored: {len(tickets)}")
    for ticket_id, customer, issue in tickets:
        print(f"{ticket_id:8} {customer:18} {issue}")

def main():
    print("Text Ticket Register")
    while True:
        command = input("add / list / quit: ").strip().lower()
        if command == "quit":
            break
        if command == "list":
            show_tickets()
        elif command == "add":
            try:
                add_ticket(input("ID: "), input("Customer: "), input("Issue: "))
            except ValueError as error:
                print(error)
            else:
                print("Ticket saved")
        else:
            print("Unknown command")

if __name__ == "__main__":
    main()
