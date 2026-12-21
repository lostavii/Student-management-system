from collections import deque
from datetime import datetime

medicines = {}
codes = set()
prescriptions = deque()

while True:
    ch = input("\n1.Add 2.Display 3.Search 4.QueueRx 5.FulfillRx 6.Exit: ").strip()

    if ch == "1":
        c = input("Code: ").strip().upper()
        name = input("Name: ").strip()
        qty = input("Qty: ").strip()
        exp = input("Expiry Date (YYYY-MM-DD): ").strip()

        valid_date = False
        try:
            datetime.strptime(exp, "%Y-%m-%d")
            valid_date = True
        except ValueError:
            valid_date = False

        if not c or not name or c in codes or not qty.isdigit() or int(qty) <= 0 or not valid_date:
            print("Invalid or duplicate input (use YYYY-MM-DD for expiry).")
        else:
            medicines[c] = {"name": name, "qty": int(qty), "expiry": exp}
            codes.add(c)
            print("Medicine added.")

    elif ch == "2":
        if not medicines:
            print("No medicines in stock.")
        for c, m in medicines.items():
            print(f"{c} | {m['name']} | Qty: {m['qty']} | Exp: {m['expiry']}")

    elif ch == "3":
        c = input("Code: ").strip().upper()
        med = medicines.get(c)
        if med:
            print(f"{c} | {med['name']} | Qty: {med['qty']} | Exp: {med['expiry']}")
        else:
            print("Medicine not found.")

    elif ch == "4":
        c = input("Code: ").strip().upper()
        q = input("Qty: ").strip()
        if c not in medicines or not q.isdigit() or int(q) <= 0 or medicines[c]["qty"] < int(q):
            print("Invalid prescription or low stock.")
        else:
            prescriptions.append({"code": c, "qty": int(q)})
            print("Prescription queued.")

    elif ch == "5":
        if not prescriptions:
            print("No pending prescriptions.")
        else:
            rx = prescriptions.popleft()
            med = medicines[rx["code"]]
            if med["qty"] >= rx["qty"]:
                med["qty"] -= rx["qty"]
                print(f"Fulfilled {rx['code']} ({rx['qty']}) | Left: {med['qty']} | Exp: {med['expiry']}")
            else:
                print("Insufficient stock.")

    elif ch == "6":
        break

    else:
        print("Invalid choice.")