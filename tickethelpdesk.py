import datetime

# Node for linked list (stores one ticket)
class TicketNode:
    def __init__(self, ticket_data):
        self.ticket_data = ticket_data   # keep the ticket details
        self.next = None                 # link to the next node

# Linked list for ticket history
class TicketHistory:
    def __init__(self):
        self.head = None    # first node
        self.size = 0       # number of tickets stored
    
    def add_ticket(self, ticket):
        new_node = TicketNode(ticket.copy())  # make new node
        new_node.next = self.head             # put at front
        self.head = new_node
        self.size += 1
    
    def get_all_tickets(self):
        tickets = []
        current = self.head
        while current:
            tickets.append(current.ticket_data)
            current = current.next
        return tickets
    
    def get_history_size(self):
        return self.size

# Queue for standard priority tickets (FIFO - first in, first out)
class TicketQueue:
    def __init__(self):
        self.tickets = []  # store ticket IDs
    
    def add_ticket(self, ticket_id):
        self.tickets.append(ticket_id)  # add to end
    
    def get_next_ticket(self):
        if self.tickets:
            return self.tickets.pop(0)  # remove from front
        return None
    
    def is_empty(self):
        return len(self.tickets) == 0
    
    def size(self):
        return len(self.tickets)
    
    def get_all(self):
        return self.tickets.copy()

# Priority queue for high priority tickets
class PriorityQueue:
    def __init__(self):
        self.tickets = []  # store [ticket_id, priority] pairs
    
    def add_ticket(self, ticket_id, priority):
        self.tickets.append([ticket_id, priority])
        # sort by priority (highest first)
        self.tickets.sort(key=lambda x: x[1], reverse=True)
    
    def get_next_ticket(self):
        if self.tickets:
            return self.tickets.pop(0)[0]  # return just the ID
        return None
    
    def is_empty(self):
        return len(self.tickets) == 0
    
    def size(self):
        return len(self.tickets)
    
    def get_all(self):
        return self.tickets.copy()

# Stack for undo operations (LIFO - last in, first out)
class UndoStack:
    def __init__(self):
        self.actions = []  # store what we did
    
    def add_action(self, action):
        self.actions.append(action)
        if len(self.actions) > 10:  # keep only last 10
            self.actions.pop(0)
    
    def undo_last(self):
        if self.actions:
            return self.actions.pop()  # remove from top
        return None
    
    def is_empty(self):
        return len(self.actions) == 0
    
    def size(self):
        return len(self.actions)

# Simple storage
tickets = []
ticket_counter = 1
ticket_history = TicketHistory()
standard_queue = TicketQueue()
priority_queue = PriorityQueue()
undo_stack = UndoStack()

def create_ticket():
    """make a new ticket"""
    global ticket_counter
    
    print("\n--- Create New Ticket ---")
    title = input("Enter ticket title: ")
    description = input("Enter ticket description: ")
    
    print("Priority levels: 1=Low, 2=Medium, 3=High")
    while True:
        try:
            priority = int(input("Enter priority (1-3): "))
            if priority in [1, 2, 3]:
                break
            else:
                print("Please enter 1, 2, or 3")
        except ValueError:
            print("Please enter a number")
    
    # ticket info saved in dictionary
    ticket = {
        'id': ticket_counter,
        'title': title,
        'description': description,
        'priority': priority,
        'status': 'open',
        'created_date': datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        'parent_ticket': None
    }
    
    # save ticket
    tickets.append(ticket)
    ticket_history.add_ticket(ticket)
    
    # add to correct queue
    if priority == 3:  # high priority
        priority_queue.add_ticket(ticket_counter, priority)
        print(f"Ticket #{ticket_counter} created and added to HIGH priority queue!")
    else:  # low or medium priority
        standard_queue.add_ticket(ticket_counter)
        print(f"Ticket #{ticket_counter} created and added to standard queue!")
    
    # save for undo
    undo_action = {
        'type': 'create',
        'ticket_id': ticket_counter,
        'time': datetime.datetime.now().strftime("%H:%M:%S")
    }
    undo_stack.add_action(undo_action)
    
    ticket_counter += 1

def view_tickets():
    """show all tickets"""
    if not tickets:
        print("\nNo tickets found.")
        return
    
    print("\n--- All Tickets ---")
    for ticket in tickets:
        priority_text = ['', 'Low', 'Medium', 'High'][ticket['priority']]
        parent_info = f" | Parent: #{ticket['parent_ticket']}" if ticket['parent_ticket'] else ""
        
        print(f"ID: {ticket['id']} | Title: {ticket['title']}")
        print(f"  Status: {ticket['status']} | Priority: {priority_text}{parent_info}")
        print(f"  Created: {ticket['created_date']}")
        print("-" * 50)

def check_dependencies(ticket_id, visited=None):
    """check if parents are closed (using recursion)"""
    if visited is None:
        visited = []  # track which tickets we already checked
    
    # find the ticket
    current_ticket = None
    for ticket in tickets:
        if ticket['id'] == ticket_id:
            current_ticket = ticket
            break
    
    if not current_ticket:
        print(f"Ticket #{ticket_id} not found!")
        return False
    
    # check for circular dependency (A depends on B, B depends on A)
    if ticket_id in visited:
        print("Circular dependency found!")
        return False
    visited.append(ticket_id)
    
    # if no parent, we can close this ticket
    if current_ticket['parent_ticket'] is None:
        return True
    
    # if has parent, check if parent is closed
    parent_id = current_ticket['parent_ticket']
    parent_ticket = None
    for ticket in tickets:
        if ticket['id'] == parent_id:
            parent_ticket = ticket
            break
    
    if not parent_ticket:
        print(f"Parent ticket #{parent_id} not found!")
        return False
    
    if parent_ticket['status'] == 'open':
        print(f"Parent ticket #{parent_id} is still open!")
        return False
    
    # RECURSION: check parent's dependencies too
    print(f"Checking parent #{parent_id}...")
    return check_dependencies(parent_id, visited.copy())

def close_ticket():
    """close ticket with dependency check"""
    if not tickets:
        print("\nNo tickets available.")
        return
    
    try:
        ticket_id = int(input("Enter ticket ID to close: "))
        
        # find the ticket
        target_ticket = None
        for ticket in tickets:
            if ticket['id'] == ticket_id:
                target_ticket = ticket
                break
        
        if not target_ticket:
            print("Ticket not found.")
            return
        
        if target_ticket['status'] == 'closed':
            print("Already closed.")
            return
        
        # check dependencies using recursion
        print(f"Checking dependencies for ticket #{ticket_id}...")
        if not check_dependencies(ticket_id):
            print(f"Cannot close ticket #{ticket_id} - dependencies not satisfied!")
            return
        
        # save for undo
        undo_action = {
            'type': 'close',
            'ticket_id': ticket_id,
            'old_status': target_ticket['status'],
            'time': datetime.datetime.now().strftime("%H:%M:%S")
        }
        undo_stack.add_action(undo_action)
        
        # close the ticket
        target_ticket['status'] = 'closed'
        print(f"Ticket #{ticket_id} closed successfully!")
        
    except ValueError:
        print("Enter a valid number.")

def process_high_priority():
    """process next high priority ticket from queue"""
    if priority_queue.is_empty():
        print("\nNo high priority tickets in queue.")
        return
    
    ticket_id = priority_queue.get_next_ticket()
    
    # find and show ticket details
    for ticket in tickets:
        if ticket['id'] == ticket_id:
            print(f"\n--- Processing HIGH Priority Ticket #{ticket_id} ---")
            print(f"Title: {ticket['title']}")
            print(f"Description: {ticket['description']}")
            print("Priority: High")
            print(f"Status: {ticket['status']}")
            break

def process_standard():
    """process next standard priority ticket from queue (FIFO)"""
    if standard_queue.is_empty():
        print("\nNo standard priority tickets in queue.")
        return
    
    ticket_id = standard_queue.get_next_ticket()
    
    # find and show ticket details
    for ticket in tickets:
        if ticket['id'] == ticket_id:
            print(f"\n--- Processing Standard Ticket #{ticket_id} ---")
            print(f"Title: {ticket['title']}")
            print(f"Description: {ticket['description']}")
            priority_text = ['', 'Low', 'Medium'][ticket['priority']]
            print(f"Priority: {priority_text}")
            print(f"Status: {ticket['status']}")
            break

def view_queues():
    """show what's in both queues"""
    print("\n=== QUEUE STATUS ===")
    
    print("\nHIGH PRIORITY QUEUE:")
    if priority_queue.is_empty():
        print("   (Empty)")
    else:
        for i, ticket_data in enumerate(priority_queue.get_all(), 1):
            ticket_id = ticket_data[0]
            for ticket in tickets:
                if ticket['id'] == ticket_id:
                    print(f"   {i}. #{ticket_id} - {ticket['title']}")
                    break
    
    print("\nSTANDARD QUEUE (FIFO):")
    if standard_queue.is_empty():
        print("   (Empty)")
    else:
        for i, ticket_id in enumerate(standard_queue.get_all(), 1):
            for ticket in tickets:
                if ticket['id'] == ticket_id:
                    priority_text = ['', 'Low', 'Medium'][ticket['priority']]
                    print(f"   {i}. #{ticket_id} - {ticket['title']} ({priority_text})")
                    break

def undo_last():
    """undo the last action using stack"""
    if undo_stack.is_empty():
        print("\nNothing to undo.")
        return
    
    last_action = undo_stack.undo_last()
    action_type = last_action['type']
    
    if action_type == 'create':
        # remove the ticket that was created
        ticket_id = last_action['ticket_id']
        global ticket_counter
        
        for i, ticket in enumerate(tickets):
            if ticket['id'] == ticket_id:
                # remove from queues
                if ticket['priority'] == 3:
                    current = priority_queue.get_all()
                    priority_queue.tickets = [t for t in current if t[0] != ticket_id]
                else:
                    current = standard_queue.get_all()
                    standard_queue.tickets = [t for t in current if t != ticket_id]
                
                # remove from main list
                tickets.pop(i)
                ticket_counter -= 1
                print(f"Undone: Removed ticket #{ticket_id}")
                return
    
    elif action_type == 'close':
        # reopen the ticket
        ticket_id = last_action['ticket_id']
        old_status = last_action['old_status']
        for ticket in tickets:
            if ticket['id'] == ticket_id:
                ticket['status'] = old_status
                print(f"Undone: Reopened ticket #{ticket_id}")
                return

def show_analytics():
    """show ticket counts"""
    if not tickets:
        print("\nNo tickets to analyze.")
        return
    
    open_count = 0
    closed_count = 0
    priority_counts = [0, 0, 0, 0]  # index 1=Low, 2=Medium, 3=High
    
    for ticket in tickets:
        if ticket['status'] == 'open':
            open_count += 1
        else:
            closed_count += 1
        priority_counts[ticket['priority']] += 1
    
    print("\n--- Analytics ---")
    print(f"Total Tickets: {len(tickets)}")
    print(f"Open: {open_count} | Closed: {closed_count}")
    print(f"Low: {priority_counts[1]} | Medium: {priority_counts[2]} | High: {priority_counts[3]}")
    print(f"History Size: {ticket_history.get_history_size()}")
    print(f"Standard Queue: {standard_queue.size()} | Priority Queue: {priority_queue.size()}")
    print(f"Undo Stack: {undo_stack.size()}")

def set_parent_ticket():
    """set parent for dependency"""
    if len(tickets) < 2:
        print("\nNeed at least 2 tickets.")
        return
    
    try:
        child_id = int(input("Enter child ticket ID: "))
        parent_id = int(input("Enter parent ticket ID: "))
        
        if child_id == parent_id:
            print("A ticket cannot be its own parent!")
            return
        
        child_ticket = None
        parent_ticket = None
        for ticket in tickets:
            if ticket['id'] == child_id:
                child_ticket = ticket
            if ticket['id'] == parent_id:
                parent_ticket = ticket
        
        if child_ticket and parent_ticket:
            child_ticket['parent_ticket'] = parent_id
            print(f"Set parent: #{parent_id} -> #{child_id}")
        else:
            print("One or both tickets not found.")
    except ValueError:
        print("Enter valid numbers.")

def check_ticket_dependencies():
    """user checks dependencies"""
    if not tickets:
        print("\nNo tickets available.")
        return
    try:
        ticket_id = int(input("Enter ticket ID to check: "))
        
        ticket_exists = False
        for ticket in tickets:
            if ticket['id'] == ticket_id:
                ticket_exists = True
                break
        
        if not ticket_exists:
            print("Ticket not found.")
            return
        
        print(f"Checking dependencies for ticket #{ticket_id}...")
        if check_dependencies(ticket_id):
            print("All dependencies satisfied - can be closed!")
        else:
            print("Dependencies not satisfied - cannot be closed yet!")
            
    except ValueError:
        print("Enter valid number.")

def view_history():
    """show linked list history"""
    history_tickets = ticket_history.get_all_tickets()
    if not history_tickets:
        print("\nNo history yet.")
        return
    
    print("\n--- Ticket History (Linked List) ---")
    for i, ticket in enumerate(history_tickets, 1):
        print(f"{i}. #{ticket['id']} - {ticket['title']} | {ticket['status']}")

def search_tickets():
    """simple search"""
    if not tickets:
        print("\nNo tickets to search.")
        return
    
    search_term = input("Search by title, status, or ID: ").strip().lower()
    if not search_term:
        print("Please enter something to search for!")
        return
    
    found = []
    for ticket in tickets:
        if (search_term in ticket['title'].lower() or 
            search_term in ticket['status'].lower() or 
            search_term == str(ticket['id'])):
            found.append(ticket)
    
    if found:
        print(f"\nFound {len(found)} ticket(s):")
        for ticket in found:
            priority_text = ['', 'Low', 'Medium', 'High'][ticket['priority']]
            print(f"#{ticket['id']} - {ticket['title']} | {ticket['status']} | {priority_text}")
    else:
        print("No tickets found.")

def show_menu():
    """menu options"""
    print("\n============================")
    print("   HELP DESK TICKET SYSTEM  ")
    print("============================")
    print("1. Create Ticket")
    print("2. View Tickets") 
    print("3. Close Ticket ")
    print("4. Set Parent Ticket")
    print("5. Check Dependencies")
    print("6. Process High Priority ")
    print("7. Process Standard Priority ")
    print("8. View Queues")
    print("9. View History (Linked List)")
    print("10. Undo Last Action (Stack)")
    print("11. Search Tickets")
    print("12. Analytics")
    print("13. Exit")

def main():
    """main program"""
    print("Welcome to Help Desk System!")
    
    while True:
        show_menu()
        choice = input("Choose (1-13): ").strip()
        
        if choice == '1':
            create_ticket()
        elif choice == '2':
            view_tickets()
        elif choice == '3':
            close_ticket()
        elif choice == '4':
            set_parent_ticket()
        elif choice == '5':
            check_ticket_dependencies()
        elif choice == '6':
            process_high_priority()
        elif choice == '7':
            process_standard()
        elif choice == '8':
            view_queues()
        elif choice == '9':
            view_history()
        elif choice == '10':
            undo_last()
        elif choice == '11':
            search_tickets()
        elif choice == '12':
            show_analytics()
        elif choice == '13':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()