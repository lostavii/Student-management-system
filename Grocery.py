from collections import deque
import time

products, codes, orders, history, cats = {}, set(), deque(), [], {"Grocery": {}}

class Node:
    def __init__(self, code, nxt=None): self.code, self.next = code, nxt

def show_ll():
    head = None
    for c in reversed(list(products)): head = Node(c, head)
    out = ["HEAD"]
    while head: out.append(products[head.code]["name"]); head = head.next
    print(" -> ".join(out + ["None"]))

def bench():
    for n in (100, 1000, 10000):
        t, d = f"P{n-1:05d}", {f"P{i:05d}": f"Item {i}" for i in range(n)}
        lst = list(d.items())
        t0 = time.perf_counter(); [d.get(t) for _ in range(500)]; dt = (time.perf_counter() - t0) / 500
        t0 = time.perf_counter(); [next((v for k, v in lst if k == t), None) for _ in range(500)]; lt = (time.perf_counter() - t0) / 500
        print(f"Records: {n} | Dict: {dt:.8f}s | Linear: {lt:.8f}s")

print("Grocery Shop System Started Successfully")
while True:
    ch = input("\n1.Add 2.Display 3.Search 4.Order 5.Process 6.Pending 7.History 8.Back 9.LL 10.Cats 11.Test 12.Exit: ").strip()
    if ch == "1":
        c, nm, cat, q = input("Code: ").strip().upper(), input("Name: ").strip(), input("Category: ").strip().title(), input("Qty: ").strip()
        if not (c and nm and cat) or c in codes or not q.isdigit(): print("Invalid or duplicate input.")
        else: products[c] = {"name": nm, "qty": int(q), "cat": cat}; codes.add(c); cats["Grocery"].setdefault(cat, []).append(c); print("Product added successfully!")
    elif ch == "2": [print(f"{c} | {v['name']} | {v['qty']} | {v['cat']}") for c, v in products.items()] or print("No products.")
    elif ch == "3":
        c = input("Code: ").strip().upper()
        if c in products: history.append(c); print(products[c])
        else: print("Product not found.")
    elif ch == "4":
        c, q = input("Code: ").strip().upper(), input("Qty: ").strip()
        if c not in products or not q.isdigit() or int(q) <= 0 or products[c]["qty"] < int(q): print("Invalid order or low stock.")
        else: orders.append({"code": c, "qty": int(q)}); print("Orders added to queue.")
    elif ch == "5":
        if not orders: print("No orders.")
        else:
            o = orders.popleft(); r = products[o["code"]]
            if r["qty"] >= o["qty"]: r["qty"] -= o["qty"]; print(f"Processed: {o['code']} {r['name']}, {o['qty']} units | Stock: {r['qty']}")
            else: print("Insufficient stock; order failed.")
            print("Pending orders:", len(orders))
    elif ch == "6": [print(f"{i}. {o['code']} ({o['qty']})") for i, o in enumerate(orders, 1)] or print("No pending orders.")
    elif ch == "7": [print(f"{c} {products[c]['name']}") for c in reversed(history)] or print("Empty history.")
    elif ch == "8":
        if len(history) < 2: print("No previous product.")
        else: history.pop(); print("Back to:", history[-1], products[history[-1]]["name"])
    elif ch == "9": show_ll()
    elif ch == "10":
        if not cats["Grocery"]: print("Empty tree.")
        else:
            print("Grocery")
            for cat, cs in cats["Grocery"].items(): print(f"  {cat}: " + ", ".join(products[c]["name"] for c in cs))
    elif ch == "11": bench()
    elif ch == "12": break
    else: print("Invalid choice.")