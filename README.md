# Help Desk Ticket System (DSA Project)

## 📌 Introduction
This project is a command-line based **Help Desk Ticket System** built in Python. It demonstrates how **Data Structures and Algorithms (DSA)** can be applied in real-world applications. The system uses:  
- **Linked List** for ticket history  
- **Queues (FIFO)** for low and medium priority tickets  
- **Priority Queue** for high-priority tickets  
- **Stack** for undo operations  
- **Recursion** for dependency validation  

---

## 🎯 Features
- Create new tickets with ID, title, description, priority, and timestamp.  
- View all tickets with details (status, priority, parent-child relationships).  
- Close tickets only when dependencies are resolved.  
- Manage tickets with both **Standard Queue (FIFO)** and **Priority Queue**.  
- Undo the last action (ticket creation or closure).  
- Search tickets by ID, title, or status.  
- Analytics dashboard showing total, open/closed, priority counts, queue size, history size, and stack size.  
- Error handling for invalid inputs.  

---

## 🛠️ Data Structures Used
- **Linked List:** `TicketHistory` class stores ticket history in order.  
- **Queue (FIFO):** `TicketQueue` class handles low/medium tickets.  
- **Priority Queue:** `PriorityQueue` class ensures urgent tickets are processed first.  
- **Stack:** `UndoStack` class supports undo operations (LIFO).  
- **Recursion:** Used in `check_dependencies()` for validating parent-child ticket relationships.  

---

## 🚀 How to Run
1. Clone the repository:  
   ```bash
   git clone https://github.com/prashishhh/helpdesk-ticket-system-dsa.git
   cd helpdesk-ticket-system-dsa
   ```
2. Run the program:  
   ```bash
   python3 helpdesk_ticket_system.py
   ```

---

## 🧪 Testing (Sample Cases)
- **Ticket Creation:** Ensures a new ticket gets unique ID and is routed to the correct queue.  
- **Dependency Check:** Child tickets cannot be closed if the parent is still open.  
- **Error Handling:** Invalid ticket IDs display error messages without crashing.  

---

## 📊 Analytics Example
```
--- Analytics ---
Total Tickets: 5
Open: 3 | Closed: 2
Low: 1 | Medium: 2 | High: 2
History Size: 5
Standard Queue: 2 | Priority Queue: 1
Undo Stack: 3
```

---

## 👨‍💻 Author
- **Name:** Prashish Sapkota  
- **GitHub Repo:** [helpdesk-ticket-system-dsa](https://github.com/prashishhh/helpdesk-ticket-system-dsa)
