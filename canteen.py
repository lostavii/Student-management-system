from collections import deque

n = int(input("How many orders? "))

if n <= 0:
    print("Invalid")
else:
    q = deque()

    for i in range(1, n + 1):
        order = input(f"Order {i}: ").strip()
        if order:
            q.append(order)

    if q:
        print("Completed:", q.popleft())
    else:
        print("No orders to complete.")

    print("Remaining:", ", ".join(q) if q else "None")