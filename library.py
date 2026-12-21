from collections import deque

books = {
    "BK101": {"title": "Python Basics", "author": "A. Rao"},
    "BK102": {"title": "The Lost Key", "author": "M. Shah"},
    "BK103": {"title": "World History", "author": "K. Das"},
}
book_ids, borrow_q, history = set(books), deque(), []

class Node:
    def __init__(self, title, nxt=None):
        self.title, self.next = title, nxt

def show_list():
    head = None
    for b in reversed(list(books.values())):
        head = Node(b["title"], head)
    while head:
        print(head.title, end=" -> ")
        head = head.next
    print("End")

while True:
    ch = input("\n1.Add 2.Search 3.Back 4.Borrow 5.Process 6.List 7.Exit: ").strip()
    if ch == "1":
        bid = input("ID: ").strip().upper()
        if bid in book_ids: print("Duplicate ID.")
        else:
            t, a = input("Title: ").strip(), input("Author: ").strip()
            book_ids.add(bid); books[bid] = {"title": t, "author": a}; print("Added:", t)
    elif ch == "2":
        bid = input("ID: ").strip().upper()
        if bid in books: history.append(bid); print("Found:", books[bid]["title"])
        else: print("Not found.")
    elif ch == "3":
        if len(history) < 2: print("No previous search.")
        else: history.pop(); print("Back to:", books[history[-1]]["title"])
    elif ch == "4":
        bid = input("ID: ").strip().upper()
        if bid in books: borrow_q.append(bid); print("Queued:", bid)
        else: print("Not found.")
    elif ch == "5": print("Processing:", books[borrow_q.popleft()]["title"]) if borrow_q else print("Empty.")
    elif ch == "6": show_list()
    elif ch == "7": break